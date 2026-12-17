import numpy as np


def gradient(a,b):
    # Identical calculation to baseline/t112_quality.py
    q = np.mean([np.corrcoef(np.diff(a,axis=i).ravel(), np.diff(b,axis=i).ravel())[0,1]
                 for i in (0,1)])
    return dict(score=float(q))


def difference(a,b):
    # Absolute disagreement in nm, bounded for readability. Offset invariant.
    return dict(score=float(1/(1+np.std(a-b)/0.1)))
