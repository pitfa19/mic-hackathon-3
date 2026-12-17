"""Challenge 3.11 solution: particle search, eucentric height, zone-axis alignment from nano-beam diffraction,
HRTEM at Scherzer. Vendor AutoScript calls only."""
import math, time, json, importlib.util
from pathlib import Path
import numpy as np
from scipy import ndimage as ndi
from autoscript_tem_microscope_client.structures import StagePosition, Point, CameraAcquisitionSettings
from autoscript_tem_microscope_client.enumerations import CameraType, ProjectorMode

HERE = Path(__file__).resolve().parent
LOG = []
def log(*a):
    s = ' '.join(str(x) for x in a); LOG.append(s); print(s, flush=True)

def set_mag(m, nominal):
    mags = list(m.optics.magnification.available_values)
    m.optics.magnification.value = min(mags, key=lambda v: abs(math.log(v.nominal / nominal)))

def shot(m, n=1024, t=0.5):
    img = m.acquisition.acquire_camera_image(CameraType.BM_CETA, n, t)
    return img.data.astype(float), img.metadata.binary_result.pixel_size.x

def stage_xy(m):
    p = m.specimen.stage.position; return np.array([p.x, p.y])

def move_xy(m, xy):
    m.specimen.stage.absolute_move(StagePosition(x=float(xy[0]), y=float(xy[1])))

def tilt_to(m, a=None, b=None):
    kw = {}
    if a is not None: kw['a'] = float(a)
    if b is not None: kw['b'] = float(b)
    m.specimen.stage.absolute_move(StagePosition(**kw))

def tilts(m):
    p = m.specimen.stage.position; return np.array([p.a, p.b])

