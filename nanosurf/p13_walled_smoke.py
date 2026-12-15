"""Synthetic smoke tests for the walled Nanosurf tasks (1.12, 3.15, 3.16, 3.17). NO claimed scores: hardware
and the SharePoint data are walled. Each block compares the baseline idea in t112_quality.py / t315_317_smoke.py
with the dossier method on the same simulator and seed. Usage: .venv/bin/python p13_walled_smoke.py
"""
import warnings, numpy as np
from scipy.ndimage import grey_dilation, gaussian_filter
from scipy.stats import spearmanr
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, WhiteKernel, ConstantKernel as C

warnings.filterwarnings("ignore")
rng = np.random.default_rng(7)

# ---------------- 1.12 image quality: noise vs tip blunting on a synthetic silicon-like surface
def surface(n=128):
    z = gaussian_filter(rng.normal(size=(n, n)), 1.2); return z / z.std() * 0.3           # ~0.3 nm rms roughness
def tip(img, r):
    if r == 0: return img
    yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
    prof = -0.05 * (yy ** 2 + xx ** 2)                                                       # parabolic apex
    return grey_dilation(img, structure=prof)
def scan(z, noise, r):
    t = tip(z, r)
    return t + noise * rng.normal(size=z.shape), t + noise * rng.normal(size=z.shape)
def q_base(a, b):        # t112 baseline: trace/retrace first-difference correlation
    return np.mean([np.corrcoef(np.diff(a, axis=i).ravel(), np.diff(b, axis=i).ravel())[0, 1] for i in (0, 1)])
def q_spec(a, b):        # dossier: trace/retrace spectral coherence-weighted resolvable bandwidth (0..1)
    A, B = np.fft.rfft2(a - a.mean()), np.fft.rfft2(b - b.mean())
    fy = np.fft.fftfreq(a.shape[0])[:, None]; fx = np.fft.rfftfreq(a.shape[1])[None, :]
    k = np.sqrt(fy ** 2 + fx ** 2); bins = np.linspace(0, 0.5, 33)
    coh = []
    for lo, hi in zip(bins[:-1], bins[1:]):
        m = (k >= lo) & (k < hi)
        cxy = np.abs((A[m] * np.conj(B[m])).sum()) ** 2 / ((np.abs(A[m]) ** 2).sum() * (np.abs(B[m]) ** 2).sum())
        coh.append(cxy)
    return float(np.mean(np.array(coh) > 0.5))
rows = []
for noise in (0.0, 0.03, 0.1, 0.3):
    for r in (0, 2, 4, 8):
        z = surface(); a, b = scan(z, noise, r)
        detail = np.corrcoef(np.diff(tip(z, r), axis=1).ravel(), np.diff(z, axis=1).ravel())[0, 1] * (1 / (1 + noise / 0.1))
        rows.append((noise, r, q_base(a, b), q_spec(a, b), detail))
R = np.array(rows)
print("1.12 SYNTH grid noise x tip radius (16 images); truth proxy = detail fidelity x SNR factor")
print(f"     Spearman vs truth proxy: t112 gradient agreement {spearmanr(R[:,2], R[:,4])[0]:.3f} | coherent bandwidth {spearmanr(R[:,3], R[:,4])[0]:.3f}")
print(f"     sensitivity to tip blunting at noise 0: t112 {R[0,2]:.3f}->{R[3,2]:.3f} | coherent bandwidth {R[0,3]:.3f}->{R[3,3]:.3f}")

# ---------------- 3.15 fastest WaveMode-like settings under a trace/retrace limit (first-order loop + gain)
x = np.arange(512); surf = np.sin(x / 16) + .25 * np.cos(x / 4)
def scan_err(speed, gain):
    def run(s):
        z = s[0]; out = []
        a = min(gain / speed, 1.95)
        for h in s:
            z += a * (h - z); out.append(z)
        return np.array(out)
    tr = run(surf); re = run(surf[::-1])[::-1]
    return float(np.sqrt(np.mean((tr - re) ** 2)) + 0.01 * rng.normal())
LIMIT = 0.15
def feasible_grid():
    n = 0; best = 0
    for sp in np.geomspace(1, 32, 16):
        for g in np.linspace(0.2, 1.9, 12):
            n += 1
            if scan_err(sp, g) <= LIMIT: best = max(best, sp)
    return best, n
