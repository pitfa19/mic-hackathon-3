"""Find tubes in a low-magnification survey image. Sees pixels, pixel size and focus only; never the truth.

Model: the same tube optics as tubefit.py, at large underfocus, drawn as short line pieces in every direction (matched filter).
Strong pieces are kept, grouped into lines, and the film's hole rims (bright/dark steps on circles) are thrown out by a step test."""
import functools, math
import numpy as np
from scipy import ndimage, signal, special
import tubefit as tf

ALPHA_S = 5.2e-5
TEMPL = ((1.4, 1), (2.6, 2), (5., 3), (9., 4), (16., 6))


@functools.lru_cache(64)
def profile(d, w, focus, px, kind="tube"):
    """(u, intensity-1) across a tube; pixel blur included."""
    dx, N = .2, 8192
    k = np.fft.fftfreq(N, dx); s2 = (k / 20) ** 2
    amp = tf.SIG * tf.NA * 47.878 * (tf.FE_A * np.exp(-np.outer(s2, tf.FE_B + .5))).sum(1) * 1e-3
    r = [d / 2 - tf.GAP * j for j in range(w)]
    phi = np.fft.ifft(amp * sum(2 * np.pi * q * special.j0(2 * np.pi * np.abs(k) * q) for q in r)).real / dx
    grad = 2 * np.pi * (focus * tf.LAM * k + tf.CS * tf.LAM ** 3 * k ** 3)
    es = np.exp(-.5 * (grad * ALPHA_S) ** 2)
    T = np.exp(-1j * (np.pi * tf.LAM * focus * k ** 2 + .5 * np.pi * tf.CS * tf.LAM ** 3 * k ** 4)) * es
    I = np.abs(1 + np.fft.ifft(np.fft.fft(np.exp(1j * phi) - 1) * T)) ** 2 - 1
    f = k * px
    I = np.fft.ifft(np.fft.fft(I) * np.sinc(f) * np.exp(-(f / .25) ** 2) * (np.abs(f) < 1)).real
    return np.fft.fftshift(np.fft.fftfreq(N, 1 / (N * dx))), np.fft.fftshift(I)


L_NM, NANG = 80., 36
RH, PITCH = 500., 1400.          # the support's printed hole radius and pitch


