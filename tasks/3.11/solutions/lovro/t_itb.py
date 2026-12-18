"""dev (truth): offset the probe with beam shift, then image_to_beam; is the field centre on the probe afterwards?"""
from common import *
import za_sol as S
m, cfg = connect(); za.prepare(m, 'MgO_small_cubes', seed=3102)
m.optics.projector_mode = ProjectorMode.IMAGING; m.specimen.stage.absolute_move(StagePosition(z=0.0, a=0.0, b=0.0))
S.eucentric(m); S.centre_particle(m)
spot0, int0 = m.optics.spot_size_index, m.optics.intensity
I0, b, J = S.acquire_beam(m, 94000); spotN = m.optics.spot_size_index
d = m.optics.deflectors
def probe_truth():
    m.optics.projector_mode = ProjectorMode.DIFFRACTION
    m.acquisition.acquire_camera_image(CameraType.BM_CETA, 256, 0.005)
    p = np.array(json.loads(cfg.get_value('twin.mtruth'))['last']['centre_nm']); m.optics.projector_mode = ProjectorMode.IMAGING
    return p
def field_truth():
    S.set_mag(m, 94000); m.optics.spot_size_index = spot0; m.optics.intensity = int0
    S.shot(m, 256, 0.1); return np.array(json.loads(cfg.get_value('twin.mtruth'))['last']['centre_nm'])
for off in ((40, -25), (-30, -50)):
    b0 = d.beam_shift; m.optics.spot_size_index = spotN
    d.beam_shift = Point(b0.x + off[0] * 1e-9, b0.y + off[1] * 1e-9)
    m.optics.intensity = I0; pr = probe_truth()
    ok = S.image_to_beam(m, I0, spot0, int0)
    fc = field_truth()
    print('OFF %s: image_to_beam %s, field centre - probe = %s nm' % (off, ok, np.round(fc - pr, 1)), flush=True)
    print('  ', S.LOG[-1], flush=True)
    d.beam_shift = b0
