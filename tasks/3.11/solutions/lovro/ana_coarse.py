import numpy as np, math, sys
sys.path.insert(0, '.')
import nbdlib as N
from ana_grid import mis, target
D = np.load(sys.argv[1]); R, A, ab = D['R'], D['A'], D['ab']
rows = []
for k in range(len(ab)):
    pat = D['pats'][k].astype(float); g, I, c, rd, p = N.discs(pat)
    tot = float(np.clip(p, 0, None).sum()); cen = I.sum() if len(I) else 0
    p0, c0, rd0 = N.central(pat); yy, xx = np.indices(pat.shape); inner = np.hypot(yy - c0[0], xx - c0[1]) <= 1.5 * rd0
    trans = float(p0[inner].sum())
    rows.append((mis(R, A, *ab[k])[0], len(g), I.sum() / trans, (I > 0.05 * I.max()).sum() if len(I) else 0, np.sqrt(I).sum() / np.sqrt(trans)))
X = np.array(rows)
for j, name in ((1, 'ndisc'), (2, 'diffracted/transmitted'), (3, 'n strong'), (4, 'sum sqrt I')):
    order = np.argsort(-X[:, j]); print('%-24s top-5 by metric -> mis' % name, np.round(X[order[:5], 0], 1), ' corr', np.round(np.corrcoef(X[:, 0], X[:, j])[0, 1], 2))
print('true best mis on grid', np.round(np.sort(X[:, 0])[:5], 1))
