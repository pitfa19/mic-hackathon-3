from common import *
import sol
from scipy import ndimage as ndi
m, cfg = connect()
def flu(t=0.05, n=512):
    return m.acquisition.acquire_camera_image(CameraType.FLUCAM, n, t)
sol.set_mag(m, 94000); m.detectors.screen.insert(); m.optics.spot_size_index = 9
cfg.get_value('twin.mtruth')
for v in (0.75, 0.55, 0.50, 0.48):
    m.optics.intensity = v
    for t in (0.5, 2.0):
        f = flu(t); d = ndi.gaussian_filter(f.data.astype(float), 3)
        b = d - np.median(d); mk = b > 0.5 * b.max(); ii, jj = np.nonzero(mk)
        bt = json.loads(cfg.get_value('twin.mtruth'))['last']
        print('I %.2f t %.1f max %.0f med %.1f  blob centre (%.0f,%.0f) r %.1f px | truth kind %s radius %s centre %s' % (v, t, f.data.max(), np.median(f.data), ii.mean(), jj.mean(), math.sqrt(mk.sum()/math.pi), bt.get('kind'), bt.get('radius_nm'), np.round(bt.get('centre_nm'), 0)))
print('screen current', m.detectors.screen.measure_current())
m.detectors.screen.retract()
