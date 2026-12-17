"""2.8 test 3: compare the team's three retrieval methods (p8_stem.py: FFT nearest neighbour, formula-pattern
constrained fusion retrieval, learned ExtraTrees ranker) on the formula-family dev split (dev_split.json).
Gallery and ranker training: train-split rows only (their answers are training data). Dev rows: only `question` and
`image` are read here; dev answers are read solely by dev_score.py, after predictions are frozen.
p8_stem_ref.py is an unchanged copy of tasks/2.8-lovro/solutions/p8_stem.py (functions imported, its main() unused).
Run: python dev_predict.py -> dev_predictions.json"""
import json, sys, time
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import ExtraTreesRegressor
from threadpoolctl import threadpool_limits
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from p8_stem_ref import features, candidates, formula, structure, substitute
TRAIN = HERE.parent / "ext" / "c2db-stem" / "train.parquet"

if __name__ == "__main__":
    tic = time.perf_counter()
    dev_ids = set(json.load(open(HERE / "dev_split.json"))["dev_ids"])
    ids = pd.read_parquet(TRAIN, columns=["id"]).id
    is_dev = ids.isin(dev_ids).values
    gal = pd.read_parquet(TRAIN, columns=["id", "question", "answer", "image"])[~is_dev].reset_index(drop=True)
    dev = pd.read_parquet(TRAIN, columns=["id", "question", "image"])[is_dev].reset_index(drop=True)   # no answer column
    assert "answer" not in dev.columns
    print("gallery", len(gal), "dev", len(dev), flush=True)
    G = features(gal); templates = list(gal.answer.map(structure)); a_tr = np.array([s[0][0] for s in templates])
    with threadpool_limits(limits=2):
        bt = [candidates([v[i:i + 128] for v in G], G, i) for i in range(0, len(gal), 128)]
    idx = np.concatenate([b[0] for b in bt]); pairs = np.concatenate([b[1] for b in bt])
    y = np.abs(a_tr[:, None] - a_tr[idx])
    ranker = ExtraTreesRegressor(n_estimators=96, min_samples_leaf=6, n_jobs=3, random_state=17)
    ranker.fit(pairs.reshape(y.size, -1), np.log1p(y).ravel())
    print("ranker trained", round(time.perf_counter() - tic, 1), flush=True)
    idx, pairs, fusion = candidates(features(dev), G)
    loss = ranker.predict(pairs.reshape(idx.size, -1)).reshape(idx.shape)
    chosen = idx[np.arange(len(idx)), loss.argmin(1)]
    sig = lambda comp: tuple(v[0] for v in comp)
    gforms = list(gal.question.map(formula))
    out = {"FFT": {}, "fusion": {}, "ranker": {}}
    enc = lambda s: None if s is None else [np.asarray(s[0]).tolist(), list(s[1]), np.asarray(s[2]).tolist()]
    for i, comp in enumerate(dev.question.map(formula)):
        k = dev.id[i]
        out["FFT"][k] = enc(templates[idx[i, -1]])
        compat = next((j for j in fusion[i].argsort() if sig(comp) == sig(gforms[j])), None)
        out["fusion"][k] = enc(substitute(templates[compat], comp)) if compat is not None else None
        pick = next((idx[i, m] for m in loss[i].argsort() if sig(comp) == sig(gforms[idx[i, m]])), compat)
        if pick is None: out["ranker"][k] = None; continue
        cell, sp, fr = substitute(templates[pick], comp); cell = cell.copy(); cell[:2] *= a_tr[chosen[i]] / cell[0]
        out["ranker"][k] = enc((cell, sp, fr))
    json.dump(out, open(HERE / "dev_predictions.json", "w"))
    print("predictions frozen", round(time.perf_counter() - tic, 1))
