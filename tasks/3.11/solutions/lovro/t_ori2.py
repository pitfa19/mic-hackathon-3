"""dev: centre the condensed beam on the axis (FluCam), NBD at CL ~0.46, save pattern png + spots"""
from common import *
import sol, importlib.util as _u
from PIL import Image
_sp = _u.spec_from_file_location('c2', HERE.parent / 't3.13' / 'skills' / 'center_c2_aperture.py'); c2 = _u.module_from_spec(_sp); _sp.loader.exec_module(c2)
m, cfg = connect(); c2._beam.__defaults__ = (0.1,)
tag = sys.argv[1] if len(sys.argv) > 1 else 'x'
m.optics.projector_mode = ProjectorMode.IMAGING
m.detectors.screen.insert(); mag0 = 94000; i0 = c2._acquire(m, mag0); print('acquire I', i0); J = c2._centre_beam(m); b = c2._beam(m); print('beam centred at', np.round(b['c'], 3), 'r', round(b['r'], 3), 'bs', m.optics.deflectors.beam_shift)
nb = sol.NBD(m); nb.setup()
cl_vals = list(m.optics.camera_length.available_values)
v = min(cl_vals, key=lambda v: abs(v.nominal - 0.46)); cl_old = m.optics.camera_length.value.nominal
m.optics.camera_length.value = v; nb.rate *= (cl_old / v.nominal) ** 2
nb.exposure = float(np.clip(0.5 * sol.FULL_WELL * nb.frames / nb.rate, 0.01, 2.0))
pat, kpx = nb.acquire(); tr = json.loads(cfg.get_value('twin.mtruth'))['last']; print('beam truth', {k: tr.get(k) for k in ('radius_nm', 'centre_nm', 'spots', 'transmitted')}); np.save(SCRATCH / ('pat_%s.npy' % tag), pat)
k, I, c, rd = sol.spots(pat, kpx)
print('kpx %.4f centre %s: %d spots' % (kpx, c, len(k)))
for kk, ii in sorted(zip(k.tolist(), I.tolist()), key=lambda t: -t[1])[:14]: print('  (%.2f, %.2f) |k| %.2f I %.0f' % (kk[0], kk[1], math.hypot(*kk), ii))
a = np.log1p(np.clip(pat - np.median(pat), 0, None)); a /= a.max()
Image.fromarray((a * 255).astype(np.uint8)).resize((512, 512)).save(SCRATCH / ('pat_%s.png' % tag))
nb.to_imaging()
sol.set_mag(m, 94000); print('truth', truth_mis(m, cfg, sys.argv[2] if len(sys.argv) > 2 else 'MgO_small_cubes'))
