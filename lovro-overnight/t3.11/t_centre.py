from common import *
import sol
from scipy import ndimage as ndi
m, cfg = connect()
sample = 'MgO_small_cubes'
t0 = za.prepare(m, sample, seed=12); cfg.get_value('twin.lod=meso')
T = time.time()
sol.eucentric(m); print('euc err %.3f um' % json.loads(cfg.get_value('twin.metrics'))['eucentricZ_um'])
sol.set_mag(m, sol.SURVEY_MAG); m.optics.focusing.tem.defocus = sol.SURVEY_DF
J, px = sol.calibrate_stage(m); print('J (px per um)', np.round(J * 1e-6, 1).tolist(), 'px %.2f nm' % (px * 1e9))
im, px = sol.shot(m, 1024, 0.5)
P = sol.find_particles(im, px); print('found', len(P), 'top', P[:5])
c = (np.array(im.shape) - 1) / 2
best = min(P[:15], key=lambda p: (p[0] - c[0]) ** 2 + (p[1] - c[1]) ** 2)
sol.centre_on(m, J, best[:2], im.shape)
for mag in (46000, 94000):
    sol.set_mag(m, mag); m.optics.focusing.tem.defocus = sol.SURVEY_DF * mag / 21500 * 0 - 10e-6
    Jm, pxm = sol.calibrate_stage(m, step=100e-9 * 21500 / mag * 3)
    im, pxm = sol.shot(m, 1024, 0.5); P = sol.find_particles(im, pxm)
    c = (np.array(im.shape) - 1) / 2
    best = min(P[:10], key=lambda p: (p[0] - c[0]) ** 2 + (p[1] - c[1]) ** 2)
    print(mag, 'nearest blob at', best, 'offset nm', np.round((np.array(best[:2]) - c) * pxm * 1e9, 1))
    sol.centre_on(m, Jm, best[:2], im.shape)
mis, uvw, d = truth_mis(m, cfg, sample)
print('truth: object at centre offset fraction', d, 'mis', mis, uvw, ' time %.1f s' % (time.time() - T))
