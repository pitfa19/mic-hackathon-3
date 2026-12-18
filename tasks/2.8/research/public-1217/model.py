"""2.8 models. Never opens the scorer-only file. Predicts lattice a, b, c (A) for holdout rows.
C0 train median; C1 composition-only gradient boosting; C2 image retrieval (FFT magnitude, k=5 median);
CAND composition + image-physics features (FFT radial power spectrum, 4/6-fold angular symmetry, peak radius) gradient boosting."""

import pickle, io, json, numpy as np
from PIL import Image
from sklearn.ensemble import HistGradientBoostingRegressor

X = pickle.load(open("inputs.pkl", "rb"))
A = pickle.load(open("answers_train.pkl", "rb"))
tr = [r for r in X if not r["hold"]]
ho = [r for r in X if r["hold"]]
assert all(r["i"] in A for r in tr) and not any(r["i"] in A for r in ho)
Ytr = np.array([A[r["i"]]["lat"][:3] for r in tr])
els = sorted({e for r in tr for e in r["comp"]})


def comp(r):
    n = sum(r["comp"].values())
    v = np.zeros(len(els) + 3)
    for e, k in r["comp"].items():
        v[els.index(e) if e in els else len(els)] += k / n
    v[-2] = n
    v[-1] = len(r["comp"])
    return v


n = 256
yy, xx = np.indices((n, n)) - n // 2
rr = np.hypot(yy, xx)
th = np.arctan2(yy, xx)
win = np.outer(np.hanning(n), np.hanning(n))


def fft(r):
    x = np.asarray(Image.open(io.BytesIO(r["png"])).convert("L"), float)[:n, :n]
    x = (x - x.mean()) / (x.std() + 1e-6)
    F = np.abs(np.fft.fftshift(np.fft.fft2(x * win))) ** 2
    F[rr < 2] = 0
    return F


def imfeat(F):
    rb = np.bincount(
        np.minimum(rr.astype(int), 90).ravel(), F.ravel(), 91
    ) / np.bincount(np.minimum(rr.astype(int), 90).ravel(), None, 91)
    p = np.log1p(rb[2:90])
    p = p - p.mean()
    ring = (rr > 3) & (rr < 60)
    w = F[ring]
    s4 = abs((w * np.exp(4j * th[ring])).sum()) / w.sum()
    s6 = abs((w * np.exp(6j * th[ring])).sum()) / w.sum()
    k = rr[ring][np.argsort(w)[-6:]]
    return np.concatenate([p, [s4, s6, np.median(k), k.min(), k.max()]])


Ftr = [fft(r) for r in tr]
Fho = [fft(r) for r in ho]
Itr = np.array([imfeat(F) for F in Ftr])
Iho = np.array([imfeat(F) for F in Fho])
Ctr = np.array([comp(r) for r in tr])
Cho = np.array([comp(r) for r in ho])


def gb(Xa, Xb):
    return np.stack(
        [
            HistGradientBoostingRegressor(
                max_iter=300, learning_rate=0.05, random_state=0
            )
            .fit(Xa, Ytr[:, j])
            .predict(Xb)
            for j in range(3)
        ],
        1,
    )


pred = {
    "C0_median": np.tile(np.median(Ytr, 0), (len(ho), 1)),
    "C1_composition_gb": gb(Ctr, Cho),
}


def desc(F):
    c = F[n // 2 - 32 : n // 2 + 32, n // 2 - 32 : n // 2 + 32].ravel()
    c = np.log1p(c)
    c = c - c.mean()
    return c / (np.linalg.norm(c) + 1e-9)


Dtr = np.array([desc(F) for F in Ftr])
Dho = np.array([desc(F) for F in Fho])
S = Dho @ Dtr.T
pred["C2_fft_retrieval_k5"] = np.median(Ytr[np.argsort(-S, 1)[:, :5]], 1)
pred["CAND_comp_plus_imagephysics_gb"] = gb(
    np.hstack([Ctr, Itr]), np.hstack([Cho, Iho])
)
pred["REMOVAL_imagephysics_only_gb"] = gb(Itr, Iho)
json.dump(
    {
        k: {str(r["i"]): v[j].tolist() for j, r in enumerate(ho)}
        for k, v in pred.items()
    },
    open("predictions.json", "w"),
)
print(json.dumps(dict(train=len(tr), hold=len(ho), methods=list(pred))))
