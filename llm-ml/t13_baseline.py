"""1.3 Decision-Making Forensics: smallest honest baseline.
Conditional (multinomial) logit over 20 candidates with hand-made patch features, 5-fold CV over steps.
Run: .venv/bin/python t13_baseline.py
"""
import sys, time, numpy as np
from numpy.lib.stride_tricks import sliding_window_view as swv
from scipy import ndimage as ndi
from scipy.optimize import minimize
from igor2 import binarywave
from t13_load import load_all

t0 = time.time()
T = load_all()
w = binarywave.load('t13/data/scan_main_0000.ibw')['wave']['wData']
img = np.moveaxis(np.array(w), -1, 0)[2].T
img = ((img - img.min()) / (img.max() - img.min())).astype(np.float32)
W = swv(img, (20, 20)).reshape(-1, 400)
Wn = (W ** 2).sum(1)

def locate(p):
    p = p.reshape(-1); d = Wn - 2 * W @ p + (p ** 2).sum(); j = int(d.argmin())
    return j % 237 + 10, j // 237 + 10, float(d[j])       # x, y (same convention as 'position'), residual

NAMES = ['mean', 'std', 'min', 'max', 'grad_energy', 'laplace_var', 'hf_ratio', 'skew', 'center_minus_border',
         'x', 'y', 'dist_center', 'dist_prev_pick', 'dist_nearest_visited', 'cand_index']

def patch_feats(p):
    p = p.astype(float); gx, gy = ndi.sobel(p, 0), ndi.sobel(p, 1)
    F = np.abs(np.fft.fftshift(np.fft.fft2(p - p.mean()))) ** 2
    yy, xx = np.mgrid[-10:10, -10:10]; r = np.hypot(yy, xx)
    s = p.std() + 1e-9
    return [p.mean(), p.std(), p.min(), p.max(), np.mean(gx ** 2 + gy ** 2), ndi.laplace(p).var(),
            F[r > 5].sum() / (F.sum() + 1e-12), np.mean(((p - p.mean()) / s) ** 3), p[5:15, 5:15].mean() - p.mean()]

def build(tr):
    steps = sorted(tr.keys()); X = []; y = []; maxres = 0; posok = 0
    visited = []
    for s in steps:
        P = np.asarray(tr[s]['patches']); rows = []; locs = []
        for i, p in enumerate(P):
            x, yv, res = locate(p); maxres = max(maxres, res); locs.append((x, yv))
            f = patch_feats(p)
            dprev = np.hypot(x - visited[-1][0], yv - visited[-1][1]) if visited else 0.0
            dnear = min(np.hypot(x - a, yv - b) for a, b in visited) if visited else 0.0
            rows.append(f + [x, yv, np.hypot(x - 128, yv - 128), dprev, dnear, i])
        sel = int(tr[s]['selected_candidate'])
        posok += tuple(tr[s]['position']) == locs[sel]
        visited.append(locs[sel])               # history uses only picks made BEFORE the next step
        X.append(rows); y.append(sel)
    return np.array(X), np.array(y), maxres, posok

def fit_clogit(X, y, l2=1.0):
    def nll(wv):
        z = X @ wv; z = z - z.max(1, keepdims=True); lp = z - np.log(np.exp(z).sum(1, keepdims=True))
        p = np.exp(lp); g = -(X[np.arange(len(y)), y] - (p[..., None] * X).sum(1)).sum(0)
        return -lp[np.arange(len(y)), y].sum() + l2 * wv @ wv, g + 2 * l2 * wv
    return minimize(nll, np.zeros(X.shape[2]), jac=True, method='L-BFGS-B').x

