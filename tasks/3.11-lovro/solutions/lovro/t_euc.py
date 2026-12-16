from common import *
import sol
m, cfg = connect()
t = time.time()
ze = sol.eucentric(m)
print('time %.1f s; truth eucentric error now %.3f um' % (time.time() - t, json.loads(cfg.get_value('twin.metrics'))['eucentricZ_um']))
