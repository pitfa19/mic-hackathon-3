"""dev: at the current particle (beam centred crossover, imaging mode), measure u at tilts, Jacobian, iterate"""
from common import *
import za_sol as S
m, cfg = connect(); sample = sys.argv[1] if len(sys.argv) > 1 else 'MgO_small_cubes'
nb = S.NBD(m)
def meas(tag=''):
    pat = nb.acquire(); g, I, c, rd = S.discs(pat); u = S.laue_u(g, I)
    tr = json.loads(cfg.get_value('twin.mtruth'))['last']
    a, b = np.degrees(S.tilts(m))
    print('%s a %.3f b %.3f: %d discs (rd %.1f) u %s | truth spots %s' % (tag, a, b, len(g), rd, None if u is None else np.round(u, 1), tr.get('spots')), flush=True)
    return u, pat
def mis():
    m.optics.projector_mode = ProjectorMode.IMAGING; r = truth_mis(m, cfg, sample); m.optics.projector_mode = ProjectorMode.DIFFRACTION; return r
u0, pat = meas('start'); np.save(SCRATCH / 'laue0.npy', pat); print('truth', mis())
t0 = S.tilts(m); d = math.radians(0.3); cols = []
for k in range(2):
    t = t0.copy(); t[k] += d; S.tilt_to(m, *t); u1, _ = meas('probe%d' % k); cols.append((u1 - u0) / d)
J = np.column_stack(cols); print('J (px per rad)', np.round(J, 0).tolist())
S.tilt_to(m, *t0)
for it in range(6):
    u, _ = meas('it%d' % it)
    step = -np.linalg.solve(J, u); step = np.clip(step, -math.radians(1.0), math.radians(1.0))
    print('   truth', mis(), 'step deg', np.round(np.degrees(step), 3))
    S.tilt_to(m, *(S.tilts(m) + step))
