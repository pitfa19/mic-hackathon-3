from common import *
import sol
m, cfg = connect()
sol.set_z(m, 28.22e-6)
print('truth error %.3f um' % json.loads(cfg.get_value('twin.metrics'))['eucentricZ_um'])
sol.set_mag(m, 46000)
a0 = m.specimen.stage.position.a
im0, px = sol.shot(m, 1024, 0.5); im1, _ = sol.shot(m, 1024, 0.5)
print('same tilt:', sol.xshift(im0, im1))
for rep in range(4):
    w, q = sol.walk(m, 1.0); print('walk', np.round(w, 1), round(q, 4))
sol.tilt_to(m, a=a0 + math.radians(1)); im2, _ = sol.shot(m, 1024, 0.5); sol.tilt_to(m, a=a0)
im3, _ = sol.shot(m, 1024, 0.5)
print('a0 -> a0+1:', sol.xshift(im0, im2), ' back at a0:', sol.xshift(im0, im3))
print('stage pos', m.specimen.stage.position)
