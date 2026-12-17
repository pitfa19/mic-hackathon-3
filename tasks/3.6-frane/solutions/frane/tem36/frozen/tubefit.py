"""Measure a nanotube's diameter from one image. Sees pixels, pixel size, focus and the instrument's published constants; never the truth.

Model: each wall is a thin cylinder of carbon atoms (graphene density) at radius d/2 - 0.34 nm * j. Its projected phase goes
through the microscope's blur and focus; the result is a 1-D profile across the tube. `d` is the diameter through the OUTER
wall's atom centres, the scorer's definition, so no edge offset is needed.
Caution: these are the same textbook optics the simulator uses. A real microscope would fit less well.
"""
import functools, math
import numpy as np
from scipy import ndimage, optimize, special

LAM, CS, SIG = 2.5079e-3, 1e6, 7.288e-3      # 200 kV wavelength nm, Cs nm, rad/(V nm)
FS = 5.3                                      # rms focal spread nm (Cc 1.4 mm, 0.64 eV, 1 ppm), recomputed in focal_spread()
FE_A = np.array([.0893, .2563, .7570, 1.0487, .3575])   # Peng 1996, carbon, A
FE_B = np.array([.2465, 1.7100, 6.4094, 18.6113, 50.2523])  # A^2
NA, GAP = 38.2, .34                           # atoms/nm^2 of graphene; wall spacing nm
DU = .05                                      # profile step nm
HALF = 16.                                    # profile half width nm used in the fit
DS = np.arange(.4, 24.001, .04)
WMAX = 10


def focal_spread():
    de, e = math.hypot(.64 / 200e3, 1e-6), 200 / 510.999
    return math.hypot(1.4e6 * de * (1 + e) / (1 + e / 2), 2 * 1.4e6 * 1e-6)


def allowed(d, w):
    return w == 1 or d - 2 * GAP * (w - 1) >= .69


@functools.lru_cache(8)
def bank(focus, px, alpha_s, half=HALF + 1.5):
    """Profiles (intensity - 1) for every allowed (d, walls), on u = -half..half step DU."""
    dx, N = DU, 4096
    k = np.fft.fftfreq(N, dx)
    s2 = (k / 10 / 2) ** 2                    # (k/2)^2 in 1/A^2
    V = 47.878 * (FE_A * np.exp(-np.outer(s2, FE_B + .5))).sum(1) * 1e-3   # V nm^3 per atom, B = 0.5 A^2
    amp = SIG * NA * V
    grad = 2 * np.pi * (focus * LAM * k + CS * LAM ** 3 * k ** 3)
    es = np.exp(-.5 * (grad * alpha_s) ** 2)
    xh, wh = np.polynomial.hermite_e.hermegauss(5)
    T = [(w / wh.sum(), np.exp(-1j * (np.pi * LAM * (focus + focal_spread() * x) * k ** 2 + .5 * np.pi * CS * LAM ** 3 * k ** 4)) * es) for x, w in zip(xh, wh)]
    f = k * px
    mtf = np.sinc(f) * np.exp(-(f / .25) ** 2)
    n = int(round(half / dx))
    keep = np.arange(-n, n + 1) % N
    walls = lambda r: 2 * np.pi * r * special.j0(2 * np.pi * np.abs(k) * r)
    P, D, W = [], [], []
    for d in DS:
        acc = np.zeros(N)
        for w in range(1, WMAX + 1):
            if not allowed(d, w):
                break
            acc = acc + walls(d / 2 - GAP * (w - 1))
            phi = np.fft.ifft(amp * acc).real / dx
            F = np.fft.fft(np.exp(1j * phi) - 1)
            I = sum(q * np.abs(1 + np.fft.ifft(F * t)) ** 2 for q, t in T) - 1
            P.append(np.fft.ifft(np.fft.fft(I) * mtf).real[keep].astype(np.float32)); D.append(d); W.append(w)
    return np.array(P), np.array(D), np.array(W)


def _detrend(M, u):
    """Remove the best constant + slope from each row."""
    B = np.stack([np.ones_like(u), u / np.abs(u).max()], 1)
    Qm, _ = np.linalg.qr(B)
    return M - (M @ Qm) @ Qm.T


AMP = (1., .1)   # expected signal strength relative to the model, and its spread


def _gain(tp, tt, s2, amp=AMP):
    """Drop in squared misfit when a template is added, strength near amp[0]; penalised so no tube = 0."""
    lam = s2 / amp[1] ** 2
    a = (tp + lam * amp[0]) / (tt + lam)
    return 2 * a * tp - a * a * tt - lam * (a - amp[0]) ** 2, a


class Profiler:
    def __init__(self, img, px):
        self.img = np.asarray(img, float) / np.median(img)
        self.c, self.px = ndimage.spline_filter(self.img, 3), px

    def lines(self, th, curv, u, s, o=0.):
        """Image sampled on (s, u): s along the tube, u across; path bends as o + curv s^2 / 2."""
        n = self.img.shape[0]
        uu = u[None, :] + o + .5 * curv * s[:, None] ** 2
        x, y = s[:, None] * math.cos(th) - uu * math.sin(th), s[:, None] * math.sin(th) + uu * math.cos(th)
        return ndimage.map_coordinates(self.c, [y / self.px + (n - 1) / 2, x / self.px + (n - 1) / 2], order=3, prefilter=False, mode="nearest")