@functools.lru_cache(4)
def kernels(shape, px, focus):
    from scipy import fft
    c = [n // 2 for n in shape]; R = int(math.ceil(75 / px))
    y, x = np.mgrid[-R:R + 1, -R:R + 1] * px
    K = []
    for a in range(NANG):
        t = math.pi * a / NANG; s, u = x * math.cos(t) + y * math.sin(t), -x * math.sin(t) + y * math.cos(t)
        win = special.expit((L_NM / 2 - np.abs(s)) / 3)
        for d, w in TEMPL:
            U, I = profile(d, w, focus, px)
            k = np.interp(u.ravel(), U, I).reshape(u.shape) * win * (np.abs(u) < 50)
            k = k - win * (np.abs(u) < 50) * (k.sum() / (win * (np.abs(u) < 50)).sum())
            n = math.sqrt((k ** 2).sum()); b = np.zeros(shape, np.float32); b[:2 * R + 1, :2 * R + 1] = k / n
            K.append(np.conj(fft.rfft2(np.roll(b, (-R, -R), (0, 1)), workers=4)).astype(np.complex64))
    return K


def response(G, px, focus):
    """z-score, direction index, template index: the best line piece centred on each pixel."""
    from scipy import fft
    D = np.clip(G - 1, -.25, .25); D = D - D.mean()
    n = D.shape[0]; N = fft.next_fast_len(n + int(120 / px), real=True); D0 = D; D = np.zeros((N, N), np.float32); D[:n, :n] = D0   # padded: no wrap-around
    K = kernels(D.shape, px, focus); F = fft.rfft2(D, workers=4)
    best = np.full(D0.shape, -9., np.float32); idx = np.zeros(D0.shape, np.int16)
    for i, k in enumerate(K):
        r = fft.irfft2(F * k, D.shape, workers=4)[:n, :n]
        m = r > best; best[m] = r[m]; idx[m] = i
    sd = 1.4826 * np.median(np.abs(np.diff(D0, axis=1))) / math.sqrt(2)   # white part of the noise, insensitive to many tubes
    return best / sd, idx // len(TEMPL), idx % len(TEMPL)


def holes(G, px, focus):
    """Phase (nm, image coordinates from the centre) of the hole grid, from the rims themselves."""
    n = G.shape[0]; D = np.clip(G - 1, -.04, .04)
    c = (np.arange(n) - (n - 1) / 2) * px
    from scipy import fft
    b = 4; m = n // b * b; D = D[:m, :m].reshape(m // b, b, m // b, b).mean((1, 3)); p = px * b; n = len(D)
    # rim: the gradient across the circle; template = sharp antisymmetric ring, as complex so either sign counts
    N = 2 * n; y, x = np.mgrid[:N, :N]; y = (y + N // 2) % N - N // 2; x = (x + N // 2) % N - N // 2
    r = np.hypot(x, y) * p - RH
    best = None; F = fft.rfft2(D - D.mean(), (N, N))
    for q in (0., 6.):
        k = np.exp(-((r - q) / 5.) ** 2); k -= k.mean()
        z = fft.irfft2(F * np.conj(fft.rfft2(k)), (N, N))
        best = np.abs(z) if best is None else np.maximum(best, np.abs(z))
    # fold the map of hole centres over the pitch
    ce = ((np.arange(N) + N // 2) % N - N // 2 - (n - 1) / 2) * p + 0.
    nb = int(round(PITCH / p)); ix = np.floor(np.mod(ce, PITCH) / PITCH * nb).astype(int)
    inside = np.abs(ce) < n * p / 2 + 350
    acc = np.zeros((nb, nb)); yy, xx = np.meshgrid(ix[inside], ix[inside], indexing="ij"); np.add.at(acc, (yy, xx), best[np.ix_(inside, inside)] ** 2)
    i, j = np.unravel_index(acc.argmax(), acc.shape)
    return (j + .5) * PITCH / nb, (i + .5) * PITCH / nb


def trace(Z, A, T, px, zhi, zlo, rim=None, maxlines=80):
    """Follow ridges of Z. Returns lines as dicts with points (nm from the image centre), strength and template per point."""
    n = Z.shape[0]; h = (n - 1) / 2; st = max(1, int(round(8 / px)))
    used = np.zeros(Z.shape, bool); out = []
    ang = A * (math.pi / NANG)
    yy, xx = np.indices(Z.shape)
    if rim is not None:
        X, Y = (xx - h) * px - rim[0], (yy - h) * px - rim[1]
        X -= np.round(X / PITCH) * PITCH; Y -= np.round(Y / PITCH) * PITCH
        R = np.hypot(X, Y); tang = np.abs(np.cos(ang - np.arctan2(Y, X))) < math.sin(math.radians(22))
        Z = np.where((np.abs(R - RH) < 24) & tang, 0, Z)
    b = int(round(16 / px)); Z = Z.copy(); Z[:b] = Z[-b:] = 0; Z[:, :b] = Z[:, -b:] = 0
    order = np.argsort(-Z, axis=None); order = order[:int((Z >= zhi).sum())]
    for o in order:
        y, x = divmod(int(o), n)
        if used[y, x]: continue
        if len(out) >= maxlines: break
        pts = [[(x, y, Z[y, x], T[y, x], ang[y, x])], []]
        for side in (0, 1):
            px_, py_, t = float(x), float(y), ang[y, x] + math.pi * side; gap = 0
            while True:
                qx, qy = px_ + st * math.cos(t), py_ + st * math.sin(t); best = None
                for k in range(-2, 3):
                    cx, cy = int(round(qx - k * math.sin(t))), int(round(qy + k * math.cos(t)))
                    if not (0 <= cx < n and 0 <= cy < n): continue
                    da = (ang[cy, cx] - t + math.pi / 2) % math.pi - math.pi / 2
                    v = Z[cy, cx] * (abs(da) < .3)
                    if best is None or v > best[0]: best = (v, cx, cy, da)
                if best is None: break
                u_ = used[min(max(int(round(qy)), 0), n - 1), min(max(int(round(qx)), 0), n - 1)]
                if best[0] < zlo or u_:
                    gap += .4 if u_ else 1           # longer patience while crossing another line
                    if gap > 5: break
                    px_, py_ = qx, qy; continue
                gap = 0; px_, py_ = float(best[1]), float(best[2]); t += .5 * best[3]
                pts[side].append((best[1], best[2], Z[best[2], best[1]], T[best[2], best[1]], t % math.pi))
                if len(pts[side]) > 500: break
        P = np.array(pts[1][::-1] + pts[0])
        # mark a corridor as used: side fringes of this line are not new lines
        fine = np.concatenate([np.linspace(P[i, :2], P[i + 1, :2], 9) for i in range(len(P) - 1)]) if len(P) > 1 else P[:, :2]
        wd = (10 + TEMPL[int(np.median(P[:, 3]))][0] * 1.2) / px + 2; r = int(math.ceil(wd)); dy, dx = np.mgrid[-r:r + 1, -r:r + 1]; disc = dx ** 2 + dy ** 2 <= wd ** 2
        ci = np.unique(np.round(fine).astype(int), axis=0)
        ys, xs = (ci[:, 1, None] + dy[disc]).ravel(), (ci[:, 0, None] + dx[disc]).ravel(); ok = (ys >= 0) & (xs >= 0) & (ys < n) & (xs < n)
        fresh = ~used[y, x]; used[ys[ok], xs[ok]] = True
        length = (len(P) - 1) * st * px + L_NM / 2
        out.append(dict(xy=(P[:, :2] - h) * px, z=P[:, 2], t=P[:, 3].astype(int), th=P[:, 4], length=float(length), score=float(np.sqrt((P[:, 2] ** 2).sum() * st * px / L_NM)), peak=float(P[:, 2].max())))
    return out


def join(L, reach=220., turn=.22):
    """Pieces that continue each other are one object."""
    L = list(L); again = True
    def end(l, k):                       # end point and outward direction
        p = l["xy"]; a, b = (p[0], p[min(3, len(p) - 1)]) if k == 0 else (p[-1], p[-1 - min(3, len(p) - 1)])
        v = a - b; return a, v / max(np.hypot(*v), 1e-9)
    while again:
        again, best = False, None
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                if len(L[i]["xy"]) < 3 or len(L[j]["xy"]) < 3 or abs(np.median(L[i]["t"]) - np.median(L[j]["t"])) > 1: continue
                for a in (0, 1):
                    for b in (0, 1):
                        (p, u), (q, v) = end(L[i], a), end(L[j], b); g = q - p; d = np.hypot(*g)
                        if d > reach or u @ v > -math.cos(2 * turn) or (d > 25 and (g @ u < d * math.cos(turn) or -(g @ v) < d * math.cos(turn))): continue
                        if best is None or d < best[0]: best = (d, i, j, a, b)
        if best:
            d, i, j, a, b = best; A, B = L[i], L[j]
            fa, fb = (slice(None, None, -1) if a == 0 else slice(None)), (slice(None) if b == 0 else slice(None, None, -1))
            M = {k: np.concatenate([A[k][fa], B[k][fb]]) for k in ("xy", "z", "t", "th")}
            M.update(length=A["length"] + B["length"] + d, score=float(math.hypot(A["score"], B["score"])), peak=max(A["peak"], B["peak"]))
            L = [l for k, l in enumerate(L) if k not in (i, j)] + [M]; again = True
    return sorted(L, key=lambda l: -l["peak"])


ZHI, ZLO, ZHI_SHORT = 8.8, 6.3, 10.4                      # set on empty development views


def drop_fringes(L, near=38.):
    """A weaker line running beside a stronger one over most of its length is that tube's own edge fringe."""
    L = sorted(L, key=lambda l: -l["peak"]); keep = []
    for l in L:
        p = l["xy"]; side = 0.
        for k in keep:
            if l["peak"] > .7 * k["peak"]: continue
            d = np.sqrt(((p[:, None] - k["xy"][None]) ** 2).sum(-1)); i = d.argmin(1)
            par = np.abs((l["th"] - k["th"][i] + math.pi / 2) % math.pi - math.pi / 2) < .25
            side = max(side, float(((d.min(1) < near) & par).mean()))
        if side < .5: keep.append(l)
    return keep


def find(G, px, focus, zhi=None, zlo=None, minlen=100.):
    zhi, zlo = zhi or ZHI, zlo or ZLO
    Z, A, T = response(G, px, focus)
    rim = holes(G, px, focus)
    L = drop_fringes(join([l for l in trace(Z, A, T, px, zhi, zlo, rim) if l["length"] >= minlen and (l["peak"] >= ZHI_SHORT or l["length"] >= 200)]))
    return L, rim, Z
