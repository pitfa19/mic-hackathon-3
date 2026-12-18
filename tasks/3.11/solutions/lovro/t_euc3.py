from common import *
import sol
m, cfg = connect()
for seed in (11, 12, 13):
    t0 = za.prepare(m, 'MgO_small_cubes', seed=seed); cfg.get_value('twin.lod=meso')
    print('seed', seed, 'start error %.2f um' % t0['eucentricZ_um'])
    t = time.time(); sol.eucentric(m)
    print('  time %.1f s; truth error now %.3f um' % (time.time() - t, json.loads(cfg.get_value('twin.metrics'))['eucentricZ_um']))