def measure(img, px, focus, alpha_s, length=30., search=8., th0=None, dth=.25):
    """dict: d, lo, hi (68 %), walls, z (detection strength), amp, theta, curv, offset, and the straightened profile and model."""
    P, D, W = bank(focus, px, alpha_s)
    pr = Profiler(img, px)
    s = np.arange(-length / 2, length / 2 + 1e-9, .2)
    # coarse: every angle, every offset within `search`, thinned templates
    st = 4                                              # 0.2 nm steps
    u = np.arange(-round(HALF / DU), round(HALF / DU) + 1, st) * DU
    mid = P.shape[1] // 2
    iu = mid + np.round(u / DU).astype(int)
    key = np.round(D / .04).astype(int)
    thin = np.flatnonzero((key % 5 == 0) & ((W <= 4) | (W % 2 == 0)))
    T = _detrend(P[thin][:, iu].astype(float), u)
    TT = (T ** 2).sum(1)
    no = round(search / .2)
    U = np.arange(-(len(u) // 2) - no, len(u) // 2 + no + 1) * .2
    ths = np.deg2rad(np.arange(0, 180, 2.))
    if th0 is not None:                                 # direction already known from the survey
        ths = ths[np.abs((ths - th0 + np.pi / 2) % np.pi - np.pi / 2) <= dth]
    prof = np.array([pr.lines(t, 0., U, s).mean(0) for t in ths])
    win = lambda p: np.lib.stride_tricks.sliding_window_view(p, len(u))
    res = prof - ndimage.median_filter(prof, (1, 41))
    s2 = (1.4826 * np.median(np.abs(res))) ** 2
    best = []
    for i, p in enumerate(prof):
        g, _ = _gain(_detrend(win(p), u) @ T.T, TT, s2)
        j = np.unravel_index(g.argmax(), g.shape)
        best.append((g[j], i, (j[0] - no) * .2, j[1]))
    best.sort(reverse=True)
    # refine angle, offset, bend for the few best starts
    def cost(v, full=False):
        p = pr.lines(v[0], v[2] * 1e-3, u, s, v[1]).mean(0)
        g, _ = _gain(_detrend(p[None], u) @ T.T, TT, s2)
        return -g.max()
    pick, used = [], []
    for g, i, o, _ in best:
        if all(min(abs(i - k), 90 - abs(i - k)) > 3 for k in used):
            used.append(i); pick.append((ths[i], o))
        if len(pick) == 4:
            break
    fits = []
    for t, o in pick:
        r = optimize.minimize(cost, [t, o, 0.], method="Nelder-Mead", options=dict(initial_simplex=[[t, o, 0], [t + .02, o, 0], [t, o + .15, 0], [t, o, 1.5]], xatol=1e-3, fatol=1e-3 * s2, maxiter=160))
        pen = r.fun + s2 * (r.x[2] / 2.) ** 2            # bends of radius < 500 nm are unlikely
        fits.append((pen, r.x))
    _, (t, o, cv) = min(fits, key=lambda f: f[0])
    z = math.sqrt(max(-min(f[0] for f in fits), 0) / s2)
    # fine: every (d, walls), small offsets
    uf = np.arange(-round(HALF / DU), round(HALF / DU) + 1, 2) * DU     # 0.1 nm steps
    L = pr.lines(t, cv * 1e-3, uf, s, o)
    p = L.mean(0)
    nb = 10
    bl = np.array([b.mean(0) for b in np.array_split(L, nb)])
    v = _detrend(bl - bl.mean(0), uf).var() / (nb - 1) * nb / nb   # variance of the mean profile
    pd = _detrend(p[None], uf)[0]
    iu = mid + np.round(uf / DU).astype(int)
    corr = px / .1                                        # 0.1 nm samples of 0.2 nm pixels: not independent
    offs = np.arange(-8, 9)
    G = np.empty((len(offs), len(D))); A = np.empty_like(G)
    s2f = max(v, 1e-12)
    for q, k in enumerate(offs):
        Tf = _detrend(P[:, iu - k].astype(float), uf)
        G[q], A[q] = _gain(Tf @ pd, (Tf ** 2).sum(1), s2f * corr)
    i = np.unravel_index(G.argmax(), G.shape)
    chi = ((pd ** 2).sum() - G[i]) / (len(uf) / corr) / corr
    chi2 = chi / max(v, 1e-12)                            # misfit in units of the noise: about 1 for a lone tube
    s2f = max(v, chi)                                     # misfit counts as noise
    lp = G / (2 * s2f * corr); lp -= lp.max()
    w = np.exp(lp).sum(0)
    od = np.argsort(D, kind="stable"); cw = np.cumsum(w[od]) / w.sum()
    q = lambda f: float(D[od][np.searchsorted(cw, f)])
    kbest = offs[i[0]]
    model = A[i] * P[i[1], iu - kbest]
    pw = np.bincount(W, w, WMAX + 1) / w.sum()
    return dict(chi=float(chi2), noise=float(v), d=q(.5), lo=q(.16), hi=q(.84), dbest=float(D[i[1]]), walls=int(pw.argmax()), pwalls=float(pw.max()), z=float(z), amp=float(A[i]), theta=float(t),
                offset=float(o + kbest * DU), curv=float(cv * 1e-3), u=uf, prof=p, model=model + (p - model).mean())
