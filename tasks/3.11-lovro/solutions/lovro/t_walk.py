from common import *
import sol
m, cfg = connect()
print('truth eucentric now %.3f um' % json.loads(cfg.get_value('twin.metrics'))['eucentricZ_um'])
for mag in (21500, 46000):
    sol.set_mag(m, mag)
    for n, t, da in ((512, 0.2, 0.5), (1024, 0.5, 1.0), (1024, 0.5, 2.0)):
        a0 = m.specimen.stage.position.a
        res = []
        for rep in range(2):
            sol.tilt_to(m, a=a0 - math.radians(da / 2)); im0, px = sol.shot(m, n, t)
            sol.tilt_to(m, a=a0 + math.radians(da / 2)); im1, _ = sol.shot(m, n, t)
            sol.tilt_to(m, a=a0)
            s, q = sol.xshift(im0, im1)
            res.append((np.round(s * px * 1e9, 1).tolist(), round(q, 3)))
        print(mag, n, t, da, res)
