from common import *
import za_sol as S
m, cfg = connect(); sample = sys.argv[1] if len(sys.argv) > 1 else 'MgO_small_cubes'
def truth():
    m.optics.projector_mode = ProjectorMode.IMAGING; r = truth_mis(m, cfg, sample)[0]; m.optics.projector_mode = ProjectorMode.DIFFRACTION; return r
T = time.time()
nb = S.NBD(m); print('kpx', nb.kpx)
if len(sys.argv) > 2: S.tilt_to(m, *np.radians([float(sys.argv[2]), float(sys.argv[3])]))
print('start truth %.1f mrad at %s' % (truth(), np.round(np.degrees(S.tilts(m)), 3)))
S.coarse_search(m, nb); print('after coarse truth %.1f  (%.0f s)' % (truth(), time.time() - T))
S.fine_align(m, nb, truth=truth); print('final truth %.1f mrad at %s  (%.0f s)' % (truth(), np.round(np.degrees(S.tilts(m)), 3), time.time() - T))
nb.restore()
cl = json.loads(cfg.get_value('twin.camlog'))['frames']; print('over', sum(f.get('overexposed', 0) for f in cl), 'damage', sum(f.get('damage_risk', 0) for f in cl))
