"""dev: which particle is under the beam after beam_search vs. at the image centre (truth). args: sample seed"""
from common import *
import za_sol as S
from mlm3 import zone_axis as Z
sample, seed = sys.argv[1], int(sys.argv[2])
m, cfg = connect(); za.prepare(m, sample, seed=seed); cfg.get_value('twin.lod=meso')
m.optics.deflectors.image_shift = Point(0.0, 0.0)
m.specimen.stage.absolute_move(StagePosition(z=0.0, a=0.0, b=0.0)); S.eucentric(m); S.centre_particle(m)
tr = json.loads(cfg.get_value('twin.mtruth'))['last']; ic = np.array(tr['centre_nm'])
sp = Z.ms.build(sample); T = sp.truth(ic[0] - 150, ic[1] - 150, ic[0] + 150, ic[1] + 150)
P = [(p['material'], np.array([p['x_nm'], p['y_nm']]) - ic) for p in T['particles'] if Z.ms.material(p['material']).kind == 'crystal']
P.sort(key=lambda p: np.hypot(*p[1])); print('crystals near the image centre:', [(p[0], np.round(p[1], 1)) for p in P[:6]])
I0, b, Jnm = S.acquire_beam(m, 94000); ok = S.beam_to_image_centre(m, I0); nb = S.NBD(m)
nb.acquire(); t = json.loads(cfg.get_value('twin.mtruth'))['last']; print('beam after to-centre at', np.round(np.array(t['centre_nm']) - ic, 1), 'spots', t['spots'])
S.beam_search(m, nb, rmax_nm=40.0 if ok else 75.0, wide=not ok); nb.acquire()
t = json.loads(cfg.get_value('twin.mtruth'))['last']; print('beam after search at', np.round(np.array(t['centre_nm']) - ic, 1), 'r', t['radius_nm'], 'spots', t['spots'])
print('\n'.join(S.LOG[-3:])); nb.restore()
