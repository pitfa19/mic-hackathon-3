"""Challenge 3.11 solution (work in progress): particle search, eucentric height, zone axis by Laue-circle feedback."""
import math, time, json
from pathlib import Path
import numpy as np
from scipy import ndimage as ndi
from autoscript_tem_microscope_client.structures import StagePosition, Point, CameraAcquisitionSettings
from autoscript_tem_microscope_client.enumerations import CameraType, ProjectorMode

LOG = []
def log(*a):
    s = ' '.join(str(x) for x in a); LOG.append(s); print(s, flush=True)

def set_mag(m, nominal):
    mags = list(m.optics.magnification.available_values)
    m.optics.magnification.value = min(mags, key=lambda v: abs(math.log(v.nominal / nominal)))

def shot(m, n=512, t=0.2):
    img = m.acquisition.acquire_camera_image(CameraType.BM_CETA, n, t)
    return img.data.astype(float), img.metadata.binary_result.pixel_size.x

def xshift(a, b, hp=2.0):
    """shift of b relative to a (pixels, (dy, dx)), sub-pixel; high-passed, windowed"""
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

def tilt_to(m, a=None, b=None):
    p = m.specimen.stage.position
    kw = {}
    if a is not None: kw['a'] = a
    if b is not None: kw['b'] = b
    m.specimen.stage.absolute_move(StagePosition(**kw))

def walk(m, da_deg=1.0, n=1024, t=0.5):
    """image shift (nm, 2-vector) for a tilt of +da about the current alpha, measured symmetric (-da/2..+da/2)"""
    a0 = m.specimen.stage.position.a
    tilt_to(m, a=a0 - math.radians(da_deg / 2)); im0, px = shot(m, n, t)
    tilt_to(m, a=a0 + math.radians(da_deg / 2)); im1, _ = shot(m, n, t)
    tilt_to(m, a=a0)
    s, q = xshift(im0, im1)
    return s * px * 1e9, q

def set_z(m, z):
    m.specimen.stage.absolute_move(StagePosition(z=z))

def eucentric(m, mag=21500, da=1.0, tol_um=0.25, max_iter=4):
    """stage Z where tilting does not move the image. The walk is (Z - Zeuc) sin(da) along one image direction u."""
    set_mag(m, mag)
    df_keep = m.optics.focusing.tem.defocus
    m.optics.focusing.tem.defocus = -30e-6           # contrast for the support near eucentric (in focus it vanishes)
    z0 = m.specimen.stage.position.z
    w0, _ = walk(m, da)
    u = w0 / (np.linalg.norm(w0) + 1e-12)
    est = np.linalg.norm(w0) * 1e-9 / math.sin(math.radians(da))
    zs, ss = [z0], [float(w0 @ u)]
    z1 = z0 + est; set_z(m, z1); w1, _ = walk(m, da); zs.append(z1); ss.append(float(w1 @ u))
    log('eucentric: walk %.0f nm at z %.2f um, %.0f nm at z %.2f um' % (ss[0], z0 * 1e6, ss[1], z1 * 1e6))
    ze = z1
    for it in range(max_iter):
        k, b = np.polyfit(zs, ss, 1)
        ze = -b / k
        set_z(m, ze); w, _ = walk(m, da); zs.append(ze); ss.append(float(w @ u))
        resid_um = abs(ss[-1]) / abs(k) * 1e6
        log('  z %.3f um: walk %.1f nm -> residual ~ %.2f um' % (ze * 1e6, ss[-1], resid_um))
        if resid_um < tol_um:
            break
    m.optics.focusing.tem.defocus = df_keep
    return ze


SURVEY_MAG, SURVEY_DF = 21500, -30e-6

def stage_xy(m):
    p = m.specimen.stage.position; return np.array([p.x, p.y])

def move_xy(m, xy):
    m.specimen.stage.absolute_move(StagePosition(x=float(xy[0]), y=float(xy[1])))

def calibrate_stage(m, step=300e-9, n=1024, t=0.5):
    """image shift (pixels, (row, col)) per stage metre in x and y at the current magnification: 2x2 matrix J"""
    xy0 = stage_xy(m); im0, px = shot(m, n, t)
    cols = []
    for k in range(2):
        d = np.zeros(2); d[k] = step
        move_xy(m, xy0 + d); im1, _ = shot(m, n, t)
        s, _ = xshift(im0, im1); cols.append(s / step)
    move_xy(m, xy0)
    J = np.column_stack(cols)
    return J, px

def find_particles(im, px, size_nm=(4, 60)):
    """dark compact blobs: multi-scale LoG on the smoothed frame; returns [(row, col, strength, sigma_px)]"""
    out = []
    z = (im - ndi.median_filter(im, 25)) / (np.std(im) + 1e-9)
    for s_nm in (3, 5, 8, 12, 18):
        s = s_nm / (px * 1e9)
        if s < 1.0: continue
        L = ndi.gaussian_laplace(z, s) * s * s          # dark blob -> positive response
        mx = (L == ndi.maximum_filter(L, int(3 * s) | 1)) & (L > 1.2)
        for r, c in zip(*np.nonzero(mx)):
            out.append((int(r), int(c), float(L[r, c]), s))
    # merge duplicates across scales (keep the strongest)
    out.sort(key=lambda t: -t[2]); keep = []
    for o in out:
        if all((o[0] - k[0]) ** 2 + (o[1] - k[1]) ** 2 > (2.5 * max(o[3], k[3])) ** 2 for k in keep):
            keep.append(o)
    return keep

