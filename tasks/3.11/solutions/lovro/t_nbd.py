from common import *
import sol
from scipy import ndimage as ndi
m, cfg = connect()
def flu(t=0.05, n=512): return m.acquisition.acquire_camera_image(CameraType.FLUCAM, n, t)
def blob(a):
    a = ndi.gaussian_filter(a.astype(float), 1); b = a - np.median(a); mk = b > 0.5 * b.max(); ii, jj = np.nonzero(mk)
    return ii.mean(), jj.mean(), math.sqrt(mk.sum() / math.pi), float(a.max())
sa = m.optics.aperture_mechanisms.get_mechanism('SA'); sa.retract()
sol.set_mag(m, 94000)
m.detectors.screen.insert(); m.optics.projector_mode = ProjectorMode.IMAGING
m.optics.spot_size_index = 9
res = []
for v in np.arange(0.40, 0.62, 0.02):
    m.optics.intensity = float(v); f = flu(0.1); b = blob(f.data)
    bt = json.loads(cfg.get_value('twin.mtruth'))['last']
    res.append((v, b)); print('I %.2f flu blob r,c %.0f %.0f rad %.1f max %.0f | truth radius %s centre %s' % (v, b[0], b[1], b[2], b[3], bt.get('radius_nm'), np.round(bt.get('centre_nm'), 0)))
