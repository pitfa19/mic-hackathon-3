from common import *
import sol
m, cfg = connect()
m.optics.spot_size_index = 3; m.optics.intensity = 0.75
sol.set_mag(m, 94000)
sa = m.optics.aperture_mechanisms.get_mechanism("SA")
print('SA apertures', [a.name for a in sa.apertures], [x for x in dir(sa) if not x.startswith('_')])
sa.insert()
sa.aperture = next(a for a in sa.apertures if a.name == '10')
print('SA now', sa.aperture.name)
m.detectors.screen.insert()
m.optics.projector_mode = ProjectorMode.DIFFRACTION
print('CL', m.optics.camera_length.value.nominal)
print('screen current %.3g A' % m.detectors.screen.measure_current())
f = m.acquisition.acquire_camera_image(CameraType.FLUCAM, 512, 0.05); d = f.data.astype(float)
print('flucam max %.0f, px %.3g rad?' % (d.max(), f.metadata.binary_result.pixel_size.x))
bt = json.loads(cfg.get_value('twin.mtruth'))['last']; print('truth last', {k: bt[k] for k in bt if k not in ('objects',)})
print('beam stopper', [x for x in dir(m.optics.beam_stopper) if not x.startswith('_')])
m.optics.projector_mode = ProjectorMode.IMAGING; m.detectors.screen.retract()
