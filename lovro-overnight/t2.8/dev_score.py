"""2.8 test 2: the dev scorer. The only script that reads `answer` for dev ids. Metrics as in p8_stem.py:
lattice-a MAE (A), species-constrained periodic RMSD after translation (A), RMSD < 0.1 A pass count over ALL dev rows
(species mismatch or no prediction = fail). Paired comparison: per-query pass/fail differences between methods.
Run: python dev_score.py [dev_predictions.json]"""
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from p8_stem_ref import structure, rmsd
TRAIN = HERE.parent / "ext" / "c2db-stem" / "train.parquet"
P = json.load(open(HERE / (sys.argv[1] if len(sys.argv) > 1 else "dev_predictions.json")))
dev_ids = set(json.load(open(HERE / "dev_split.json"))["dev_ids"])
d = pd.read_parquet(TRAIN, columns=["id", "answer"]); d = d[d.id.isin(dev_ids)]
truth = {k: structure(a) for k, a in zip(d.id, d.answer)}
dec = lambda s: None if s is None else (np.array(s[0]), s[1], np.array(s[2]))
res = {}
for name, pr in P.items():
    ks = sorted(truth); assert set(pr) == set(ks), name
    err = np.array([rmsd(dec(pr[k]), truth[k]) if pr[k] is not None else np.nan for k in ks])
    mae = np.mean([abs(pr[k][0][0] - truth[k][0][0]) if pr[k] is not None else np.nan for k in ks])
    ok = np.isfinite(err); res[name] = err < 0.1
    print("%-7s a-MAE %.3f A | comparable %d/%d | RMSD median %.3f | pass (<0.1 A) %d/%d = %.1f %%"
          % (name, mae, ok.sum(), len(ks), np.median(err[ok]), (err < 0.1).sum(), len(ks), 100 * (err < 0.1).mean()))
rng = np.random.default_rng(0)
for a, b in [p for p in (("ranker", "fusion"), ("fusion", "FFT"), ("fusion+lattice", "fusion"), ("ranker+lattice", "ranker"), ("ranker+lattice", "fusion+lattice")) if p[0] in res and p[1] in res]:
    diff = res[a].astype(int) - res[b].astype(int); boots = [rng.choice(diff, len(diff)).sum() for _ in range(4000)]
    print("%s - %s passes: %+d (only %s %d, only %s %d), 95%% bootstrap [%d, %d]" % (a, b, diff.sum(), a, (diff > 0).sum(), b, (diff < 0).sum(), *np.percentile(boots, [2.5, 97.5])))
