from common import *
import sol
m, cfg = connect()
def flu(t=0.05, n=512):
    return m.acquisition.acquire_camera_image(CameraType.FLUCAM, n, t)
def blob(a):
    b = a - np.median(a); mk = b > 0.5 * b.max(); ii, jj = np.nonzero(mk)
    return ii.mean(), jj.mean(), math.sqrt(mk.sum() / math.pi), float(a.max())
def truth():
    last = json.loads(cfg.get_value("twin.mtruth"))["last"]; return last.get('centre_nm'), last.get('radius_nm'), last.get('kind')
sol.set_mag(m, 94000)
m.detectors.screen.insert()
print('intensity', m.optics.intensity, 'spot', m.optics.spot_size_index)
m.optics.spot_size_index = 9
for v in (0.75, 0.6, 0.55, 0.5, 0.48, 0.46):
    m.optics.intensity = v; f = flu(); d = f.data.astype(float)
    print('I %.3f  flu blob (r,c,rad px,max) %s  px %.3g  truth %s' % (v, np.round(blob(d), 1).tolist(), f.metadata.binary_result.pixel_size.x, truth()))
