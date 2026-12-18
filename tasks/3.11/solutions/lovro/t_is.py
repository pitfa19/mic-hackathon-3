"""dev: does image shift move the probe's image (21.5 kx) and the scored field centre? truth"""
from common import *
from scipy import ndimage as ndi
import za_sol as S
m, cfg = connect(); za.prepare(m, 'Au_on_holey_carbon', seed=3100)
m.optics.projector_mode = ProjectorMode.IMAGING; m.specimen.stage.absolute_move(StagePosition(z=0.0, a=0.0, b=0.0))
S.eucentric(m); S.centre_particle(m)
I0, b, J = S.acquire_beam(m, 94000)
d = m.optics.deflectors; i0 = d.image_shift
for dx, dy in ((0, 0), (200, 0), (0, 200), (-400, 0), (0, 0)):
    d.image_shift = Point(i0.x + dx * 1e-9, i0.y + dy * 1e-9)
    c = S.beam_centroid(m, I0)
    fc = json.loads(cfg.get_value('twin.mtruth'))['last']['centre_nm']
    print('IS (%+4d,%+4d)e-9: probe on camera %s nm, field centre (truth) %s' % (dx, dy, None if c is None else np.round(c, 1), np.round(fc, 1)), flush=True)
d.image_shift = i0
