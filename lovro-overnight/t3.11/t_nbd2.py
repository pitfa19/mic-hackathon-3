from common import *
import sol
from scipy import ndimage as ndi
m, cfg = connect()
FULL_WELL, DAMAGE = 2500.0, 1e5
def flu(t=0.05, n=512): return m.acquisition.acquire_camera_image(CameraType.FLUCAM, n, t)
def blob(a):
    a = ndi.gaussian_filter(a.astype(float), 1); b = a - np.median(a); mk = b > 0.5 * b.max(); ii, jj = np.nonzero(mk)
    return ii.mean(), jj.mean(), math.sqrt(mk.sum() / math.pi), float(a.max())
m.optics.spot_size_index = 9
def peak(v):
    m.optics.intensity = float(v); return -blob(flu(0.05).data)[3]
v0 = min(np.arange(0.46, 0.501, 0.005), key=peak); v0 = min(np.arange(v0 - 0.005, v0 + 0.0051, 0.001), key=peak)
m.optics.intensity = float(v0); b = blob(flu(0.05).data)
print('crossover I %.4f, flu spot at %.1f %.1f r %.1f' % (v0, b[0], b[1], b[2]))
m.optics.projector_mode = ProjectorMode.DIFFRACTION
cl0 = m.optics.camera_length.value.nominal
f = flu(0.05); d = f.data.astype(float); _, _, r_flu, _ = blob(d)
field0 = f.metadata.binary_result.pixel_size.x * d.shape[0] * 1e3
current = m.detectors.screen.measure_current()
r_nat = r_flu * 4096 / d.shape[0]; rate0 = current / 1.602e-19 / (math.pi * r_nat ** 2)
cls = sorted(v.nominal for v in m.optics.camera_length.available_values)
ok = [c for c in cls if rate0 * (cl0 / c) ** 2 < 0.3 * DAMAGE and field0 * cl0 / c >= 40.0]
cl = min(ok, key=lambda c: abs(field0 * cl0 / c - 80.0)) if ok else max(c for c in cls if field0 * cl0 / c >= 40.0)
m.optics.camera_length.value = next(v for v in m.optics.camera_length.available_values if v.nominal == cl)
rate = rate0 * (cl0 / cl) ** 2; frames = 18; exposure = float(np.clip(0.5 * FULL_WELL * frames / rate, 0.01, 2.0))
print('current %.3g A, field0 %.1f mrad (cl0 %.3f), r_flu %.1f -> rate0 %.3g; CL %.3f rate %.3g exposure %.2f' % (current, field0, cl0, r_flu, rate0, cl, rate, exposure))
m.detectors.screen.retract()
cfg.get_value('twin.camlog=reset')
st = CameraAcquisitionSettings(camera_detector=CameraType.BM_CETA, size=1024, exposure_time=exposure, frame_combining=frames)
img = m.acquisition.acquire_camera_image_advanced(st); pat = img.data.astype(float)
np.save('/private/tmp/claude-501/s/406865741606/scratchpad/nbd.npy', pat)
bt = json.loads(cfg.get_value('twin.mtruth'))['last']; print('truth', {k: bt[k] for k in bt if k not in ('objects',)})
print('camlog', {k: v for k, v in json.loads(cfg.get_value('twin.camlog'))['frames'][-1].items() if k in ('full_well_fraction', 'peak_rate_e_per_native_px_s', 'overexposed', 'damage_risk')})
print('pattern px %.4g  (field %.1f mrad)' % (img.metadata.binary_result.pixel_size.x, field0 * cl0 / cl))
mis, uvw, dd = truth_mis(m, cfg, 'MgO_small_cubes') if False else (None, None, None)
m.optics.projector_mode = ProjectorMode.IMAGING
