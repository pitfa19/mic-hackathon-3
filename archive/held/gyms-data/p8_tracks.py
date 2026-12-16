"""Leave one complete example movie out. Only estimates the six observed class labels."""
from pathlib import Path
import tempfile
import sys
import time
import numpy as np
import pandas as pd
from sklearn.ensemble import ExtraTreesClassifier

ROOT = Path(__file__).resolve().parent / "phage_data/Phage_tracking_kinetics_hackaton/public"
sys.path.insert(0, str(ROOT))
from score import score_bonds

TRUTH = ROOT / "examples_bonds/tracks"
K = 6


def observations(path):
    d = pd.read_parquet(path).sort_values(["track_id", "frame"]).reset_index(drop=True)
    label = d.pop("bonds").to_numpy(int) - 1
    step = d.groupby("track_id")[["x_um", "y_um", "frame"]].diff()
    gap = step.frame.fillna(0).to_numpy(int)
    start = np.flatnonzero(gap == 0)
    end = np.r_[start[1:], len(d)]
    power = ((step.x_um**2 + step.y_um**2) / (4 * step.frame)).fillna(0).to_numpy()
    idx = np.arange(len(d))
    lo, hi = np.repeat(start, end-start), np.repeat(end, end-start)
    features = [idx-lo, hi-idx, hi-lo]
    for width in (3, 9, 25, 65, 161):
        cs = np.r_[0., power.cumsum()]
        left, right = np.maximum(idx-width//2, lo+1), np.minimum(idx+width//2+1, hi)
        features.append((cs[right]-cs[left]) / np.maximum(1, right-left))
    return dict(keys=d[["track_id", "frame"]], y=label, x=power, gap=gap, start=start,
                end=end, features=np.array(features, np.float32).T)


def fit(train):
    trans = np.full((K, K), 0.5)
    sums, counts = np.zeros(K), np.zeros(K)
    for m in train:
        y = m["y"]
        prev = np.roll(y, 1)
        valid = m["gap"] == 1
        np.add.at(trans, (prev[valid], y[valid]), 1)
        same = valid & (y == prev)
        sums += np.bincount(y[same], m["x"][same], minlength=K)
        counts += np.bincount(y[same], minlength=K)
    return sums/counts, trans/trans.sum(1, keepdims=True), counts/counts.sum()


def smooth(m, scale, transition, adapt):
    # Batch tracks by length. Padding carries no evidence and never joins tracks.
    gap, x = m["gap"], m["x"]
    powers = np.stack([np.linalg.matrix_power(transition, i) for i in range(gap.max()+1)])
    order = np.argsort(m["end"]-m["start"])
    for iteration in range(4 if adapt else 1):
        likelihood = np.exp(-x[:, None]/scale) / scale
        likelihood[gap == 0] = 1
        post = np.empty_like(likelihood)
        for group in np.array_split(order, 4):
            start = m["start"][group]
            size = m["end"][group]-start
            ids = start + np.arange(size.max())[:, None]
            keep = ids < m["end"][group]
            ids[~keep] = 0
            g = gap[ids]
            emit = likelihood[ids]
            forward = np.zeros_like(emit)
            forward[0, :, 0] = 1
            for t in range(1, len(ids)):
                v = np.einsum("ni,nij->nj", forward[t-1], powers[g[t]]) * emit[t]
                forward[t] = v/v.sum(1, keepdims=True)
            back = np.ones_like(forward[0])
            for t in range(len(ids)-1, -1, -1):
                v = forward[t] * back
                forward[t] = v / v.sum(1, keepdims=True)
                back = np.einsum("nij,nj->ni", powers[g[t]], emit[t]*back)
                back /= back.sum(1, keepdims=True)
            post[ids[keep]] = forward[keep]
        # Unlabelled movie-wide multiplicative calibration of step magnitudes.
        scale = scale * (post * (x[:, None]/scale)).sum() / np.count_nonzero(gap)
    return post.argmax(1)


def predict(method, train, movie):
    scale, trans, prior = fit(train)
    if method == "roll15":
        # Reproduce the baseline window exactly, including its treatment of gaps.
        raw = pd.Series(movie["x"] * movie["gap"]).mask(movie["gap"] == 0)
        roll = raw.groupby(movie["keys"].track_id).transform(
            lambda x: x.rolling(15, center=True, min_periods=3).mean())
        return np.abs(np.log(roll.fillna(scale[0]).to_numpy()[:, None]+1e-9) -
                      np.log(scale + 1e-9)).argmin(1)
    if method == "window":
        local = movie["features"][:, 5, None]
        return (np.log(prior) - 25*(np.log(scale) + local/scale)).argmax(1)
    if method == "trees":
        model = ExtraTreesClassifier(n_estimators=64, min_samples_leaf=40, n_jobs=3, random_state=17)
        model.fit(np.vstack([d["features"][::5] for d in train]),
                  np.concatenate([d["y"][::5] for d in train]))
        return model.predict(movie["features"])
    return smooth(movie, scale, trans, method == "adaptive")


if __name__ == "__main__":
    data = {p.name: observations(p) for p in sorted(TRUTH.glob("*.parquet"))}
    for method in sys.argv[1:] or ("roll15", "window", "hmm", "adaptive", "trees"):
        assert method in {"roll15", "window", "hmm", "adaptive", "trees"}
        tic = time.perf_counter()
        with tempfile.TemporaryDirectory(prefix="p8-") as tmp:
            for name, movie in data.items():
                train = [v for k, v in data.items() if k != name]
                pred = predict(method, train, {k: v for k, v in movie.items() if k != "y"})
                movie["keys"].assign(bonds=pred+1).to_parquet(Path(tmp)/name, index=False)
            scores = score_bonds(TRUTH, Path(tmp))
            assert (scores.answered == scores.positions).all()
            exact, mae = np.average(scores[["share_exact", "mean_abs_err"]], axis=0, weights=scores.positions)
            print(method, exact, mae, "seconds", round(time.perf_counter()-tic, 2), flush=True)
