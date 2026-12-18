from common import *
import za_sol as S
sample = sys.argv[1]; seed = int(sys.argv[2])
m, cfg = connect()
za.prepare(m, sample, seed=seed); cfg.get_value('twin.lod=meso')
T = time.time()
m.specimen.stage.absolute_move(StagePosition(z=0.0, a=0.0, b=0.0))
r = S.eucentric(m); print('euc err %.3f um  (%.0f s)' % (json.loads(cfg.get_value('twin.metrics'))['eucentricZ_um'], time.time() - T))
ok = S.centre_particle(m); mis, uvw, d = truth_mis(m, cfg, sample)
print('centred', ok, 'truth offset frac %s mis %s %s  (%.0f s)' % (d, mis, uvw, time.time() - T))
tr = json.loads(cfg.get_value('twin.mtruth'))['last']; pc = np.array(tr['centre_nm'])
m.optics.spot_size_index = 9
I0, b = S.acquire_beam(m, 94000); print('crossover I %.3f, beam r %.3f c %s  (%.0f s)' % (I0, b['r'], np.round(b['c'], 3), time.time() - T))
m.detectors.screen.retract()
m.optics.projector_mode = ProjectorMode.DIFFRACTION
cl = list(m.optics.camera_length.available_values); m.optics.camera_length.value = min(cl, key=lambda v: abs(v.nominal - 0.59))
img = m.acquisition.acquire_camera_image_advanced(CameraAcquisitionSettings(camera_detector=CameraType.BM_CETA, size=1024, exposure_time=0.4, frame_combining=18))
t = json.loads(cfg.get_value('twin.mtruth'))['last']
print('beam truth r %.1f nm, centre offset from image centre %s nm, spots %s' % (t['radius_nm'], np.round(np.array(t['centre_nm']) - pc, 1), t['spots']))
np.save(SCRATCH / 'pipe_pat.npy', img.data.astype(float))
print('camlog', [(f.get('overexposed'), f.get('damage_risk')) for f in json.loads(cfg.get_value('twin.camlog'))['frames']][-1:])
m.optics.projector_mode = ProjectorMode.IMAGING
