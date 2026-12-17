"""Lattice translation length from an image's autocorrelation: the shortest non-central autocorrelation peaks are the
shortest lattice translations (in px), refined to sub-pixel precision by a 3x3 quadratic fit."""
import io
import numpy as np
from PIL import Image
from scipy.ndimage import maximum_filter

THR = 0.25


def acf_peaks(b, n_peaks=3, rmin=12):
    im = np.asarray(Image.open(io.BytesIO(b["bytes"])).convert("L"), float); im = im - im.mean()
    F = np.fft.fft2(im, s=(512, 512)); A = np.fft.fftshift(np.real(np.fft.ifft2(np.abs(F) ** 2)))
    A /= A[256, 256]
    # normalise by overlap area so far peaks are not suppressed
    ov = np.fft.fftshift(np.real(np.fft.ifft2(np.abs(np.fft.fft2(np.ones_like(im), s=(512, 512))) ** 2))); A = A * ov[256, 256] / np.maximum(ov, 1)
    y, x = np.indices(A.shape) - 256; r = np.hypot(x, y)
    m = (A == maximum_filter(A, 7)) & (r > rmin) & (r < 140) & (y >= 0) & ~((y == 0) & (x < 0))   # half plane
    ys, xs = np.nonzero(m); v = A[ys, xs]; keep = v > THR * v.max()
    ys, xs = ys[keep], xs[keep]
    out = []
    for yy, xx in zip(ys, xs):
        p = A[yy - 1:yy + 2, xx - 1:xx + 2]
        dx = 0.5 * (p[1, 0] - p[1, 2]) / (p[1, 0] - 2 * p[1, 1] + p[1, 2]); dy = 0.5 * (p[0, 1] - p[2, 1]) / (p[0, 1] - 2 * p[1, 1] + p[2, 1])
        out.append(np.hypot(xx - 256 + np.clip(dx, -.5, .5), yy - 256 + np.clip(dy, -.5, .5)))
    out = np.sort(out)
    return out[:n_peaks] if len(out) else np.array([np.nan])
