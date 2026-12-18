"""dev: prepare, eucentric, centre a particle, NBD; save pattern + truth"""
from common import *
import sol
sample = sys.argv[1] if len(sys.argv) > 1 else 'MgO_small_cubes'; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 21
m, cfg = connect()
za.prepare(m, sample, seed=seed); cfg.get_value('twin.lod=meso')
T = time.time()
m.specimen.stage.absolute_move(StagePosition(z=0.0, a=0.0, b=0.0))
import importlib.util as _u; _sp=_u.spec_from_file_location('euc', HERE.parent/'t3.13'/'skills'/'eucentric_height.py'); euc=_u.module_from_spec(_sp); _sp.loader.exec_module(euc)
print('euc skill', {k: v for k, v in euc.run(m).items() if k != 'history'}); print('euc err %.3f um' % json.loads(cfg.get_value('twin.metrics'))['eucentricZ_um'])
sol.set_mag(m, sol.SURVEY_MAG); m.optics.focusing.tem.defocus = sol.SURVEY_DF
J, px = sol.calibrate_stage(m)
im, px = sol.shot(m, 1024, 0.5); P = sol.find_particles(im, px)
c = (np.array(im.shape) - 1) / 2
best = min(P[:15], key=lambda p: (p[0] - c[0]) ** 2 + (p[1] - c[1]) ** 2); sol.centre_on(m, J, best[:2], im.shape)
for mag in (46000, 94000):
    sol.set_mag(m, mag); m.optics.focusing.tem.defocus = -10e-6
    Jm, pxm = sol.calibrate_stage(m, step=100e-9 * 21500 / mag * 3)
    im, pxm = sol.shot(m, 1024, 0.5); P = sol.find_particles(im, pxm)
    c = (np.array(im.shape) - 1) / 2
    best = min(P[:10], key=lambda p: (p[0] - c[0]) ** 2 + (p[1] - c[1]) ** 2); sol.centre_on(m, Jm, best[:2], im.shape)
mis, uvw, d = truth_mis(m, cfg, sample)
if len(sys.argv) > 3: sol.tilt_to(m, a=0.0, b=0.0); print('-> tilt 0,0: truth mis %.1f mrad' % truth_mis(m, cfg, sample)[0])
p = m.specimen.stage.position
print('truth: offset frac', d, 'mis %.1f mrad' % mis, uvw, 'tilt a %.3f b %.3f deg' % (math.degrees(p.a), math.degrees(p.b)), 'time %.0f s' % (time.time() - T))
nb = sol.NBD(m); nb.setup()
pat, kpx = nb.acquire(); np.save(SCRATCH / 'ori_pat0.npy', pat)
k, I, cc, rd = sol.spots(pat, kpx)
print('kpx %.4f, %d spots, disc r %d' % (kpx, len(k), rd))
for kk, ii in sorted(zip(k.tolist(), I.tolist()), key=lambda t: -t[1])[:25]: print('  k (%.2f, %.2f) |k| %.2f I %.0f' % (kk[0], kk[1], math.hypot(*kk), ii))
json.dump(dict(v0=nb.v0, exposure=nb.exposure, frames=nb.frames, cl=m.optics.camera_length.value.nominal, kpx=kpx), open(SCRATCH / 'nbd_state.json', 'w'))
print('camlog', [(f.get('overexposed'), f.get('damage_risk')) for f in json.loads(cfg.get_value('twin.camlog'))['frames']][-3:])
