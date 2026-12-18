"""dev: record NBD patterns on a tilt grid around the current tilt + the truth orientation, for offline tuning"""
from common import *
import za_sol as S
m, cfg = connect(); sample = sys.argv[1] if len(sys.argv) > 1 else 'MgO_small_cubes'; tag = sys.argv[2] if len(sys.argv) > 2 else 'g1'
span = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0; nstep = int(sys.argv[4]) if len(sys.argv) > 4 else 9
m.optics.projector_mode = ProjectorMode.IMAGING
obj, d = za.object_at_centre(m, sample); print('object offset', d)
R = np.array(obj['R'], float); A = np.array(obj['structure'].A, float)
nb = S.NBD(m)
t0 = S.tilts(m); pats, ab = [], []
for i, da in enumerate(np.linspace(-span, span, nstep)):
    for j, db in enumerate(np.linspace(-span, span, nstep)):
        S.tilt_to(m, t0[0] + math.radians(da), t0[1] + math.radians(db))
        pats.append(nb.acquire().astype(np.float32)); ab.append(np.degrees(S.tilts(m)))
S.tilt_to(m, *t0)
np.savez_compressed(SCRATCH / ('grid_%s.npz' % tag), pats=np.array(pats), ab=np.array(ab), R=R, A=A, t0=np.degrees(t0), exposure=nb.exposure)
cl = json.loads(cfg.get_value('twin.camlog'))['frames']; print('frames', len(cl), 'over', sum(f.get('overexposed', 0) for f in cl), 'damage', sum(f.get('damage_risk', 0) for f in cl))
nb.restore()
