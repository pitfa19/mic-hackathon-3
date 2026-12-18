"""dev: truth-labelled coarse metric on a tilt grid: (ndisc, frac) at crossover and with a spread beam vs. truth
misorientation of the particle under the beam. args: sample seed span step"""
from common import *
import za_sol as S
sys.path.insert(0, str(HERE)); import ana_grid as G
from mlm3 import zone_axis as Z
sample, seed, span, step = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
m, cfg = connect(); za.prepare(m, sample, seed=seed); cfg.get_value('twin.lod=meso')
m.specimen.stage.absolute_move(StagePosition(z=0.0, a=0.0, b=0.0)); S.eucentric(m); S.centre_particle(m)
I0, b, Jnm = S.acquire_beam(m, 94000); ok = S.beam_to_image_centre(m, I0); nb = S.NBD(m)
S.beam_search(m, nb, rmax_nm=40.0 if ok else 75.0, wide=not ok); nb.acquire()
t = json.loads(cfg.get_value('twin.mtruth'))['last']; cx, cy = t['centre_nm']
sp = Z.ms.build(sample); T = sp.truth(cx - 30, cy - 30, cx + 30, cy + 30)
P = [p for p in T['particles'] if Z.ms.material(p['material']).kind == 'crystal']
p = min(P, key=lambda p: math.hypot(p['x_nm'] - cx, p['y_nm'] - cy)); print('beam particle', p['material'], 'at', round(p['x_nm'] - cx, 1), round(p['y_nm'] - cy, 1), 'spots', t['spots'])
R = np.array(p['orientation_matrix'], float); A = np.array(Z.ms.material(p['material']).structure.A, float)
t0 = S.tilts(m); ax = np.arange(-span, span + 1e-9, step); rows = []
for da in ax:
    for db in ax:
        S.tilt_to(m, t0[0] + math.radians(da), t0[1] + math.radians(db)); a, bb = np.degrees(S.tilts(m))
        q = S.measure_quick(nb); tt = json.loads(cfg.get_value('twin.mtruth'))['last']
        m.optics.intensity = I0 + 0.001; q2 = S.measure_quick(nb); m.optics.intensity = I0
        mis, z = G.mis(R, A, a, bb)
        rows.append((a, bb, mis, q['ndisc'], q['frac'], q2['ndisc'], q2['frac'], tt['spots']))
        print('%6.2f %6.2f  mis %6.1f %-12s  x %3d %.4f  s %3d %.4f  spots %s' % (a, bb, mis, z, q['ndisc'], q['frac'], q2['ndisc'], q2['frac'], tt['spots']), flush=True)
S.tilt_to(m, *t0); nb.restore()
np.save(SCRATCH / ('rgrid_%s_%d.npy' % (sample, seed)), np.array(rows))
X = np.array(rows); print('best by crossover', X[np.lexsort((X[:, 4], X[:, 3]))[-1]][:3], 'by spread', X[np.lexsort((X[:, 6], X[:, 5]))[-1]][:3], 'min mis', X[np.argmin(X[:, 2])][:3])
