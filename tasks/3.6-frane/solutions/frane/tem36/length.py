"""Tube length from survey lines (post-hoc work, not part of the frozen agent). Ported from the scripts that wrote REPORT2 to read the
saved run records instead of the raw run folders; the estimate side reads only survey lines and the log line.

Result (see README): does not work well enough. Cut-off tubes count as "at least this long"; a log-normal length is fitted with a
correction because long tubes cross a field more often.
"""
import math

import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm

from .saved import load_json
from . import recipes
from .tables import DEV

HALF, EDGE = 1024., 60.
QS = (np.arange(1000) + .5) / 1000


def lines(rec, tmax=60):
    L = []
    for s in rec["surveys"]:
        if s["t"] > tmax: continue
        for l in s["lines"]:
            p = np.array(l["xy"]); L.append((l["length"], int(np.abs(p[0]).max() < HALF - EDGE) + int(np.abs(p[-1]).max() < HALF - EDGE)))
    return L


def fit(L, W=2 * HALF):
    """Log-normal length. A tube is seen with chance ~ (l + W pi/4); seen whole, cut once or cut twice as for a straight line in a square."""
    x = np.array([max(a, 30.) for a, _ in L]); k = np.array([b for _, b in L]); u = np.linspace(math.log(50), math.log(3e5), 500); l = np.exp(u); dl = u[1] - u[0]

    def nll(t):
        m, s = t[0], math.exp(t[1]); p = norm.pdf(u, m, s) * dl; c = W * math.pi / 4; Z = (p * (l + c)).sum()
        g = norm.pdf(np.log(x), m, s) / x; surv = np.array([(p * (l > a)).sum() for a in x]); more = np.array([(p * np.maximum(l - a, 0)).sum() for a in x])
        like = np.where(k == 2, g * np.maximum(c - x, 20.), np.where(k == 1, surv, more / c)); return -np.log(np.maximum(like, 1e-300)).sum() + len(x) * math.log(Z) + .5 * ((s - .5) / .3) ** 2
    r = min((minimize(nll, (m, -.7), method="Nelder-Mead") for m in (6.5, 8., 9.5)), key=lambda r: r.fun)
    return math.exp(r.x[0]), math.exp(r.x[1])


def evaluate():
    """Leave-one-out length estimates for the 27 test recipes at 60 s. Returns the table of the second report."""
    runs = load_json("runs_final.json.gz"); R = recipes.load_training()
    A = []
    for r in R:
        L = lines(runs[r["name"]]); A.append((int(r["name"][1:]), r["log"], r["length"], fit(L), len(L), sum(b == 2 for _, b in L)))
    nm = np.array([a[0] for a in A]); t = np.array([a[2] for a in A]); f = np.array([a[3] for a in A]); y = np.log(t[:, 0]); g = np.log(f[:, 0]); test = ~np.isin(nm, [int(d[1:]) for d in DEV])
    lg = np.array([[np.log(a[1][k]) if k != "temperature_C" else a[1][k] / 50 for k in a[1]] for a in A]); one = np.ones((len(A), 1)); s0 = np.median(t[:, 1]); z = norm.ppf(QS)

    def loo(X):
        o = np.zeros(len(y))
        for i in range(len(y)):
            j = np.arange(len(y)) != i; b = np.linalg.lstsq(X[j], y[j], rcond=None)[0]; o[i] = np.clip(X[i] @ b, np.log(300), np.log(4500))
        return o
    P = {"same length for all (mean of the others)": loo(one), "log rule": loo(np.hstack([one, lg])), "images alone": g, "images, recalibrated": loo(np.hstack([one, g[:, None]])), "images and log together": loo(np.hstack([one, lg, g[:, None]]))}
    W = {}; out = {}
    for n, p in P.items():
        sp = f[:, 1] if n == "images alone" else np.full(len(y), s0); W[n] = np.array([np.abs(np.exp(p[i] + sp[i] * z) - t[i, 0] * np.exp(t[i, 1] * z)).mean() for i in range(len(y))])
        out[n] = dict(median_off_pct=float(100 * np.median(np.exp(np.abs(p - y)[test]) - 1)), distribution_error_nm=float(W[n][test].mean()))
    for n in list(P)[2:]:
        d = (W["log rule"] - W[n])[test]; out[n].update(gain=float(d.mean()), gain_se=float(d.std(ddof=1) / len(d) ** .5), better=int((d > 0).sum()), of=int(len(d)))
    N = np.array([a[4] for a in A]); B = np.array([a[5] for a in A])
    out["lines"] = dict(total=int(N[test].sum()), both_ends=int(B[test].sum()), share=float(B[test].sum() / N[test].sum()), per_recipe_min=int(B[test].min()), per_recipe_max=int(B[test].max()))
    over = np.exp(g - y)[test]; out["images_alone_median_ratio"] = float(np.median(over)); out["images_alone_worst_ratio"] = float(np.min(over))
    return out
