"""NBD pattern analysis: discs, the ZOLZ lattice and its origin, node intensities, Laue-circle offset"""
import math
import numpy as np
from scipy import ndimage as ndi

def _bg(img, size):
    f = 8
    n = (img.shape[0] // f) * f
    small = img[:n, :n].reshape(n // f, f, n // f, f).mean((1, 3))
    b = ndi.median_filter(small, size=max(3, int(size / f)) | 1)
    return ndi.zoom(b, f, order=1)[:img.shape[0], :img.shape[1]]

def central(pat):
    p = pat - np.median(pat)
    sm = ndi.gaussian_filter(p, 3)
    c = np.array(np.unravel_index(sm.argmax(), sm.shape), float)
    lit = sm > 0.5 * sm.max()
    lab, _ = ndi.label(lit); lit = lab == lab[int(c[0]), int(c[1])]
    c = np.array(ndi.center_of_mass(np.where(lit, p, 0)))
    return p, c, math.sqrt(lit.sum() / math.pi)

def disc_sum(p, y, x, rd):
    y0, y1, x0, x1 = int(y - 2 * rd), int(y + 2 * rd) + 1, int(x - 2 * rd), int(x + 2 * rd) + 1
    if y0 < 0 or x0 < 0 or y1 > p.shape[0] or x1 > p.shape[1]: return None, None
    sub = p[y0:y1, x0:x1]; sy, sx = np.indices(sub.shape)
    d = np.hypot(sy + y0 - y, sx + x0 - x)
    inner, ring = d <= 1.2 * rd, (d > 1.5 * rd) & (d <= 2 * rd)
    b = np.median(sub[ring]); w = np.clip(sub - b, 0, None) * inner
    val = float((sub[inner] - b).sum())
    cen = ((w * (sy + y0)).sum() / w.sum(), (w * (sx + x0)).sum() / w.sum()) if w.sum() > 0 else (y, x)
    return val, cen

def discs(pat, min_snr=8.0):
    """strong Bragg discs: positions (x right, y up; px from the central beam), integrated intensities"""
    p, c, rd = central(pat)
    sg = ndi.gaussian_filter(p, max(rd / 2, 1.5))
    r = sg - _bg(sg, 6 * rd)
    yy, xx = np.indices(p.shape); rr = np.hypot(yy - c[0], xx - c[1])
    # noise as a function of the distance from the central beam (the support's halo is noisy)
    edges = np.arange(0, rr.max() + 2 * rd, 2 * rd)
    idx = np.digitize(rr, edges)
    noise = np.zeros(len(edges) + 1)
    for k in np.unique(idx):
        q = r[idx == k]; noise[k] = 1.4826 * np.median(np.abs(q - np.median(q)))
    noise = np.maximum(noise, np.median(noise[noise > 0]) if (noise > 0).any() else 1.0)
    pk = (r == ndi.maximum_filter(r, int(2 * rd) | 1)) & (r > min_snr * noise[idx]) & (rr > 2.5 * rd)
    g, I = [], []
    for (y, x) in np.argwhere(pk):
        val, cen = disc_sum(p, y, x, rd)
        if val is None or val <= 0: continue
        g.append((cen[1] - c[1], c[0] - cen[0])); I.append(val)
    g, I = np.array(g).reshape(-1, 2), np.array(I)
    o = np.argsort(-I)
    return g[o], I[o], c, rd, p

def lattice(g, I, rd, nmax=14):
    """2D lattice through the strong discs: basis B (columns, px), origin o (px from the central beam)"""
    P = g[:nmax]
    if len(P) < 3: return None
    cand = [P[i] - P[j] for i in range(len(P)) for j in range(len(P)) if i != j] + list(P)
    cand = [v for v in cand if np.hypot(*v) > 3 * rd]
    cand.sort(key=lambda v: np.hypot(*v))
    W = np.sqrt(I[:nmax]); res_all = []
    for b1 in cand[:12]:
        for b2 in cand[:30]:
            cr = abs(b1[0] * b2[1] - b1[1] * b2[0]) / (np.hypot(*b1) * np.hypot(*b2))
            if cr < 0.4: continue
            B = np.column_stack([b1, b2])
            o = np.zeros(2)
            for _ in range(4):
                n = np.round(np.linalg.solve(B, (P - o).T)).T
                o = np.median(P - (B @ n.T).T, axis=0)
            n = np.round(np.linalg.solve(B, (P - o).T)).T
            ok = np.hypot(*(P - o - (B @ n.T).T).T) < 0.35 * rd + 2
            res_all.append(((W * ok).sum() / W.sum(), abs(np.linalg.det(B)), B, o, ok.sum()))
    if not res_all: return None
    fmax = max(r[0] for r in res_all)
    _, _, B, o, nok = max((r for r in res_all if r[0] >= 0.92 * fmax), key=lambda r: r[1])
    # least-squares refinement of B and o on the indexed discs
    n = np.round(np.linalg.solve(B, (P - o).T)).T
    ok = np.hypot(*(P - o - (B @ n.T).T).T) < 0.35 * rd + 2
    X = np.column_stack([n[ok], np.ones(ok.sum())])
    if ok.sum() >= 4 and np.linalg.matrix_rank(X) == 3:
        sol, *_ = np.linalg.lstsq(X, P[ok], rcond=None)
        B2, o2 = sol[:2].T, sol[2]
        if min(np.hypot(*B2[:, 0]), np.hypot(*B2[:, 1])) > 3 * rd and abs(np.linalg.det(B2)) > 0.3 * abs(np.linalg.det(B)):
            B, o = B2, o2
    return B, o, int(ok.sum())

def nodes(p, c, rd, B, o, rmax):
    """integrated intensity at every lattice node within rmax of the origin (g relative to the lattice origin)"""
    nmax = int(rmax / min(np.hypot(*B[:, 0]), np.hypot(*B[:, 1]))) + 2
    G, I = [], []
    for i in range(-nmax, nmax + 1):
        for j in range(-nmax, nmax + 1):
            if i == 0 and j == 0: continue
            g = B @ np.array([i, j], float)
            if np.hypot(*g) > rmax: continue
            x, y = c[1] + o[0] + g[0], c[0] - (o[1] + g[1])
            val, _ = disc_sum(p, y, x, rd)
            if val is None: continue
            G.append(g); I.append(max(val, 0.0))
    return np.array(G).reshape(-1, 2), np.array(I)

def laue_u(G, I, power=1.0):
    w = I ** power; w = w / w.sum()
    M = (w[:, None, None] * G[:, :, None] * G[:, None, :]).sum(0)
    rhs = (w * (G ** 2).sum(1))[:, None] * G
    return -np.linalg.solve(M, rhs.sum(0))

def analyse(pat, rmax_frac=None):
    g, I, c, rd, p = discs(pat)
    L = lattice(g, I, rd)
    if L is None: return None
    B, o, nok = L
    rmax = 1.5 * max(pat.shape) if rmax_frac is None else rmax_frac * min(c[0], c[1], pat.shape[0] - c[0], pat.shape[1] - c[1])
    G, In = nodes(p, c, rd, B, o, rmax)
    return dict(B=B, o=o, nok=nok, G=G, I=In, rd=rd, c=c, ndisc=len(g))

def fit_laue(G, I, K, kpx, ts=(6, 9, 13, 18, 25, 35), span=2500.0, step=25.0):
    """Laue-circle centre C (px) from node intensities: I_n = A_shell * sinc^2(t s_n),
    s_n = (|g|^2 - 2 g.C) / (2K) px -> nm^-1. Per-shell amplitudes by least squares; returns C, t, residual."""
    gg = (G ** 2).sum(1)
    shells = np.round(np.sqrt(gg) / 3).astype(int)
    _, sh = np.unique(shells, return_inverse=True); nsh = sh.max() + 1
    Iw = I / (I.max() + 1e-12)
    def resid(Cs, t):
        s = (gg[None, :] - 2 * Cs @ G.T) / (2 * K) * kpx
        M = np.sinc(t * s) ** 2                                         # (nC, nnodes)
        res = np.zeros(len(Cs))
        for k in range(nsh):
            j = sh == k
            num = (M[:, j] * Iw[j]).sum(1); den = (M[:, j] ** 2).sum(1) + 1e-12
            A = np.clip(num / den, 0, None)
            res += ((Iw[j][None, :] - A[:, None] * M[:, j]) ** 2).sum(1)
        return res
    best = None
    ax = np.arange(-span, span + 1e-9, step)
    Cs = np.array(np.meshgrid(ax, ax)).reshape(2, -1).T
    for t in ts:
        r = resid(Cs, t); i = r.argmin()
        if best is None or r[i] < best[0]: best = (r[i], Cs[i], t)
    # refine around the best
    for st in (step / 5, step / 25):
        ax = np.arange(-5 * st * 5, 5 * st * 5 + 1e-9, st)
        Cs = best[1] + np.array(np.meshgrid(ax, ax)).reshape(2, -1).T
        for t in np.linspace(best[2] * 0.7, best[2] * 1.3, 7):
            r = resid(Cs, t); i = r.argmin()
            if r[i] < best[0]: best = (r[i], Cs[i], t)
    return best[1], best[2], best[0]

def friedel(G, I):
    """symmetry signal: sum over Friedel pairs of g (I(g) - I(-g)) / (I(g) + I(-g)), weighted by pair strength; 0 at a
    zone axis. Returns (D (px), number of pairs)."""
    key = {tuple(np.round(g, 3)): i for i, g in enumerate(G)}
    D = np.zeros(2); W = 0.0; n = 0
    for i, g in enumerate(G):
        j = None
        for k2, g2 in enumerate(G):
            if np.hypot(*(g + g2)) < 1.0: j = k2; break
        if j is None or j < i: continue
        s = I[i] + I[j]
        if s <= 0: continue
        w = math.sqrt(s)
        D += w * g * (I[i] - I[j]) / s; W += w; n += 1
    return (D / W if W > 0 else None), n
