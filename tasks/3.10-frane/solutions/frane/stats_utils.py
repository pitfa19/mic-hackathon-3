"""Small statistics helpers used by reproduce.py: exact binomial intervals, bootstrap over scans, Fisher test."""
from __future__ import annotations

import numpy as np
from scipy.stats import beta, fisher_exact


def clopper_pearson(k: int, n: int, confidence: float = 0.95):
    """Exact two-sided interval for a proportion k/n."""
    a = 1.0 - confidence
    lo = 0.0 if k == 0 else float(beta.ppf(a / 2, k, n - k + 1))
    hi = 1.0 if k == n else float(beta.ppf(1 - a / 2, k + 1, n - k))
    return lo, hi


def clopper_pearson_upper(k: int, n: int, confidence: float = 0.95) -> float:
    """Exact one-sided upper limit for a proportion k/n."""
    return 1.0 if k >= n else float(beta.ppf(confidence, k + 1, n - k))


def bootstrap_ci(values, stat=np.mean, n_boot: int = 5000, seed: int = 42, confidence: float = 0.95):
    """(estimate, low, high): percentile bootstrap over scans, fixed seed (same recipe as the saved intervals of the final run)."""
    v = np.asarray(values, dtype=float)
    est = float(stat(v))
    if v.size < 2:
        return est, est, est
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, v.size, size=(n_boot, v.size))
    boots = np.array([stat(v[row]) for row in idx]) if stat is not np.mean else v[idx].mean(axis=1)
    a = (1 - confidence) / 2
    return est, float(np.quantile(boots, a)), float(np.quantile(boots, 1 - a))


def fisher_two_sided(k1: int, n1: int, k2: int, n2: int) -> float:
    """Two-sided Fisher exact p for k1 of n1 against k2 of n2."""
    return float(fisher_exact([[k1, n1 - k1], [k2, n2 - k2]])[1])
