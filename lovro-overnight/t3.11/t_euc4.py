from common import *
import sol, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
m, cfg = connect()
t0 = za.prepare(m, 'MgO_small_cubes', seed=12); cfg.get_value('twin.lod=meso')
print('start error %.2f um' % t0['eucentricZ_um'])
for mag in (46000, 21500):
    sol.set_mag(m, mag); m.optics.focusing.tem.defocus = -8e-6
    im, px = sol.shot(m, 1024, 0.5); plt.imsave('/private/tmp/claude-501/s/406865741606/scratchpad/s12_%d.png' % mag, im, cmap='gray')
    for r in range(3):
        w, q = sol.walk(m, 1.0); print(mag, np.round(w, 1), q)
