import numpy as np, math, sys
sys.path.insert(0, '.')
import nbdlib as N
from ana_grid import mis, target
D = np.load(sys.argv[1]); R, A, ab = D['R'], D['A'], D['ab']
tgt, z = target(R, A, *ab[len(ab) // 2])
rows = []
for k in range(len(ab)):
    nd = np.radians(tgt - ab[k]) * 1e3
    if np.hypot(*nd) > 30: continue
    r = N.analyse(D['pats'][k].astype(float))
    if r is None: continue
    d, n = N.friedel(r['G'], r['I'])
    kpx = 4.748 / np.hypot(*r['B'][:, 0])
    C, t, res = N.fit_laue(r['G'], r['I'], K=1 / 1.9687e-3 / kpx, kpx=kpx)
    rows.append((*nd, *d, *C, n))
X = np.array(rows); nd = X[:, :2]
for name, cols in (('friedel D', [2, 3]), ('fit C', [4, 5])):
    Y = X[:, cols]
    for lim in (10, 20, 30):
        j = np.hypot(*nd.T) < lim
        M, *_ = np.linalg.lstsq(np.column_stack([nd[j], np.ones(j.sum())]), Y[j], rcond=None)
        P = np.column_stack([nd[j], np.ones(j.sum())]) @ M
        # error expressed in mrad: invert the linear map
        Minv = np.linalg.pinv(M[:2])
        e = (Y[j] - P) @ Minv
        print('%-9s |need|<%d (n %d): map %s offset(mrad) %s, error rms %.2f mrad' % (name, lim, j.sum(), np.round(M[:2].T, 2).tolist(), np.round(-M[2] @ Minv, 2), np.sqrt((e ** 2).sum(1).mean())))
j = np.hypot(*nd.T) < 20
M, *_ = np.linalg.lstsq(np.column_stack([nd[j], np.ones(j.sum())]), X[j][:, [4, 5]], rcond=None)
print('fit C at need=0 (px):', np.round(M[2], 1), ' lattice origin o (px):', np.round(N.analyse(D['pats'][len(ab) // 2].astype(float))['o'], 1))
