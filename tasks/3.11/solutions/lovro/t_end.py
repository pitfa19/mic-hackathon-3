"""dev: full run() with the true object offset printed after the view registration and the final centring. args: sample seed"""
from common import *
import za_sol as S
sample, seed = sys.argv[1], int(sys.argv[2])
m, cfg = connect(); za.prepare(m, sample, seed=seed); cfg.get_value('twin.lod=meso')
def off(tag):
    S.shot(m, 512, 0.1); mis, z, d = truth_mis(m, cfg, sample); print('   [truth %s] object offset %.3f of the field (%s), mis %s' % (tag, d if d is not None else -1, 'field %.0f nm' % json.loads(cfg.get_value('twin.mtruth'))['last']['field_nm'], mis), flush=True)
rv, ch = S.restore_view, S.centre_high
def rv2(m_, ref): off('before view'); rv(m_, ref); off('after view')
def ch2(m_, **kw): ch(m_, **kw); off('after centre_high')
S.restore_view, S.centre_high = rv2, ch2
orig_cp = S.centre_particle
def cp2(m_):
    r = orig_cp(m_); off('after centre_particle'); return r
S.centre_particle = cp2
res = S.run(m, sample, str(SCRATCH / 'runs' / 'tend'))
print('\n'.join(x for x in S.LOG if 'blob' not in x and 'it ' not in x))