def xshift(a, b, hp=2.0):
    """shift of b relative to a in pixels (row, col), sub-pixel, and the correlation peak"""
    def prep(x):
        x = x - ndi.gaussian_filter(x, 20); x = ndi.gaussian_filter(x, hp * 0.5)
        w = np.outer(np.hanning(x.shape[0]), np.hanning(x.shape[1])); return (x - x.mean()) * w
    A = np.fft.fft2(prep(a)); B = np.fft.fft2(prep(b))
    c = np.fft.fftshift(np.fft.ifft2(A * np.conj(B) / (np.abs(A * np.conj(B)) + 1e-9)).real)
    c = ndi.gaussian_filter(c, 1.0)
    i, j = np.unravel_index(c.argmax(), c.shape)
    def par(v): d = v[0] - 2 * v[1] + v[2]; return 0 if d == 0 else 0.5 * (v[0] - v[2]) / d
    di = par(c[i - 1:i + 2, j]) if 0 < i < c.shape[0] - 1 else 0; dj = par(c[i, j - 1:j + 2]) if 0 < j < c.shape[1] - 1 else 0
    return -np.array([i + di - c.shape[0] // 2, j + dj - c.shape[1] // 2]), float(c.max())

# ------------------------------------------------------------------ eucentric height (the 3.13 skill)
def eucentric(m):
    sp = importlib.util.spec_from_file_location('euc', HERE / 'eucentric_height.py')
    euc = importlib.util.module_from_spec(sp); sp.loader.exec_module(euc)
    r = euc.run(m, tol_um=0.02, max_iter=10)
    return r

# ------------------------------------------------------------------ survey and centring
def find_particles(im, px, size_nm=(4, 60)):
    """dark compact blobs: multi-scale LoG; [(row, col, strength, sigma_px)] strongest first"""
    f = max(1, int(round(1.0e-9 / px))) if px < 0.5e-9 else 1     # bin high-magnification frames to ~1 nm per pixel
    if f > 1:
        n0 = (im.shape[0] // f) * f
        imb = im[:n0, :n0].reshape(n0 // f, f, n0 // f, f).mean((1, 3))
        return [(int(r * f + f // 2), int(c * f + f // 2), v, s * f) for r, c, v, s in find_particles(imb, px * f, size_nm)]
    out = []
    z = (im - ndi.median_filter(im, 25)) / (np.std(im) + 1e-9)
    for s_nm in (3, 5, 8, 12, 18):
        s = s_nm / (px * 1e9)
        if s < 1.0: continue
        L = ndi.gaussian_laplace(z, s) * s * s
        mx = (L == ndi.maximum_filter(L, int(3 * s) | 1)) & (L > 1.2)
        for r, c in zip(*np.nonzero(mx)):
            out.append((int(r), int(c), float(L[r, c]), s))
    out.sort(key=lambda t: -t[2]); keep = []
    for o in out:
        if all((o[0] - k[0]) ** 2 + (o[1] - k[1]) ** 2 > (2.5 * max(o[3], k[3])) ** 2 for k in keep):
            keep.append(o)
    return keep

def calibrate_stage(m, step, n=1024, t=0.5):
    """image shift (pixels, (row, col)) per stage metre in x and y: 2x2 J"""
    xy0 = stage_xy(m); im0, px = shot(m, n, t)
    cols = []
    for k in range(2):
        d = np.zeros(2); d[k] = step
        move_xy(m, xy0 + d); im1, _ = shot(m, n, t)
        s, _ = xshift(im0, im1); cols.append(s / step)
    move_xy(m, xy0)
    return np.column_stack(cols), px

def calibrate_image_shift(m, step=60e-9, n=1024, t=0.5):
    """image displacement (pixels, (row, col)) per unit of image shift in x and y: 2x2 J"""
    d = m.optics.deflectors; is0 = d.image_shift; im0, px = shot(m, n, t); cols = []
    for k in range(2):
        v = np.zeros(2); v[k] = step
        d.image_shift = Point(is0.x + v[0], is0.y + v[1]); im1, _ = shot(m, n, t)
        s, _ = xshift(im0, im1); cols.append(s / step)
    d.image_shift = is0
    return np.column_stack(cols), px

def centre_on(m, J, target_px, shape):
    d = np.array(target_px, float) - (np.array(shape) - 1) / 2.0
    move_xy(m, stage_xy(m) + np.linalg.solve(J, -d))

def centre_particle(m, mags=((21500, -30e-6, 0.5), (46000, -10e-6, 1.0), (94000, -3e-6, 4.0))):
    """survey at the first magnification, then re-centre the nearest blob at each higher one"""
    for i, (mag, df, t) in enumerate(mags):
        set_mag(m, mag); m.optics.focusing.tem.defocus = df
        J, px = calibrate_stage(m, step=300e-9 * 21500 / mag, t=t)
        for rep in range(2):
            im, px = shot(m, 1024, t); P = find_particles(im, px)
            c = (np.array(im.shape) - 1) / 2
            P = [p for p in P[:15] if i == 0 or math.hypot(p[0] - c[0], p[1] - c[1]) < 0.3 * im.shape[0]] or P[:15]
            if not P:
                return False
            best = min(P, key=lambda p: (p[0] - c[0]) ** 2 + (p[1] - c[1]) ** 2)
            off = math.hypot(best[0] - c[0], best[1] - c[1]) * px * 1e9
            log('  %d x: blob %.0f nm from centre (%d blobs)' % (mag, off, len(P)))
            if off < 3 * px * 1e9: break
            centre_on(m, J, best[:2], im.shape)
    return True

# ------------------------------------------------------------------ the condensed beam on the FluCam
def flu(m, t=0.1, n=512):
    scr = m.detectors.screen
    if str(scr.position) != 'Inserted': scr.insert()
    return m.acquisition.acquire_camera_image(CameraType.FLUCAM, n, t).data.astype(float)

def beam(m, t=0.1):
    """centroid (field half-widths, x right, y up), radius, peak of the lit disc on the FluCam; None if not seen"""
    for g in (1, 4, 16):
        a = flu(m, t * g)
        peak = np.percentile(a, 99.9)
        if peak > max(5 * np.median(a), 20): break
    else:
        return None
    n = a.shape[0]; w = np.clip(a - 0.5 * peak, 0, None); s = w.sum()
    ys, xs = np.mgrid[0:n, 0:n]; u = (xs + 0.5) / (n / 2) - 1; v = 1 - (ys + 0.5) / (n / 2)
    lit = a > 0.5 * peak
    return dict(c=np.array([(w * u).sum() / s, (w * v).sum() / s]), r=math.sqrt(lit.sum() / math.pi) / (n / 2),
                peak=float(a.max()) / (t * g))

def centre_beam(m, probe=0.1e-6, tries=4, tol=0.02):
    defl = m.optics.deflectors
    b0 = beam(m)
    if b0 is None: return False
    bs, cols = defl.beam_shift, []
    for d in ((probe, 0), (0, probe)):
        defl.beam_shift = Point(bs.x + d[0], bs.y + d[1]); b = beam(m)
        if b is None: defl.beam_shift = bs; return False
        cols.append((b['c'] - b0['c']) / probe)
    defl.beam_shift = bs; J = np.column_stack(cols)
    for _ in range(tries):
        b = beam(m)
        if b is None or np.hypot(*b['c']) < tol: break
        d = np.linalg.solve(J, b['c']); bs = defl.beam_shift
        defl.beam_shift = Point(bs.x - d[0], bs.y - d[1])
    half_nm = m.acquisition.acquire_camera_image(CameraType.FLUCAM, 512, 0.01).metadata.binary_result.pixel_size.x * 256 * 1e9
    return J * half_nm                                   # nm on the specimen per metre of beam shift

def crossover(m, lo=0.40, hi=0.60):
    """intensity of the smallest (brightest) spot at the current magnification"""
    def key(v):
        m.optics.intensity = float(v); b = beam(m); return -(b['peak'] if b else 0)
    v = min(np.arange(lo, hi + 1e-9, 0.02), key=key)
    v = min(np.arange(v - 0.02, v + 0.0201, 0.004), key=key)
    v = min(np.arange(v - 0.004, v + 0.00401, 0.001), key=key)
    m.optics.intensity = float(v); return float(v)

def acquire_beam(m, mag, spot=9):
    """condensed beam (crossover) centred on the screen at mag: coarse crossover and centring at the lowest
    magnification, centring at 21.5 kx, fine crossover and centring at mag (the crossover is a condenser setting)"""
    m.optics.spot_size_index = spot
    vals = sorted(v.nominal for v in m.optics.magnification.available_values)
    set_mag(m, vals[0])
    def key(v):
        m.optics.intensity = float(v); b = beam(m); return -(b['peak'] if b else 0)
    I0 = min(np.arange(0.40, 0.601, 0.02), key=key); m.optics.intensity = float(I0)
    Jb = None
    for mg in (vals[0], 21500, mag):
        set_mag(m, mg)
        if mg == mag:
            I0 = min(np.arange(I0 - 0.02, I0 + 0.0201, 0.004), key=key)
            I0 = min(np.arange(I0 - 0.004, I0 + 0.00401, 0.001), key=key); m.optics.intensity = float(I0)
        Jb = centre_beam(m, probe=0.1e-6 * 94000 / mg)
        if Jb is False:
            log('  beam lost at %d x' % mg)
    return float(I0), beam(m), (Jb if Jb is not False else None)

# ------------------------------------------------------------------ nano-beam diffraction, kept safe for the BM-Ceta
FULL_WELL, DAMAGE = 2500.0, 1e5

class NBD:
    """condensed-beam diffraction on the particle at the optical axis (beam already a centred crossover)"""
    def __init__(self, m, k_field=17.0, frames=18, fill=0.35, rate_frac=0.5):
        self.m = m; self.frames = frames
        m.optics.projector_mode = ProjectorMode.DIFFRACTION
        cl_vals = sorted(m.optics.camera_length.available_values, key=lambda v: v.nominal)
        m.optics.camera_length.value = min(cl_vals, key=lambda v: abs(v.nominal - 0.38))
        cl0 = m.optics.camera_length.value.nominal
        scr = m.detectors.screen
        if str(scr.position) != 'Inserted': scr.insert()
        f = m.acquisition.acquire_camera_image(CameraType.FLUCAM, 512, 0.05)
        d = f.data.astype(float); a = ndi.gaussian_filter(d, 1); b = a - np.median(a)
        r_flu = math.sqrt(max((b > 0.5 * b.max()).sum(), 1) / math.pi)
        k0 = f.metadata.binary_result.pixel_size.x * d.shape[0] * 1e-9          # nm^-1 across the screen
        current = scr.measure_current()
        rate0 = current / 1.602e-19 / (math.pi * (r_flu * 4096 / d.shape[0]) ** 2)
        ok = [v for v in cl_vals if rate0 * (cl0 / v.nominal) ** 2 < rate_frac * DAMAGE and k0 * cl0 / v.nominal >= k_field]
        v = ok[0] if ok else cl_vals[0]
        m.optics.camera_length.value = v
        self.rate = rate0 * (cl0 / v.nominal) ** 2
        self.exposure = float(np.clip(fill * FULL_WELL * frames / self.rate, 0.01, 2.0))
        self.kpx = k0 * cl0 / v.nominal / 1024 * 1.0     # nm^-1 per pixel of a 1024 frame (nominal)
        scr.retract()
        log('NBD: current %.3g A, CL %.2f m (%.1f nm^-1 across), disc rate %.3g e/px/s, exposure %.2f s x %d'
            % (current, v.nominal, k0 * cl0 / v.nominal, self.rate, self.exposure, frames))

    def centre_pattern(self, tries=3):
        """bring the central beam to the detector centre with the (diffraction-mode) image shift; restored later"""
        import nbdlib as N
        d = self.m.optics.deflectors
        self.is0 = d.image_shift
        def cen():
            p, c, rd = N.central(self.acquire(512)); return np.array([c[1] - 255.5, 255.5 - c[0]])
        c0 = cen(); cols = []
        for k in range(2):
            v = d.image_shift; dv = (2e-7, 0) if k == 0 else (0, 2e-7)
            d.image_shift = Point(v.x + dv[0], v.y + dv[1]); cols.append((cen() - c0) / 2e-7); d.image_shift = v
        J = np.column_stack(cols); c = c0
        for _ in range(tries):
            if np.hypot(*c) < 3: break
            v = d.image_shift; step = np.linalg.solve(J, c)
            d.image_shift = Point(v.x - step[0], v.y - step[1]); c = cen()
        log('NBD: pattern centred to %s px (of 512)' % np.round(c, 1))

    def restore(self):
        m = self.m
        if hasattr(self, 'is0'): m.optics.deflectors.image_shift = self.is0
        m.optics.projector_mode = ProjectorMode.IMAGING

    def acquire(self, n=1024):
        m = self.m
        if m.optics.projector_mode != ProjectorMode.DIFFRACTION:
            m.optics.projector_mode = ProjectorMode.DIFFRACTION
        st = CameraAcquisitionSettings(camera_detector=CameraType.BM_CETA, size=n, exposure_time=self.exposure,
                                       frame_combining=self.frames)
        return m.acquisition.acquire_camera_image_advanced(st).data.astype(float)

def discs(pat, min_snr=6.0):
    """Bragg discs: positions (x right, y up; pixels from the central beam), integrated intensities, disc radius"""
    p = pat - np.median(pat)
    sm = ndi.gaussian_filter(p, 3)
    c = np.array(np.unravel_index(sm.argmax(), sm.shape), float)
    peak = sm.max()
    lit = sm > 0.5 * peak
    lab, _ = ndi.label(lit); lit = lab == lab[int(c[0]), int(c[1])]
    c = np.array(ndi.center_of_mass(np.where(lit, p, 0)))
    rd = math.sqrt(lit.sum() / math.pi)
    sg = ndi.gaussian_filter(p, max(rd / 2, 1.5))
    bg = ndi.median_filter(sg, size=int(6 * rd) | 1)
    r = sg - bg
    yy, xx = np.indices(p.shape); rr = np.hypot(yy - c[0], xx - c[1])
    noise = 1.4826 * np.median(np.abs(r[rr > 3 * rd] - np.median(r[rr > 3 * rd])))
    pk = (r == ndi.maximum_filter(r, int(2 * rd) | 1)) & (r > min_snr * noise) & (rr > 2.5 * rd)
    pk &= (yy > rd) & (yy < p.shape[0] - rd) & (xx > rd) & (xx < p.shape[1] - rd)
    pts = np.argwhere(pk).astype(float)
    g, I = [], []
    for (y, x) in pts:
        y0, y1, x0, x1 = int(y - 2 * rd), int(y + 2 * rd) + 1, int(x - 2 * rd), int(x + 2 * rd) + 1
        sub = p[max(y0, 0):y1, max(x0, 0):x1]; sy, sx = np.indices(sub.shape)
        d = np.hypot(sy + max(y0, 0) - y, sx + max(x0, 0) - x)
        inner, ring = d <= 1.2 * rd, (d > 1.5 * rd) & (d <= 2 * rd)
        val = float((sub[inner] - np.median(sub[ring])).sum())
        if val <= 0: continue
        w = np.clip(sub - np.median(sub[ring]), 0, None) * inner
        cy = (w * (sy + max(y0, 0))).sum() / w.sum(); cx = (w * (sx + max(x0, 0))).sum() / w.sum()
        g.append((cx - c[1], c[0] - cy)); I.append(val)
    return np.array(g).reshape(-1, 2), np.array(I), c, rd

def laue_u(g, I):
    """intensity-weighted Laue-circle fit through the central beam: excited discs satisfy |g|^2 + g.u = 0,
    u = -2 x (circle centre); u = 0 at a zone axis (Friedel-symmetric pattern). Units: pixels."""
    if len(g) < 3: return None
    w = I / I.sum()
    G = (w[:, None, None] * g[:, :, None] * g[:, None, :]).sum(0)
    rhs = (w * (g ** 2).sum(1))[:, None] * g
    return -np.linalg.solve(G, rhs.sum(0))

# ------------------------------------------------------------------ zone-axis alignment
LAMBDA_NM = 1.9687e-3          # 300 kV

def measure(nb):
    """one pattern: Laue-circle centre C (px, detector frame), discs, diffracted/transmitted, lattice"""
    import nbdlib as N
    pat = nb.acquire()
    g, I, c, rd, p = N.discs(pat)
    yy, xx = np.indices(pat.shape); inner = np.hypot(yy - c[0], xx - c[1]) <= 1.5 * rd
    frac = float(I.sum() / max(p[inner].sum(), 1.0))
    out = dict(ndisc=len(g), frac=frac, C=None)
    L = N.lattice(g, I, rd) if len(g) >= 3 else None
    if L is None: return out
    B, o, nok = L
    G, In = N.nodes(p, c, rd, B, o, 1.5 * max(pat.shape))
    if len(G) < 6 or In.sum() <= 0: return out
    kpx = nb.kpx
    C, t, res = N.fit_laue(G, In, K=1.0 / LAMBDA_NM / kpx, kpx=kpx)
    # the net's origin o sits off the transmitted disc by the beam tilt; at the zone axis (optical axis along the
    # zone) the Laue-circle centre is at -o, so the error signal is C + o
    out.update(C=C + o, t=t, res=res, nodes=len(G), B=B, o=o)
    return out

def beam_to_image_centre(m, I0, spread=0.002, probe_nm=60.0):
    """the FluCam (screen) centre and the camera centre can differ by ~100 nm: put the beam on the particle at the
    camera centre. A slightly spread beam (~50 nm radius, checked safe on the FluCam first) is imaged on the Ceta."""
    defl = m.optics.deflectors
    m.optics.projector_mode = ProjectorMode.IMAGING
    m.optics.intensity = I0 + spread
    rate = imaging_rate(m)
    if rate > 0.3 * DAMAGE:
        m.optics.intensity = I0; log('beam to centre: rate %.3g too high, skipped' % rate); return False
    t = float(np.clip(0.3 * FULL_WELL / max(rate, 1.0), 0.005, 1.0))
    def disc():
        im, px = shot(m, 512, t); a = ndi.gaussian_filter(im, 3); b = a - np.median(a)
        if b.max() <= 0: return None, px
        w = np.clip(b - 0.5 * b.max(), 0, None); ys, xs = np.indices(a.shape)
        c = np.array([(w * xs).sum() / w.sum(), (w * ys).sum() / w.sum()]) - (np.array(a.shape)[::-1] - 1) / 2
        return c * px * 1e9, px                          # nm, (x right, y down) in the camera frame
    c0, px = disc()
    if c0 is None: m.optics.intensity = I0; return False
    b0 = defl.beam_shift; cols = []
    for d in ((probe_nm, 0), (0, probe_nm)):
        defl.beam_shift = Point(b0.x + d[0] * 1e-9, b0.y + d[1] * 1e-9); c1, _ = disc(); cols.append((c1 - c0) / probe_nm)
    J = np.column_stack(cols)                            # camera nm per beam-shift nm
    v = np.zeros(2); c2 = c0
    for _ in range(2):
        v = v + np.linalg.solve(J, -c2)
        defl.beam_shift = Point(b0.x + v[0] * 1e-9, b0.y + v[1] * 1e-9)
        c2, _ = disc()
        if c2 is None or np.hypot(*c2) < 5.0: break
    ok = c2 is not None and np.hypot(*c2) < min(15.0, np.hypot(*c0))
    if not ok: defl.beam_shift = b0                      # a bad disc fit (edge, strand): keep the screen centre
    log('beam to centre: disc at %s nm -> %s nm (rate %.3g)%s' % (np.round(c0, 1), None if c2 is None else np.round(c2, 1),
        rate, '' if ok else ' -> reverted'))
    m.optics.intensity = I0
    return ok

def beam_search(m, nb, step_nm=25.0, rmax_nm=75.0, spread=0.001, wide=True):
    """put the crossover on the crystal. The screen centre and the camera centre can differ by ~100 nm, so the beam
    looks for the crystal itself: a spiral of beam-shift offsets (beam shift is in specimen metres) with a slightly
    spread beam (~25 nm radius), diffraction as the signal, then 3x3 refinements at the crossover."""
    defl = m.optics.deflectors; bs0 = np.array([defl.beam_shift.x, defl.beam_shift.y]); I0 = m.optics.intensity
    def go(d_nm):
        v = bs0 + np.asarray(d_nm, float) * 1e-9; defl.beam_shift = Point(float(v[0]), float(v[1]))
    pts = [(i * step_nm, j * step_nm) for i in range(-8, 9) for j in range(-8, 9) if math.hypot(i, j) * step_nm <= rmax_nm]
    pts.sort(key=lambda p: math.hypot(*p))
    m.optics.intensity = I0 + spread
    best = None
    ring = [(i * 35.0, j * 35.0) for i in range(-6, 7) for j in range(-6, 7) if rmax_nm < math.hypot(i, j) * 35.0 <= 210.0]
    ring.sort(key=lambda p: math.hypot(*p))
    # a crystal far from any zone (random orientation) may excite only one or two discs: one disc counts (requiring two
    # lost the centred 8 nm Au particle on seed 33 and aligned a neighbour)
    for k, p in enumerate(pts + ring):
        if k == len(pts) and (best[0][0] or not wide): break   # the wide ring only if the near search found nothing
        go(p); r = measure_quick(nb); key = (r['ndisc'] >= 1, r['frac'])
        if best is None or key > best[0]: best = (key, np.array(p, float))
        if r['ndisc'] >= 4 and r['frac'] > 0.005: break
    m.optics.intensity = I0
    if not best[0][0]:
        go((0, 0)); log('beam search: no crystal within %.0f nm' % (210.0 if wide else rmax_nm)); return False
    c = best[1]
    for st in (12.0, 6.0, 3.0):
        lim = (210.0 if wide else rmax_nm) + 5.0
        cand = [q for q in (c + np.array([i, j]) * st for i in (-1, 0, 1) for j in (-1, 0, 1)) if np.hypot(*q) <= lim]
        sc = []
        for q in cand:
            go(q); sc.append(measure_quick(nb)['frac'])
        c = cand[int(np.argmax(sc))]
    go(c); log('beam search: crystal at %s nm from the screen centre' % np.round(c, 1))
    return True

class BeamTracker:
    """keeps the crossover on a small crystal while the stage tilts. The particle drifts with tilt (residual height
    error, tilt-axis offsets) roughly linearly in (sin a, sin b): the beam offset is predicted from a least-squares
    fit over the tilts seen so far, and re-found with a small beam-shift search when the discs vanish"""
    def __init__(self, m, nb):
        self.m, self.nb = m, nb; d = m.optics.deflectors
        self.bs0 = np.array([d.beam_shift.x, d.beam_shift.y]); self.t0 = tilts(m)
        self.pts = [(np.zeros(2), np.zeros(2))]            # (sin-tilt offsets, beam offset nm)
    def _go(self, off):
        v = self.bs0 + off * 1e-9; self.m.optics.deflectors.beam_shift = Point(float(v[0]), float(v[1]))
    def predict(self, t):
        x = np.sin(t) - np.sin(self.t0)
        if len(self.pts) < 4: return min(self.pts, key=lambda p: np.hypot(*(p[0] - x)))[1].copy()
        X = np.array([np.r_[p[0], 1.0] for p in self.pts]); Y = np.array([p[1] for p in self.pts])
        w = np.exp(-np.hypot(*(X[:, :2] - x).T) / 0.05)     # local weighting (0.05 ~ 3 deg)
        A, *_ = np.linalg.lstsq(X * w[:, None], Y * w[:, None], rcond=None)
        return np.r_[x, 1.0] @ A
    def measure(self):
        t = tilts(self.m); off = self.predict(t); self._go(off); r = measure_quick(self.nb)
        if r['ndisc'] < 1:
            best = (r['frac'], off, r)
            for st in (10.0, 5.0):
                c = best[1]
                for di in (-1, 0, 1):
                    for dj in (-1, 0, 1):
                        if di == dj == 0: continue
                        o = c + np.array([di, dj]) * st; self._go(o); q = measure_quick(self.nb)
                        if (q['ndisc'] >= 1, q['frac']) > (best[2]['ndisc'] >= 1, best[0]): best = (q['frac'], o, q)
            off, r = best[1], best[2]; self._go(off)
        if r['ndisc'] >= 1: self.pts.append((np.sin(t) - np.sin(self.t0), off))
        r['off'] = off
        return r

def coarse_search(m, nb, span_deg=3.0, step_deg=1.0, centre=None, smooth=0.7, tracker=None):
    """tilt grid around centre: the diffracted fraction (ZOLZ discs excited / transmitted) peaks near a zone. The map is
    smoothed over ~one grid step: single noisy frames (thin random crystals) do not win. With a tracker the beam
    follows the particle as it drifts with tilt."""
    t0 = tilts(m) if centre is None else np.array(centre)
    ax = np.arange(-span_deg, span_deg + 1e-9, step_deg); n = len(ax)
    F = np.zeros((n, n)); T = np.zeros((n, n, 2)); ok = np.zeros((n, n), bool); O = np.zeros((n, n, 2))
    for i, da in enumerate(ax):
        for j in (range(n) if i % 2 == 0 else range(n - 1, -1, -1)):                    # serpentine
            tilt_to(m, t0[0] + math.radians(da), t0[1] + math.radians(ax[j]))
            r = tracker.measure() if tracker else measure_quick(nb)
            if tracker: O[i, j] = r['off']
            ok[i, j] = r['ndisc'] >= 3; F[i, j] = r['frac'] if ok[i, j] else 0.0; T[i, j] = tilts(m)
    if not ok.any():                        # nothing diffracts: keep the start tilt
        tilt_to(m, *t0); log('coarse: no diffraction anywhere'); return None
    G = ndi.gaussian_filter(F, smooth, mode='nearest') if smooth else F
    i, j = np.unravel_index(np.argmax(np.where(ok, G, -1)), G.shape)
    tilt_to(m, *T[i, j])
    if tracker: tracker._go(tracker.predict(T[i, j]))
    log('coarse %.1f/%.2f deg: best frac %.4f (smoothed %.4f) at (%.2f, %.2f) deg%s' % (span_deg, step_deg, F[i, j], G[i, j],
        *np.degrees(T[i, j]), '' if not tracker else ', beam offset %s nm (%d tracked)' % (np.round(tracker.predict(T[i, j]), 1), len(tracker.pts))))
    return T[i, j]

def measure_quick(nb):
    import nbdlib as N
    pat = nb.acquire()
    g, I, c, rd, p = N.discs(pat)
    yy, xx = np.indices(pat.shape); inner = np.hypot(yy - c[0], xx - c[1]) <= 1.5 * rd
    return dict(ndisc=len(g), frac=float(I.sum() / max(p[inner].sum(), 1.0)))

# d(Laue-circle centre)/d(alpha, beta) in units of K = 1/(lambda k_px) pixels per radian: the rotation of the
# diffraction pattern relative to the goniometer axes. Measured online with two 0.3 deg probe tilts on MgO seeds 21
# and 31 (camera lengths 0.29 and 0.46 m): [[0, 0.86], [-0.92, -0.14]] and [[-0.01, 0.77], [-0.91, -0.14]].
TILT_RESPONSE = np.array([[0.0, 0.81], [-0.915, -0.14]])

FAR_MRAD = 20.0

def fine_align(m, nb, max_iter=10, tol_px=4.0, truth=None):
    """Newton on the Laue-circle centre C(alpha, beta) -> 0 (C already corrected by the net origin o), with a trust
    region: a step that makes |C| much worse (weak pattern, mis-indexed net) is taken back and the radius halved"""
    K = 1.0 / LAMBDA_NM / nb.kpx
    J = K * TILT_RESPONSE
    r = measure(nb)
    if r['C'] is None: return False
    if np.hypot(*r['C']) > FAR_MRAD * 1e-3 * K:          # Laue circle nearly a line: the fit is not trusted
        log('  far fit (%.1f mrad): not used' % (np.hypot(*r['C']) / K * 1e3)); return 'far'
    o_ref = r['o']; cur = (r, tilts(m)); lim = math.radians(1.0); rejects = 0
    for it in range(max_iter):
        rc, tc = cur
        cn = np.hypot(*rc['C'])
        if cn < tol_px: break
        step = -np.linalg.solve(J, rc['C'])
        if np.hypot(*step) > lim: step *= lim / np.hypot(*step)
        tilt_to(m, *(tc + step))
        r = None
        for _ in range(2):                              # a fit with a different net origin indexed the wrong lattice
            q = measure(nb)
            if q['C'] is not None and np.hypot(*(q['o'] - o_ref)) < 8: r = q; break
        good = r is not None and np.hypot(*r['C']) < max(1.5 * cn, cn + 40.0)
        log('  it %d: C %s (%.1f mrad), step (%.3f, %.3f) deg -> %s%s' % (it, np.round(rc['C'], 1), cn / K * 1e3, *np.degrees(step),
            'no fit' if r is None else '%.1f mrad' % (np.hypot(*r['C']) / K * 1e3), '' if good else ' rejected'))
        if good:
            cur = (r, tilts(m)); lim = max(2.0 * np.hypot(*step), math.radians(0.1))
        else:
            tilt_to(m, *tc); lim = 0.5 * np.hypot(*step); rejects += 1
            if rejects >= 3 or lim < math.radians(0.02): break
    tilt_to(m, *cur[1])
    log('  fine: |C| %.1f mrad' % (np.hypot(*cur[0]['C']) / K * 1e3))
    return True

# ------------------------------------------------------------------ imaging safety, focus, HRTEM
E = 1.602e-19
CS_M = 1.3e-3                       # spherical aberration of the objective (instrument constant)
SCHERZER_M = -1.2 * math.sqrt(CS_M * LAMBDA_NM * 1e-9)

def imaging_rate(m):
    """dose rate on the BM-Ceta (e per native pixel and second) at the current imaging settings, from the screen
    current and the lit area on the FluCam (safe for any beam)"""
    scr = m.detectors.screen
    if str(scr.position) != 'Inserted': scr.insert()
    a = m.acquisition.acquire_camera_image(CameraType.FLUCAM, 512, 0.05).data.astype(float)
    cur = scr.measure_current()
    b = ndi.gaussian_filter(a, 1) - np.median(a)
    lit = max((b > 0.5 * b.max()).sum(), 1) if b.max() > 0 else a.size
    frac = min(lit / a.size, 1.0) if b.max() > 5 * max(np.median(a), 1) else 1.0
    scr.retract()
    return cur / E / (frac * 4096 ** 2)

def safe_imaging(m, max_frac=0.3):
    """spread the beam until the Ceta dose rate is below max_frac of the damage limit; returns the rate"""
    for _ in range(8):
        rate = imaging_rate(m)
        if rate < max_frac * DAMAGE: return rate
        m.optics.intensity = float(min(m.optics.intensity + 0.05, 0.99))
    return rate

def safe_shot(m, n, rate, fill=0.25, tmax=4.0):
    t = float(np.clip(fill * FULL_WELL / max(rate, 1.0), 0.01, tmax))
    return shot(m, n, t)

def edge_blobs(im, px, size_nm=14.0, z_min=6.0):
    """particles at high magnification show as Fresnel outlines, not dark blobs: local gradient energy, smoothed
    over the particle size; [(row, col, strength)] strongest first"""
    f = max(1, int(round(0.5e-9 / px))); n0 = (im.shape[0] // f) * f
    a = im[:n0, :n0].reshape(n0 // f, f, n0 // f, f).mean((1, 3)); p = px * f
    sm = ndi.gaussian_filter(a, 0.6e-9 / p)
    g = ndi.gaussian_gradient_magnitude(sm, 1.0) ** 2
    e = ndi.gaussian_filter(g, 0.35 * size_nm * 1e-9 / p)
    z = (e - np.median(e)) / (1.4826 * np.median(np.abs(e - np.median(e))) + 1e-12)
    mx = (z == ndi.maximum_filter(z, int(size_nm * 1e-9 / p) | 1)) & (z > z_min)
    out = [(int(r * f + f // 2), int(c * f + f // 2), float(z[r, c])) for r, c in zip(*np.nonzero(mx))]
    return sorted(out, key=lambda t: -t[2])

REF_VIEW = (94000, -3e-6, 4.0)               # magnification, defocus, exposure of the reference frame (as the centring)

def reference_view(m):
    mag, df, t = REF_VIEW; set_mag(m, mag); m.optics.focusing.tem.defocus = df
    im, px = shot(m, 1024, t); return im

def restore_view(m, ref, max_px=150):
    """register the current view against the reference taken before tilting and move it back with image shift: the
    particle under the beam is then where it was when the beam found it, near the centre"""
    mag, df, t = REF_VIEW; set_mag(m, mag); m.optics.focusing.tem.defocus = df
    im, px = shot(m, 1024, t); sft, q = xshift(ref, im)
    nm = np.hypot(*sft) * px * 1e9
    if np.hypot(*sft) > max_px or nm < 2.0:
        log('view: shift %.1f nm (peak %.3f), not corrected' % (nm, q)); return
    J, _ = calibrate_image_shift(m, t=t)
    v = np.linalg.solve(J, -sft); d = m.optics.deflectors; i0 = d.image_shift
    d.image_shift = Point(i0.x + float(v[0]), i0.y + float(v[1]))
    log('view: shifted back by %.1f nm (peak %.3f)' % (nm, q))

def centre_high(m, mags=(245000,), df=-1e-6, max_nm=25.0):
    """final centring at high magnification with the image shift (exact, no stage backlash). Tilting at the eucentric
    height keeps the particle within ~20 nm, so only a blob within max_nm of the centre is taken (a larger jump would
    be a neighbouring particle). A crystal on its zone axis has little contrast without an objective aperture (a faint
    ring), so the threshold is low; with no blob near the centre nothing moves."""
    defl = m.optics.deflectors
    for mag in mags:
        set_mag(m, mag); m.optics.focusing.tem.defocus = df
        rate = safe_imaging(m)
        t = float(np.clip(0.25 * FULL_WELL / max(rate, 1.0) * 16, 0.05, 4.0))       # 1024-px frames bin 4x4
        J = None
        for rep in range(3):
            im, px = shot(m, 1024, t); P = edge_blobs(im, px, z_min=4.0)
            c = (np.array(im.shape) - 1) / 2
            P = [p for p in P[:30] if math.hypot(p[0] - c[0], p[1] - c[1]) * px * 1e9 < max_nm]
            if not P:
                log('  %d x: no particle within %.0f nm of the centre' % (mag, max_nm)); break
            best = min(P, key=lambda p: (p[0] - c[0]) ** 2 + (p[1] - c[1]) ** 2)
            off = math.hypot(best[0] - c[0], best[1] - c[1]) * px * 1e9
            log('  %d x: particle %.1f nm from centre' % (mag, off))
            if off < 2.0: break
            if J is None: J, _ = calibrate_image_shift(m, t=t)
            v = np.linalg.solve(J, -(np.array(best[:2], float) - c))
            i0 = defl.image_shift; defl.image_shift = Point(i0.x + float(v[0]), i0.y + float(v[1]))

def autofocus(m):
    sp = importlib.util.spec_from_file_location('af', HERE / 'tem_autofocus.py')
    af = importlib.util.module_from_spec(sp); sp.loader.exec_module(af)
    return af.run(m)['defocus_m']

def hrtem(m, out_dir, mag=660000, n=2048):
    set_mag(m, mag)
    rate = safe_imaging(m)
    t = float(np.clip(0.25 * FULL_WELL / max(rate, 1.0) * (4096 / n) ** 2, 0.05, 2.0))
    im, px = shot(m, n, t)
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    path = out / ('hrtem_%dx.npy' % mag); np.save(path, im.astype(np.float32))
    log('HRTEM %d x: %d px, %.3f nm/px, exposure %.2f s (rate %.3g e/px/s) -> %s' % (mag, n, px * 1e9, t, rate, path.name))
    return str(path)

# ------------------------------------------------------------------ the challenge interface
RANDOM_ORIENTATION = ('Au_on_holey_carbon', 'FeOx_core_shell', 'MgO_Au_ZnO_powder')

def run(microscope, sample: str, out_dir: str) -> dict:
    m = microscope; T0 = time.time(); LOG.clear()
    m.optics.projector_mode = ProjectorMode.IMAGING
    m.optics.deflectors.image_shift = Point(0.0, 0.0)
    m.specimen.stage.absolute_move(StagePosition(z=0.0, a=0.0, b=0.0))
    e = eucentric(m); log('eucentric z %.2f um (%.0f s)' % (e['z_m'] * 1e6, time.time() - T0))
    spot0, int0 = m.optics.spot_size_index, m.optics.intensity
    if not centre_particle(m):
        log('no particle found')
    ref = reference_view(m)                 # the centred view, to undo tilt-induced image drift at the end
    I0, b, Jnm = acquire_beam(m, 94000); log('crossover I %.3f (%.0f s)' % (I0, time.time() - T0))
    ok = beam_to_image_centre(m, I0)
    nb = NBD(m)
    # with the beam on the image centre the centred particle is within ~40 nm; further out it is another particle
    beam_search(m, nb, rmax_nm=40.0 if ok else 75.0, wide=not ok)
    if sample in RANDOM_ORIENTATION:        # nearest zone (index <= 3) of a random crystal: up to ~8 deg away
        tr = BeamTracker(m, nb)
        c = coarse_search(m, nb, span_deg=9.0, step_deg=1.5, tracker=tr)
        if c is not None: c = coarse_search(m, nb, span_deg=1.0, step_deg=0.5, centre=c, smooth=0.5, tracker=tr)
    else:                                   # faceted cubes lie within a few degrees of [001]
        c = coarse_search(m, nb, span_deg=3.0, step_deg=1.0)
    if c is not None:
        if fine_align(m, nb) in ('far', False):
            coarse_search(m, nb, span_deg=0.75, step_deg=0.25, centre=c, smooth=0.5,
                          tracker=tr if sample in RANDOM_ORIENTATION else None)
            fine_align(m, nb)
    log('zone axis: tilt (%.3f, %.3f) deg (%.0f s)' % (*np.degrees(tilts(m)), time.time() - T0))
    nb.restore()
    m.optics.spot_size_index = spot0; m.optics.intensity = int0
    restore_view(m, ref)
    centre_high(m)
    # at the eucentric height the objective readout 0 is the Gaussian focus (checked: within 1 nm), so Scherzer
    # defocus is set directly; a contrast autofocus on a crystal is biased by diffraction contrast (up to 350 nm)
    m.optics.focusing.tem.defocus = SCHERZER_M
    log('focus: Scherzer %.1f nm (%.0f s)' % (SCHERZER_M * 1e9, time.time() - T0))
    path = hrtem(m, out_dir)
    log('done (%.0f s)' % (time.time() - T0))
    return {"images": [path], "log": list(LOG)}
