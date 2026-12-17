"""Is it one tube or a bundle, and how wide are the tubes in it? Works on the straightened profile from tubefit.measure; never the truth.

Bundle model: n equal tubes in a compact hexagonal stack lying flat, so seen from above their axes sit on half-pitch columns holding
whole numbers of tubes. All compact stacks are tried (several centres, random tie-breaks), not one particular filling order.
Pitch = diameter + 0.34 nm or somewhat more (the widest tube sets it)."""
import functools, math
import numpy as np
import tubefit as tf

NMAX = 14


@functools.lru_cache(1)
def patterns():
    """Column counts (half-pitch steps) of compact stacks of 2..NMAX tubes; (columns, counts matrix, n)."""
    rng = np.random.default_rng(0); L = np.array([(a + b / 2, b * math.sqrt(3) / 2) for a in range(-7, 8) for b in range(-7, 8)]); S = set()
    for c in ((0, 0), (.5, 0), (.25, math.sqrt(3) / 4), (.5, math.sqrt(3) / 6), (0, math.sqrt(3) / 3)):
        r = np.hypot(*(L - c).T)
        for _ in range(60):
            o = np.argsort(r + rng.uniform(0, 1e-3, len(r)))
            for n in range(2, NMAX + 1):
                x = np.round(2 * L[o[:n], 0]).astype(int); k = np.bincount(x - x.min()); S.add(tuple(k))
    S = sorted(S, key=lambda k: (sum(k), k)); m = max(map(len, S))
    return np.array([np.pad(k, (0, m - len(k))) for k in S], float).T, np.array([sum(k) for k in S]), np.array([len(k) for k in S])


def fit_bundle(u, prof, v, focus, px, dmax=5.):
    """dict(d, lo, hi, pitch, walls, n, chi): chi = misfit / noise per independent sample. Diameter = typical tube of the bundle."""
    P, D, W = tf.bank(focus, px, 5.2e-5)
    C, N, M = patterns(); mid = P.shape[1] // 2; corr = px / (u[1] - u[0])
    B = np.stack([np.ones_like(u), u / np.abs(u).max()], 1); Q, _ = np.linalg.qr(B)
    det = lambda A: A - Q @ (Q.T @ A)
    y = det(prof - prof.mean()); s2 = v * corr; ud = np.arange(-mid, mid + 1) * tf.DU; yy = y @ y
    def run(i, p, o):
        """Best cost over all stacks with the leftmost column at o."""
        c = np.arange(C.shape[0]) * p / 2 + o
        T = det(np.interp((u[:, None] - c[None]).ravel(), ud, P[i], left=0, right=0).reshape(len(u), len(c))); G = T.T @ T; b = T.T @ y
        tp, tt = b @ C, ((G @ C) * C).sum(0); lam = s2 / .1 ** 2; a = (tp + lam) / (tt + lam)
        return (yy - 2 * a * tp + a * a * tt + lam * (a - 1) ** 2) / s2, a
    R = []
    key = np.round(D / .04).astype(int); idx = np.flatnonzero((key % 4 == 0) & (D >= .75) & (D <= dmax) & (W <= 4) & ~((W == 1) & (D > 3.)))
    for i in idx:
        for e in (0., .2, .45, .8):
            p = D[i] + tf.GAP + e
            for o in np.arange(-11., 2., .25):
                f, a = run(i, p, o); j = int(f.argmin()); R.append((f[j], i, e, o, j))
    R.sort(key=lambda r: r[0]); top = R[:10]; best = None; allr = [(r[0], D[r[1]], N[r[4]]) for r in R]
    for f0, i, e, o, j in top:
        for di in np.flatnonzero((np.abs(D - D[i]) < .13) & (W == W[i])):
            for e2 in (e - .1, e, e + .1):
                if e2 < -.05: continue
                for o2 in np.arange(o - .25, o + .26, .1):
                    f, a = run(di, D[di] + tf.GAP + e2, o2); k = int(f.argmin()); allr.append((f[k], D[di], N[k]))
                    if best is None or f[k] < best[0]: best = (f[k], di, e2, o2, k, a[k])
    f, i, e, o, j, a = best; m = len(u) / corr; A = np.array(allr); t = max(f / m, 1.)
    w = np.exp(-(A[:, 0] - f) / (2 * t)); w /= w.sum(); md = (w * A[:, 1]).sum(); sd = math.sqrt((w * (A[:, 1] - md) ** 2).sum())
    return dict(d=float(D[i]), mean=float(md), sd=float(sd), pitch=float(D[i] + tf.GAP + e), walls=int(W[i]), n=int(N[j]), nmean=float((w * A[:, 2]).sum()), cols=[int(v) for v in C[:M[j], j]], chi=float(f / m), amp=float(a))
