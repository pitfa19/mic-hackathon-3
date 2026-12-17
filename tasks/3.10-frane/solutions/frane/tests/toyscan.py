"""A tiny made-up scan for tests: gaussian bumps, line offsets and noise. NOT the organisers' simulator, not used for any result."""
import numpy as np


def toy_scan(n_lines=160, n_cols=256, seed=0, blunt_from=None):
    """(trace, retrace) in nm. If blunt_from is given, every bump is smeared along the line from that line on."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[:n_lines, :n_cols].astype(np.float32)
    surface = np.zeros((n_lines, n_cols), np.float32)
    for _ in range(25):
        cy, cx, h, w = rng.uniform(0, n_lines), rng.uniform(0, n_cols), rng.uniform(2, 10), rng.uniform(3, 9)
        surface += (h * np.exp(-((y - cy) ** 2 + (x - cx) ** 2) / (2 * w * w))).astype(np.float32)
    if blunt_from is not None:
        k = np.ones(9, np.float32) / 9
        for r in range(blunt_from, n_lines):
            surface[r] = np.convolve(surface[r], k, mode="same")
    offsets = rng.normal(0, .3, (n_lines, 2)).astype(np.float32)
    trace = surface + offsets[:, :1] + rng.normal(0, .06, surface.shape).astype(np.float32)
    retrace = surface + offsets[:, 1:] + rng.normal(0, .06, surface.shape).astype(np.float32)
    return trace, retrace
