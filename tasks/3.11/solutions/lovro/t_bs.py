from common import *
import za_sol as S
m, cfg = connect()
nb = S.NBD(m); defl = m.optics.deflectors; b0 = defl.beam_shift
def bc():
    nb.acquire(256) if False else nb.acquire(); t = json.loads(cfg.get_value('twin.mtruth'))['last']; return np.array(t['centre_nm']), t['radius_nm']
c0, r0 = bc(); print('r', r0)
for d in ((1e-7, 0), (0, 1e-7)):
    defl.beam_shift = Point(b0.x + d[0], b0.y + d[1]); c1, _ = bc(); print('beam shift', d, '-> beam moves', np.round(c1 - c0, 1), 'nm')
defl.beam_shift = b0
nb.restore()
