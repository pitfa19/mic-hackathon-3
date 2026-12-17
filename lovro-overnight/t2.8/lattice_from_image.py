"""2.8: absolute in-plane lattice from the image. All c2db STEM images share one pixel size, PX = 0.0502 A/px
(calibrated on training hexagonal cells, IQR 0.0499-0.0505). The two shortest independent full-height autocorrelation
peaks are the in-plane lattice translations. They replace the retrieved template's a and b when their shape agrees
with the template (same a/b ratio within TOL, and for a = b cells the angle); otherwise the template is kept.
Reads dev `image` only. Run: python lattice_from_image.py [train] -> dev_predictions_lattice.json; train = validate on
train rows (absolute a error vs truth), which needs no dev data."""
import io, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
from PIL import Image
from scipy.ndimage import maximum_filter
HERE = Path(__file__).resolve().parent
TRAIN = HERE.parent / "ext" / "c2db-stem" / "train.parquet"
PX, THR, TOL, GUARD = 0.0502, 0.85, 0.06, 0.15


def lattice_vectors(b):
    im = np.asarray(Image.open(io.BytesIO(b["bytes"])).convert("L"), float); im = im - im.mean()
    F = np.fft.fft2(im, s=(512, 512)); A = np.fft.fftshift(np.real(np.fft.ifft2(np.abs(F) ** 2)))
    ov = np.fft.fftshift(np.real(np.fft.ifft2(np.abs(np.fft.fft2(np.ones_like(im), s=(512, 512))) ** 2))); A = A / np.maximum(ov, 1)
    y, x = np.indices(A.shape) - 256; r = np.hypot(x, y)
    m = (A == maximum_filter(A, 7)) & (r > 12) & (r < 150) & (y >= 0) & ~((y == 0) & (x < 0))
    ys, xs = np.nonzero(m); v = A[ys, xs]
    if len(v) == 0: return None
    keep = v > THR * v.max(); ys, xs = ys[keep], xs[keep]
    vec = []
    for yy, xx in zip(ys, xs):
        p = A[yy - 1:yy + 2, xx - 1:xx + 2]
        dx = 0.5 * (p[1, 0] - p[1, 2]) / (p[1, 0] - 2 * p[1, 1] + p[1, 2]); dy = 0.5 * (p[0, 1] - p[2, 1]) / (p[0, 1] - 2 * p[1, 1] + p[2, 1])
        vec.append([xx - 256 + np.clip(dx, -.5, .5), yy - 256 + np.clip(dy, -.5, .5)])
    vec = np.array(vec); vec = vec[np.argsort(np.linalg.norm(vec, axis=1))]
    t1 = vec[0]
    for t in vec[1:]:                                              # shortest vector not parallel to t1
        s = abs(t1[0] * t[1] - t1[1] * t[0]) / (np.linalg.norm(t1) * np.linalg.norm(t))
        if s > 0.3: return t1 * PX, t * PX
    return t1 * PX, None


def apply(cell, vecs):
    """template cell [a b c al be ga] -> cell with a, b from the image if shapes agree; second value = used?"""
    if vecs is None: return cell, False
    t1, t2 = vecs; a, b, ga = cell[0], cell[1], cell[5]; L1 = np.linalg.norm(t1)
    if abs(L1 / min(a, b) - 1) > GUARD: return cell, False        # not the template's shortest translation
    if abs(a - b) / a < 0.01:                                      # a = b cell (hexagonal or square)
        if t2 is not None:
            L2 = np.linalg.norm(t2); ang = np.degrees(np.arccos(abs(np.dot(t1, t2)) / (L1 * L2)))
            exp = 60.0 if abs(ga - 120) < 1 or abs(ga - 60) < 1 else 90.0
            if abs(L2 / L1 - 1) > TOL or abs(ang - exp) > 6: return cell, False
        c = np.array(cell, float); c[0] = c[1] = L1; return c, True
    if t2 is None: return cell, False
    L2 = np.linalg.norm(t2); lo, hi = sorted([a, b])
    if abs((L2 / L1) / (hi / lo) - 1) > TOL: return cell, False
    c = np.array(cell, float)
    if a <= b: c[0], c[1] = L1, L2
    else: c[0], c[1] = L2, L1
    return c, True


if __name__ == "__main__":
    split = json.load(open(HERE / "dev_split.json")); dev_ids = set(split["dev_ids"])
    if len(sys.argv) > 1 and sys.argv[1] == "train":
        from p8_stem_ref import structure
        g = pd.read_parquet(TRAIN, columns=["id", "answer", "image"]); g = g[~g.id.isin(dev_ids)]
        err, used = [], 0
        for a, b in zip(g.answer, g.image):
            cell = np.array(structure(a)[0]); c, u = apply(cell, lattice_vectors(b)); used += u
            if u: err.append(abs(c[0] - cell[0]))
        print("note: the true cell stands in for the template here, so this checks the measurement, not the guard")
        err = np.array(err)
        print("train rows %d: image lattice used on %d (%.0f %%); |a error| median %.4f A, mean %.4f, share < 0.03 A %.2f"
              % (len(g), used, 100 * used / len(g), np.median(err), err.mean(), np.mean(err < 0.03)))
        sys.exit()
    d = pd.read_parquet(TRAIN, columns=["id", "image"]); d = d[d.id.isin(dev_ids)]
    V = {k: lattice_vectors(b) for k, b in zip(d.id, d.image)}
    P = json.load(open(HERE / "dev_predictions.json")); out = dict(P); n = {}
    for name in ("fusion", "ranker"):
        out[name + "+lattice"] = {}; n[name] = 0
        for k, p in P[name].items():
            if p is None: out[name + "+lattice"][k] = None; continue
            c, u = apply(np.array(p[0]), V[k]); n[name] += u
            out[name + "+lattice"][k] = [np.asarray(c).tolist(), p[1], p[2]]
    json.dump(out, open(HERE / "dev_predictions_lattice.json", "w"))
    print("image lattice used:", n, "of", len(d))
