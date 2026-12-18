from common import *
import za_sol as S
from scipy import ndimage as ndi
m, cfg = connect()
I0 = m.optics.intensity; print('I0', I0, 'spot', m.optics.spot_size_index, 'mag', m.optics.magnification.value.nominal)
def cen_nm(a, px):
    a = ndi.gaussian_filter(a.astype(float), 2); b = a - np.median(a); w = np.clip(b - 0.5 * b.max(), 0, None)
    n = a.shape[0]; ys, xs = np.mgrid[0:n, 0:n]
    return np.array([((w * xs).sum() / w.sum() - (n - 1) / 2) * px, ((n - 1) / 2 - (w * ys).sum() / w.sum()) * px]) * 1e9, math.sqrt((b > 0.5 * b.max()).sum() / math.pi) * px * 1e9
for dI in (0.06, 0.04, 0.02):
    m.optics.intensity = I0 + dI
    rate = S.imaging_rate(m)
    scr = m.detectors.screen; scr.insert()
    f = m.acquisition.acquire_camera_image(CameraType.FLUCAM, 512, 0.1); fc, fr = cen_nm(f.data, f.metadata.binary_result.pixel_size.x)
    scr.retract()
    if rate > 0.3e5: print(dI, 'rate too high %.3g' % rate); continue
    c = m.acquisition.acquire_camera_image(CameraType.BM_CETA, 512, 0.05); cc, cr = cen_nm(c.data, c.metadata.binary_result.pixel_size.x)
    print('dI %.2f rate %.3g: flucam centroid %s r %.0f nm | ceta centroid %s r %.0f nm | diff %s' % (dI, rate, np.round(fc, 1), fr, np.round(cc, 1), cr, np.round(cc - fc, 1)))
m.optics.intensity = I0; scr = m.detectors.screen; scr.insert()
f = m.acquisition.acquire_camera_image(CameraType.FLUCAM, 512, 0.1); fc, fr = cen_nm(f.data, f.metadata.binary_result.pixel_size.x); scr.retract()
print('crossover flucam centroid', np.round(fc, 1), 'r', round(fr, 1))
print('camlog', [(x.get('overexposed'), x.get('damage_risk')) for x in json.loads(cfg.get_value('twin.camlog'))['frames']][-3:])