def bo(budget=30):
    X, y = [], []
    pts = rng.uniform([0, 0.2], [np.log(32), 1.9], (6, 2))
    for p in pts: X.append(p); y.append(scan_err(np.exp(p[0]), p[1]))
    gp = GaussianProcessRegressor(C(1) * RBF([1, 0.5]) + WhiteKernel(1e-4), normalize_y=True)
    while len(X) < budget:
        gp.fit(np.array(X), np.array(y))
        cand = rng.uniform([0, 0.2], [np.log(32), 1.9], (2000, 2))
        mu, sd = gp.predict(cand, return_std=True)
        from scipy.stats import norm
        pfeas = norm.cdf((LIMIT - mu) / np.maximum(sd, 1e-6))
        nxt = cand[np.argmax(cand[:, 0] * pfeas)]                     # speed x P(feasible)
        X.append(nxt); y.append(scan_err(np.exp(nxt[0]), nxt[1]))
    ok = np.array(y) <= LIMIT
    return float(np.exp(np.array(X)[ok, 0].max())) if ok.any() else 0.0, budget
g_best, g_n = feasible_grid(); b_best, b_n = bo()
print(f"3.15 SYNTH limit trace/retrace RMS {LIMIT}: grid search fastest feasible speed {g_best:.2f} in {g_n} scans | "
      f"constrained GP-BO {b_best:.2f} in {b_n} scans")

# ---------------- 3.16 find a bump near an optical estimate: shrinking grid vs GP active search (contacts)
def probe(p, t): return np.exp(-np.sum((p - t) ** 2, -1) / 72) + rng.normal(0, .002, p.shape[:-1])
errs_g, errs_b = [], []
for trial in range(30):
    t = rng.uniform(-12, 12, 2)
    g = np.zeros(2); n = 0
    for step in (8, 4, 2, 1):
        P = g + step * np.mgrid[-1:2, -1:2].reshape(2, -1).T; s = probe(P, t); g = P[s.argmax()]; n += 9
    errs_g.append(np.linalg.norm(g - t))
    P = list(rng.uniform(-14, 14, (6, 2))); S = [probe(p, t) for p in P]
    gp = GaussianProcessRegressor(C(1) * RBF(6.0) + WhiteKernel(1e-5), normalize_y=True)
    while len(P) < 20:
        gp.fit(np.array(P), np.array(S)); cand = rng.uniform(-14, 14, (1500, 2))
        mu, sd = gp.predict(cand, return_std=True); p = cand[np.argmax(mu + 1.5 * sd)]
        P.append(p); S.append(probe(p, t))
    gp.fit(np.array(P), np.array(S)); cand = rng.uniform(-14, 14, (6000, 2))
    errs_b.append(np.linalg.norm(cand[np.argmax(gp.predict(cand))] - t))
print(f"3.16 SYNTH 30 trials: shrinking grid 36 contacts mean err {np.mean(errs_g):.3f} | GP-UCB 20 contacts mean err {np.mean(errs_b):.3f}")

# ---------------- 3.17 vertical wall x=f(y,z): next point by farthest triangle centre vs GP variance
def wall(yz): return .08 * np.sin(6 * yz[:, 0]) * np.cos(5 * yz[:, 1])
grid = np.stack(np.meshgrid(np.linspace(0, 1, 40), np.linspace(0, 1, 40)), -1).reshape(-1, 2)
def run(policy, n0=40, add=40):
    yz = rng.random((n0, 2))
    for _ in range(add):
        gp = GaussianProcessRegressor(C(.01) * RBF(.2) + WhiteKernel(1e-6), normalize_y=True).fit(yz, wall(yz))
        cand = rng.random((800, 2))
        if policy == "gap":
            gap = np.linalg.norm(cand[:, None] - yz[None], axis=2).min(1); nxt = cand[gap.argmax()]
        else:
            nxt = cand[gp.predict(cand, return_std=True)[1].argmax()]
        yz = np.vstack([yz, nxt])
    gp = GaussianProcessRegressor(C(.01) * RBF(.2) + WhiteKernel(1e-6), normalize_y=True).fit(yz, wall(yz))
    return float(np.sqrt(np.mean((gp.predict(grid) - wall(grid)) ** 2)))
e_gap = np.mean([run("gap") for _ in range(5)]); e_gp = np.mean([run("gpvar") for _ in range(5)])
print(f"3.17 SYNTH 40+40 points, 5 runs: wall RMS error farthest-gap {e_gap:.5f} | GP-variance {e_gp:.5f}")