def centre_on(m, J, target_px, shape):
    """move the stage so that the pixel target_px (row, col) comes to the frame centre"""
    d = np.array(target_px, float) - (np.array(shape) - 1) / 2.0       # where it is relative to the centre
    move = np.linalg.solve(J, -d)                                      # stage metres that shift the image by -d
    move_xy(m, stage_xy(m) + move)

# ------------------------------------------------------------------ nano-beam diffraction
FULL_WELL, DAMAGE = 2500.0, 1e5
LAMBDA_NM = 1.9687e-3          # 300 kV

def flu(m, t=0.05, n=512):
    return m.acquisition.acquire_camera_image(CameraType.FLUCAM, n, t)

def blob(a):
    a = ndi.gaussian_filter(np.asarray(a, float), 1); b = a - np.median(a); mk = b > 0.5 * b.max(); ii, jj = np.nonzero(mk)
    return ii.mean(), jj.mean(), math.sqrt(mk.sum() / math.pi), float(a.max())

class NBD:
    """condensed-beam diffraction on whatever sits at the optical axis, with the BM-Ceta kept safe"""
    def __init__(self, m, spot=9, rate_frac=0.55, frames=18):
        self.m = m; self.spot = spot; self.rate_frac = rate_frac; self.frames = frames; self.ready = False

    def setup(self):
        m = self.m
        m.optics.aperture_mechanisms.get_mechanism('SA').retract()
        m.detectors.screen.insert(); m.optics.projector_mode = ProjectorMode.IMAGING
        self.keep = dict(spot=m.optics.spot_size_index, intensity=m.optics.intensity)
        m.optics.spot_size_index = self.spot
        def peak(v):
            m.optics.intensity = float(v); return -blob(flu(m, 0.05).data)[3]
        v0 = min(np.arange(0.44, 0.521, 0.01), key=peak)
        v0 = min(np.arange(v0 - 0.01, v0 + 0.0101, 0.002), key=peak)
        v0 = min(np.arange(v0 - 0.002, v0 + 0.00201, 0.0005), key=peak)
        m.optics.intensity = float(v0); self.v0 = v0
        m.optics.projector_mode = ProjectorMode.DIFFRACTION
        cl_vals = list(m.optics.camera_length.available_values)
        m.optics.camera_length.value = min(cl_vals, key=lambda v: abs(v.nominal - 0.38))
        cl0 = m.optics.camera_length.value.nominal
        f = flu(m, 0.05); d = f.data.astype(float); _, _, r_flu, _ = blob(d)
        k_field0 = f.metadata.binary_result.pixel_size.x * d.shape[0] * 1e-9      # nm^-1 across the screen (px in 1/m)
        current = m.detectors.screen.measure_current()
        r_nat = max(r_flu, 1.0) * 4096 / d.shape[0]
        rate0 = current / 1.602e-19 / (math.pi * r_nat ** 2)
        cls = sorted(v.nominal for v in cl_vals)
        ok = [c for c in cls if rate0 * (cl0 / c) ** 2 < self.rate_frac * DAMAGE and k_field0 * cl0 / c >= 9.0]
        cl = min(ok) if ok else None
        if cl is None:
            raise RuntimeError('no safe camera length (rate0 %.3g)' % rate0)
        m.optics.camera_length.value = next(v for v in cl_vals if v.nominal == cl)
        self.rate = rate0 * (cl0 / cl) ** 2
        self.exposure = float(np.clip(0.5 * FULL_WELL * self.frames / self.rate, 0.01, 2.0))
        self.k_field = k_field0 * cl0 / cl
        log('NBD: crossover I %.4f, current %.3g A, CL %.2f m (%.1f nm^-1 across), rate %.3g e/px/s, exposure %.2f s'
            % (v0, current, cl, self.k_field, self.rate, self.exposure))
        m.detectors.screen.retract()
        self.ready = True

    def acquire(self, n=1024):
        m = self.m
        if m.optics.projector_mode != ProjectorMode.DIFFRACTION:
            m.optics.projector_mode = ProjectorMode.DIFFRACTION
        st = CameraAcquisitionSettings(camera_detector=CameraType.BM_CETA, size=n, exposure_time=self.exposure,
                                       frame_combining=self.frames)
        img = m.acquisition.acquire_camera_image_advanced(st)
        return img.data.astype(float), img.metadata.binary_result.pixel_size.x * 1e-9       # nm^-1 per pixel

    def to_imaging(self):
        m = self.m
        m.optics.projector_mode = ProjectorMode.IMAGING
        m.optics.spot_size_index = self.keep['spot']; m.optics.intensity = self.keep['intensity']

def spots(pat, kpx, r_excl=6):
    """Bragg spots: (k vectors in nm^-1 relative to the central beam, intensities, centre px)"""
    s = ndi.gaussian_filter(pat, 1.2)
    c = np.array(np.unravel_index(ndi.gaussian_filter(pat, 4).argmax(), pat.shape), float)
    bg = ndi.median_filter(s, 21)
    r = s - bg
    yy, xx = np.indices(pat.shape); rr = np.hypot(yy - c[0], xx - c[1])
    # radius of the central disc: where the azimuthal mean falls to 10 % of its peak
    prof = ndi.mean(pat, labels=np.minimum(rr.astype(int), 400), index=np.arange(400))
    rd = int(np.argmax(prof < prof[0] * 0.02)) + 3
    noise = 1.4826 * np.median(np.abs(r[rr > rd] - np.median(r[rr > rd])))
    pk = (r == ndi.maximum_filter(r, 7)) & (r > 8 * noise) & (rr > max(rd, r_excl / kpx))
    pts = np.argwhere(pk).astype(float)
    k = (pts - c)[:, ::-1] * kpx * np.array([1, -1])          # (kx, ky), y up
    inten = r[pk]
    return k, inten, c, rd
