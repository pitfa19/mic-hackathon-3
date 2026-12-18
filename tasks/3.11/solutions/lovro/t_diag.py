"""dev (truth): run za_sol on one specimen; after the fine alignment report the particle under the beam (twin.mtruth of
the NBD frame) and its true misorientation, and at the end the particle the scorer sees. Usage: t_diag.py SAMPLE SEED [lod]"""
from common import *
import za_sol as S
sample, seed = sys.argv[1], int(sys.argv[2]); lod = sys.argv[3] if len(sys.argv) > 3 else None
m, cfg = connect()
za.prepare(m, sample, seed=seed)
if lod: cfg.get_value('twin.lod=' + lod)
sp = za.ms.build(sample)

def under_beam(tag):
    last = json.loads(cfg.get_value('twin.mtruth')).get('last') or {}
    if last.get('kind') != 'diffraction':
        print('DIAG', tag, 'last frame is', last.get('kind')); return
    cx, cy = last['centre_nm']; r = last['radius_nm']
    a, b = np.degrees(tilts(m))
    t = sp.truth(cx - 60, cy - 60, cx + 60, cy + 60)
    rows = []
    for p in t.get('particles') or []:
        mat = za.ms.material(p['material'])
        if mat.kind != 'crystal': continue
        d = math.hypot(p['x_nm'] - cx, p['y_nm'] - cy)
        mis, uvw = za.zone_misorientation(p['orientation_matrix'], mat.structure, a, b)
        rows.append((d, p['equivalent_diameter_nm'], p['material'], mis, uvw))
    rows.sort(key=lambda q: q[0])
    print('DIAG %s: beam at (%.1f, %.1f) nm r %.1f, tilt (%.2f, %.2f)' % (tag, cx, cy, r, a, b))
    for q in rows[:4]:
        print('DIAG    particle %.1f nm away, d %.1f nm, %s, mis %.1f mrad %s' % q)

def tilts(m):
    p = m.specimen.stage.position; return np.array([p.a, p.b])

orig_fine, orig_coarse, orig_search = S.fine_align, S.coarse_search, S.beam_search
def fine(m, nb, **k):
    r = orig_fine(m, nb, **k); nb.acquire(256); under_beam('after fine_align (%s)' % r); return r
def coarse(m, nb, **k):
    r = orig_coarse(m, nb, **k); nb.acquire(256); under_beam('after coarse_search'); return r
def search(m, nb, **k):
    r = orig_search(m, nb, **k); nb.acquire(256); under_beam('after beam_search'); return r
S.fine_align, S.coarse_search, S.beam_search = fine, coarse, search
T = time.time(); res = S.run(m, sample, str(SCRATCH / 'runs' / ('%s_%d' % (sample, seed)))); sec = time.time() - T
sc = za.score_sample(m, sample, res, sec)
print('DIAG scored:', json.dumps({k: sc[k] for k in ('found', 'centre_offset_fraction', 'misorientation_mrad', 'zone_axis', 'focus', 'score')}, default=str))
last = json.loads(cfg.get_value('twin.mtruth')).get('last') or {}
print('DIAG final image centre', last.get('centre_nm'), 'field', last.get('field_nm'))
