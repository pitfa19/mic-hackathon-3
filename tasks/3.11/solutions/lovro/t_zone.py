"""dev: which zone does the pipeline align for the particle under the beam (truth, index <= 3 and <= 7). args: sample seed"""
from common import *
import za_sol as S, itertools
sys.path.insert(0, str(HERE)); import ana_grid as G
from mlm3 import zone_axis as Z
sample, seed = sys.argv[1], int(sys.argv[2])
m, cfg = connect(); za.prepare(m, sample, seed=seed); cfg.get_value('twin.lod=meso')
m.optics.deflectors.image_shift = Point(0.0, 0.0)
m.specimen.stage.absolute_move(StagePosition(z=0.0, a=0.0, b=0.0)); S.eucentric(m); S.centre_particle(m)
I0, b, Jnm = S.acquire_beam(m, 94000); ok = S.beam_to_image_centre(m, I0); nb = S.NBD(m)
S.beam_search(m, nb, rmax_nm=40.0 if ok else 75.0, wide=not ok)
nb.acquire(); t = json.loads(cfg.get_value('twin.mtruth'))['last']; cx, cy = t['centre_nm']
sp = Z.ms.build(sample); T = sp.truth(cx - 40, cy - 40, cx + 40, cy + 40)
p = min(T['particles'], key=lambda p: math.hypot(p['x_nm'] - cx, p['y_nm'] - cy)); print('beam particle', p['material'], round(p['x_nm'] - cx, 1), round(p['y_nm'] - cy, 1), 'spots', t['spots'])
R = np.array(p['orientation_matrix'], float); A = np.array(Z.ms.material(p['material']).structure.A, float)
Z7 = [z for z in itertools.product(range(-7, 8), repeat=3) if any(z) and math.gcd(*[abs(v) for v in z]) == 1]
def report(tag):
    a, b = np.degrees(S.tilts(m)); m3, z3 = G.mis(R, A, a, b); m7, z7 = G.mis(R, A, a, b, Z7)
    print('%s tilt (%.2f, %.2f): index<=3 %s %.1f mrad | index<=7 %s %.1f mrad' % (tag, a, b, z3, m3, z7, m7), flush=True)
report('start')
tr = S.BeamTracker(m, nb); c = S.coarse_search(m, nb, span_deg=9.0, step_deg=1.5, tracker=tr); report('coarse')
c = S.coarse_search(m, nb, span_deg=1.0, step_deg=0.5, centre=c, smooth=0.5, tracker=tr); report('local')
S.fine_align(m, nb); report('fine')
print('\n'.join(x for x in S.LOG if 'coarse' in x or 'fine' in x or 'far' in x)); nb.restore()
