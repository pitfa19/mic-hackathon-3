"""dev: is the beam centroid at 21.5 kx linear in the beam shift? weighted vs filled-mask centroid"""
from common import *
from scipy import ndimage as ndi
import za_sol as S
sample, seed = sys.argv[1], int(sys.argv[2])
m, cfg = connect(); za.prepare(m, sample, seed=seed)
m.optics.projector_mode = ProjectorMode.IMAGING; m.specimen.stage.absolute_move(StagePosition(z=0.0, a=0.0, b=0.0))
S.eucentric(m); S.centre_particle(m)
I0, b, J = S.acquire_beam(m, 94000)
S.set_mag(m, S.BEAM_MAG); m.optics.intensity = I0
rate = S.imaging_rate(m); t = float(np.clip(0.3 * S.FULL_WELL / max(rate, 1.0), 0.005, 1.0))
def cents():
    im, px = S.shot(m, 512, t); a = ndi.gaussian_filter(im, 2); bb = a - np.median(a)
    ys, xs = np.indices(a.shape); c0 = (np.array(a.shape)[::-1] - 1) / 2
    w = np.clip(bb - 0.5 * bb.max(), 0, None); cw = (np.array([(w * xs).sum(), (w * ys).sum()]) / w.sum() - c0) * px * 1e9
    out = {'w': cw}
    for th in (0.15, 0.3):
        mk = ndi.binary_fill_holes(bb > th * np.percentile(bb, 99.5)); lab, n = ndi.label(mk)
        if n: mk = lab == (np.argmax(ndi.sum(mk, lab, range(1, n + 1))) + 1)
        out['m%.2f' % th] = (np.array([xs[mk].mean(), ys[mk].mean()]) - c0) * px * 1e9
    return out
d = m.optics.deflectors; b0 = d.beam_shift
for dx, dy in ((0, 0), (60, 0), (-60, 0), (0, 60), (0, -60), (0, 0)):
    d.beam_shift = Point(b0.x + dx * 1e-9, b0.y + dy * 1e-9); c = cents()
    print('shift (%+3d,%+3d) nm: ' % (dx, dy) + '  '.join('%s %s' % (k, np.round(v, 1)) for k, v in c.items()), flush=True)
d.beam_shift = b0

# truth: probe centre (diffraction frame) minus image centre (imaging frame), against each centroid
def truth_pair():
    m.optics.projector_mode = ProjectorMode.IMAGING; S.set_mag(m, S.BEAM_MAG); m.optics.intensity = I0
    c = cents()
    img = json.loads(cfg.get_value('twin.mtruth'))['last']['centre_nm']
    m.optics.projector_mode = ProjectorMode.DIFFRACTION
    m.acquisition.acquire_camera_image(CameraType.BM_CETA, 256, 0.005)
    pr = json.loads(cfg.get_value('twin.mtruth'))['last']
    m.optics.projector_mode = ProjectorMode.IMAGING
    return c, np.array(pr['centre_nm']) - np.array(img), pr.get('kind')
rows = []
for dx, dy in ((0, 0), (60, 0), (0, 60), (-60, -60), (40, -40), (-50, 30)):
    d.beam_shift = Point(b0.x + dx * 1e-9, b0.y + dy * 1e-9); c, tv, kind = truth_pair(); rows.append((c, tv))
    print('TRUTH shift (%+3d,%+3d): probe - image centre %s (%s); ' % (dx, dy, np.round(tv, 1), kind) + '  '.join('%s %s' % (k, np.round(v, 1)) for k, v in c.items()), flush=True)
d.beam_shift = b0
T = np.array([r[1] for r in rows])
for k in rows[0][0]:
    C = np.array([r[0][k] for r in rows])
    A = np.c_[T, np.ones(len(T))]; coef, *_ = np.linalg.lstsq(A, C, rcond=None)
    res = C - A @ coef
    print('FIT %-6s camera = M truth + offset: M %s offset %s nm, rms residual %.1f nm' % (k, np.round(coef[:2].T, 2).tolist(), np.round(coef[2], 1), np.sqrt((res ** 2).sum(1).mean())))