def cv(X, y, k=5, seed=0):
    n = len(y); idx = np.random.default_rng(seed).permutation(n); folds = np.array_split(idx, k)
    hit1 = np.zeros(n); hit3 = np.zeros(n); best1 = np.zeros(n); bestname = []
    for f in folds:
        tr = np.setdiff1d(idx, f)
        mu = X[tr].reshape(-1, X.shape[2]).mean(0); sd = X[tr].reshape(-1, X.shape[2]).std(0) + 1e-9
        Xtr, Xte = (X[tr] - mu) / sd, (X[f] - mu) / sd
        wv = fit_clogit(Xtr, y[tr]); z = Xte @ wv
        rank = (z > z[np.arange(len(f)), y[f]][:, None]).sum(1)
        hit1[f] = rank == 0; hit3[f] = rank < 3
        # best single feature (sign chosen on train) as an interpretable one-rule baseline
        accs = [((s * Xtr[:, :, j]).argmax(1) == y[tr]).mean() for j in range(X.shape[2]) for s in (1, -1)]
        b = int(np.argmax(accs)); j, s = b // 2, (1, -1)[b % 2]
        best1[f] = (s * Xte[:, :, j]).argmax(1) == y[f]; bestname.append(('+' if s > 0 else '-') + NAMES[j])
    return hit1.mean(), hit3.mean(), best1.mean(), bestname

print(f"{'trace':28s} steps  clogit_top1  clogit_top3  best1feat_top1  chance_top1  (best single feature per fold)")
D = {}
tot = []
for k, tr in T.items():
    X, y, maxres, posok = build(tr); D[k] = (X, y)
    a1, a3, b1, bn = cv(X, y); tot.append((k, a1, b1, len(y)))
    print(f"{k:28s} {len(y):4d}   {a1:10.1%}  {a3:10.1%}  {b1:13.1%}  {1/X.shape[1]:10.1%}  {bn}   [template residual max {maxres:.1e}, pos match {posok}/{len(y)}]")
g = [t for t in tot if t[0].startswith('gpt')]; s = [t for t in tot if t[0].startswith('sim')]
print(f"MEAN gpt traces  (n={sum(t[3] for t in g)} held-out decisions): clogit top1 {np.mean([t[1] for t in g]):.1%}, best-1-feature {np.mean([t[2] for t in g]):.1%}")
print(f"MEAN sim traces  (n={sum(t[3] for t in s)} held-out decisions): clogit top1 {np.mean([t[1] for t in s]):.1%}, best-1-feature {np.mean([t[2] for t in s]):.1%}")
# cross-trace transfer: train on gpt_0, test on gpt_1 (different run, same candidate sets) and gpt_2 (different candidate sets)
def transfer(a, b):
    Xa, ya = D[a]; Xb, yb = D[b]
    mu = Xa.reshape(-1, Xa.shape[2]).mean(0); sd = Xa.reshape(-1, Xa.shape[2]).std(0) + 1e-9
    wv = fit_clogit((Xa - mu) / sd, ya); return (((Xb - mu) / sd) @ wv).argmax(1).__eq__(yb).mean()
for a, b in [('gpt_decision_trace_0', 'gpt_decision_trace_2'), ('gpt_decision_trace_1', 'gpt_decision_trace_2'), ('gpt_decision_trace_2', 'gpt_decision_trace_0'), ('gpt_decision_trace_2', 'gpt_decision_trace_1')]:
    print(f"transfer train {a} -> test {b}: top1 {transfer(a, b):.1%}")
# agreement between runs that saw the identical candidate sets (noise ceiling / determinism check)
ks = list(T)
print("pairwise same-pick rate on identical candidate sets (gpt_2 has different candidates):")
for a in ks:
    print(f"  {a[:3]+a[-2:]:6s}", ' '.join(f"{(D[a][1] == D[b][1]).mean():5.2f}" for b in ks))
# full-data standardized weights for the GPT traces (interpretation only, not a held-out number)
for k in ks:
    X, y = D[k]; mu = X.reshape(-1, X.shape[2]).mean(0); sd = X.reshape(-1, X.shape[2]).std(0) + 1e-9
    wv = fit_clogit((X - mu) / sd, y); o = np.argsort(-np.abs(wv))[:4]
    print(f"  weights {k[:3]+k[-2:]}: " + ', '.join(f"{NAMES[j]}={wv[j]:+.2f}" for j in o))
print(f"wall time {time.time()-t0:.1f}s")
