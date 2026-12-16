import numpy as np, math, sys, itertools, time
sys.path.insert(0, '.')
import nbdlib as N
from scipy.optimize import minimize
def rx(t): c, s = math.cos(t), math.sin(t); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def ry(t): c, s = math.cos(t), math.sin(t); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def stage_rot(a, b): return ry(math.radians(b)) @ rx(math.radians(a))
def nearest_rot(R):
    U, _, Vt = np.linalg.svd(R); Q = U @ Vt
    if np.linalg.det(Q) < 0: U[:, -1] *= -1; Q = U @ Vt
    return Q
ZONES = [z for z in itertools.product(range(-3, 4), repeat=3) if any(z) and math.gcd(*[abs(v) for v in z]) == 1]
def mis(R, A, a, b, zs=None):
    beam = (stage_rot(a, b) @ nearest_rot(R)).T @ np.array([0, 0, 1.0]); beam /= np.linalg.norm(beam)
    best = (9, None)
    for z in (zs or ZONES):
        d = A.T @ np.array(z, float); d /= np.linalg.norm(d)
        ang = math.atan2(np.linalg.norm(np.cross(d, beam)), abs(d @ beam))
        if ang < best[0]: best = (ang, list(z))
    return best[0] * 1e3, best[1]
def target(R, A, a, b):
    _, z = mis(R, A, a, b)
    r = minimize(lambda p: mis(R, A, p[0], p[1], [z])[0], [a, b], method='Nelder-Mead', options=dict(xatol=1e-6, fatol=1e-7))
    return r.x, z
if __name__ == '__main__':
    D = np.load(sys.argv[1]); R, A, ab = D['R'], D['A'], D['ab']
    tgt, z = target(R, A, *ab[len(ab) // 2]); print('target tilt', np.round(tgt, 4), 'zone', z)
    rows = []
    for k in range(len(ab)):
        t = time.time(); r = N.analyse(D['pats'][k].astype(float))
        need = tgt - ab[k]
        if r is None: print(k, 'no lattice'); continue
        kpx = 4.748 / np.hypot(*r['B'][:, 0]) if abs(np.hypot(*r['B'][:, 0]) - 141) < 10 else 0.0337
        C, tt, res = N.fit_laue(r['G'], r['I'], K=1 / 1.9687e-3 / kpx, kpx=kpx); u = C
        rows.append((need[0], need[1], u[0], u[1]))
        if k % 24 == 0: print(k, 'need', np.round(need, 3), 'mis %.1f' % mis(R, A, *ab[k])[0], 'discs', r['ndisc'], 'idx', r['nok'], 'nodes', len(r['G']), '|B|', np.round(np.hypot(*r['B']), 1), 'o', np.round(r['o'], 1), 'C', np.round(u, 1), 'pred mrad %.1f' % (np.hypot(*u) / (1 / 1.9687e-3 / kpx) * 1e3), 't %.0f' % tt, '%.2fs' % (time.time() - t))
    X = np.array(rows); Kp = 1 / 1.9687e-3 / 0.0337
    th = X[:, 2:] / Kp * 1e3                         # fitted Laue-centre / K in mrad (detector frame)
    nd = np.radians(X[:, :2]) * 1e3                  # needed (da, db) in mrad
    near = np.hypot(*nd.T) < 25
    M, *_ = np.linalg.lstsq(nd[near], th[near], rcond=None)
    print('map need->theta (near):', np.round(M.T, 3).tolist())
    err = np.hypot(*(th - nd @ M).T)
    for lo, hi in ((0, 10), (10, 25), (25, 50), (50, 80), (80, 200)):
        j = (np.hypot(*nd.T) >= lo) & (np.hypot(*nd.T) < hi)
        if j.any(): print('  need %3d-%3d mrad: n %3d, error median %.1f mrad, 90%% %.1f' % (lo, hi, j.sum(), np.median(err[j]), np.percentile(err[j], 90)))
    np.save(sys.argv[1].replace('.npz', '_rows.npy'), X)
