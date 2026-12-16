from common import *
import sol
from scipy import ndimage as ndi
m, cfg = connect()
sample = 'MgO_small_cubes'
m.optics.spot_size_index = 3; m.optics.intensity = 0.75
m.optics.aperture_mechanisms.get_mechanism('SA').retract()
# eucentric + centre a particle (as before)
sol.eucentric(m)
for mag in (21500, 46000, 94000):
    sol.set_mag(m, mag); m.optics.focusing.tem.defocus = -30e-6 if mag < 40000 else -10e-6
    J, px = sol.calibrate_stage(m, step=300e-9 * 21500 / mag)
    im, px = sol.shot(m, 1024, 0.5); P = sol.find_particles(im, px)
    c = (np.array(im.shape) - 1) / 2
    best = min(P[:10], key=lambda p: (p[0] - c[0]) ** 2 + (p[1] - c[1]) ** 2)
    sol.centre_on(m, J, best[:2], im.shape)
mis, uvw, d = truth_mis(m, cfg, sample); print('truth: centre offset', d, 'mis %.1f mrad to %s' % (mis, uvw))
sa = m.optics.aperture_mechanisms.get_mechanism("SA"); sa.insert(); sa.aperture = next(a for a in sa.apertures if a.name == '10')
m.optics.projector_mode = ProjectorMode.DIFFRACTION
m.detectors.screen.insert()
cls = list(m.optics.camera_length.available_values)
m.optics.camera_length.value = min(cls, key=lambda v: abs(v.nominal - 0.38))
f = m.acquisition.acquire_camera_image(CameraType.FLUCAM, 512, 0.05)
print('CL %.3f m, flucam px %.3g, screen current %.3g A' % (m.optics.camera_length.value.nominal, f.metadata.binary_result.pixel_size.x, m.detectors.screen.measure_current()))
m.optics.beam_stopper.insert()
m.detectors.screen.retract()
cfg.get_value('twin.camlog=reset')
st = CameraAcquisitionSettings(camera_detector=CameraType.BM_CETA, size=1024, exposure_time=0.5, frame_combining=18)
img = m.acquisition.acquire_camera_image_advanced(st)
pat = img.data.astype(float); np.save('/private/tmp/claude-501/s/406865741606/scratchpad/sad.npy', pat)
print('pattern px', img.metadata.binary_result.pixel_size.x, 'max', pat.max(), 'median', np.median(pat))
bt = json.loads(cfg.get_value('twin.mtruth'))['last']; print('truth', {k: bt[k] for k in bt if k not in ('objects',)})
print('camlog', json.loads(cfg.get_value('twin.camlog'))['frames'][-1])
m.optics.beam_stopper.retract(); m.optics.projector_mode = ProjectorMode.IMAGING
