"""Seven seeded blur and noise controls from the original AFM sensitivity analysis."""
import numpy as np
from scipy.ndimage import gaussian_filter

SWEEP = (0.005, 0.01, 0.02, 0.04, 0.08)


def cases(zf, zb, ef, eb, digest):
    rng = np.random.default_rng(int(digest[16:32], 16))
    for level, sigma in ((1, 1.0), (2, 2.0)):
        u, v = rng.normal(0, 0.02, (2, *zf.shape))
        yield (f"blurnoise{level}", gaussian_filter(zf, sigma) + u, gaussian_filter(zb, sigma) + v,
               gaussian_filter(ef, sigma), gaussian_filter(eb, sigma))
    fb, bb, fe, be = (gaussian_filter(v, 1.5) for v in (zf, zb, ef, eb))
    for s in SWEEP:
        u, v = rng.normal(0, s, (2, *zf.shape))
        yield f"sweep{s}", fb + u, bb + v, fe, be
