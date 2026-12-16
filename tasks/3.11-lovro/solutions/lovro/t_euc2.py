from common import *
import sol
m, cfg = connect()
t0 = za.prepare(m, 'MgO_small_cubes', seed=11); cfg.get_value('twin.lod=meso')
print('start error %.2f um' % t0['eucentricZ_um'])
t = time.time(); sol.eucentric(m)
print('time %.1f s; truth error now %.3f um' % (time.time() - t, json.loads(cfg.get_value('twin.metrics'))['eucentricZ_um']))
