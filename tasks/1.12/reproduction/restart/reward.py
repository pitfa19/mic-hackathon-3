"""Candidate silicon scan-quality reward (restart of task 1.12).

Uses measurements of the scan being scored only: the two topography passes
and, when present, the feedback-input channel of each pass.

Per octave band of spatial frequency (8 x 8 bands of |f_slow| x |f_fast|, equal
weight, the mean-and-tilt band excluded) the two passes are compared:

    S  power the passes share: real part of their cross-spectrum after
       removing a phase that depends on fast-axis frequency only
    P  power of a single pass
    detail band value = sqrt(S) / (sqrt(S) + sqrt(P - S + floor))

`detail` is the amplitude share of pass-to-pass reproducible content, the
frozen scorer's D / (D + C) form applied per band. Smoothing a pass and then
adding fresh noise lowers it in every band, which the frozen scorer missed.

`score` has the same form, but shared detail counts only by the part that is
in phase with the reproducible surface. Feedback lag displaces the two passes
in opposite directions; the phase of each pass against the surface is

    two arrays only:      half of the pass-to-pass phase each
    with feedback input:  measured per pass against u = z + c * error of the
                          other pass (c fitted on this scan by removing the
                          pass-to-pass phase of u), plus half of whatever
                          displacement that correction leaves unexplained

Phases are unwrapped along fast-axis frequency; a component displaced by more
than a quarter period counts as not in phase at all.

The feedback input is almost a function of the same pass's topography (an
integrating controller), so it adds no independent confirmation of detail. It
only decides how the pass-to-pass phase is divided between the passes.

Stripe bands: power shared by the passes at f_fast ~ 0 (row offsets, drift)
or f_slow ~ 0 (column patterns) counts as surface only up to the power per
Fourier mode of the neighbouring band, which a surface without a preferred
direction would also show.
"""
import numpy as np

EDGES = np.array([0.0, 0.004, 0.008, 0.016, 0.03125, 0.0625, 0.125, 0.25, 0.5001])
NB = len(EDGES) - 1
FLOOR_NM = 0.01          # white-noise-equivalent floor per pixel, nm
C_GRID = np.arange(0.0, 1.5001, 0.01)
JACK = 16


def detrend(z):
    """Remove the least-squares plane (tilt), nothing else."""
    n, m = z.shape
    y, x = np.mgrid[0:n, 0:m]
    g = np.stack([np.ones(z.size), x.ravel() - (m - 1) / 2, y.ravel() - (n - 1) / 2], 1)
    coef, *_ = np.linalg.lstsq(g, z.ravel(), rcond=None)
    return z - (g @ coef).reshape(z.shape)


def _window(shape):
    w = np.outer(np.hanning(shape[0]), np.hanning(shape[1]))
    return w / np.sqrt(np.mean(w ** 2))


def axis_edges(n):
    """Band edges for an axis of n pixels.

    The lowest band must hold the mean and the first harmonic, because a Hann
    window spreads row or column offsets over those two. Short axes therefore
    get a wider lowest band and may leave the next band empty.
    """
    e = EDGES.copy()
    e[1] = max(e[1], 1.5 / n)
    return np.maximum.accumulate(e)


class Bands:
    """Octave bands of the half plane f_fast >= 0 for one image shape."""

    def __init__(self, shape):
        n, m = shape
        fy = np.abs(np.fft.fftfreq(n))[:, None]
        fx = np.fft.rfftfreq(m)[None, :]
        self.iy = np.clip(np.searchsorted(axis_edges(n), fy, side="right") - 1, 0, NB - 1) * np.ones_like(fx, dtype=int)
        self.ix = np.clip(np.searchsorted(axis_edges(m), fx, side="right") - 1, 0, NB - 1) * np.ones_like(fy, dtype=int)
        # rfft keeps one of each conjugate pair for 0 < fx < Nyquist
        mult = np.full((n, m // 2 + 1), 2.0)
        mult[:, 0] = 1.0
        if m % 2 == 0:
            mult[:, -1] = 1.0
        self.mult = mult
        self.flat = (self.iy * NB + self.ix).ravel()
        self.count = np.bincount(self.flat, weights=mult.ravel(), minlength=NB * NB).reshape(NB, NB)
        rng = np.random.default_rng(12345)
        self.group = rng.integers(0, JACK, size=self.flat.size)
        self.size = n * m
        w = (self.count > 0).astype(float)
        w[0, 0] = 0.0
        self.weight = w / w.sum()
        self.floor = FLOOR_NM ** 2 * self.count / self.size
        self.inner_rows = (self.iy[:, :1] > 0).astype(float)   # rows outside the f_slow ~ 0 stripe band

    def sums(self, v):
        """Band sums of a per-mode array v, in nm^2 of image variance; shape (JACK, NB, NB)."""
        v = (v * self.mult).ravel() / self.size ** 2
        idx = self.group * (NB * NB) + self.flat
        re = np.bincount(idx, weights=v.real, minlength=JACK * NB * NB)
        out = re.reshape(JACK, NB, NB)
        if np.iscomplexobj(v):
            out = out + 1j * np.bincount(idx, weights=v.imag, minlength=JACK * NB * NB).reshape(JACK, NB, NB)
        return out

    def phase(self, x):
        """Phase per fast-axis frequency of a cross-spectrum x.

        Smoothed over 9 neighbours and unwrapped from f_fast = 0 upward, so a
        displacement of more than half a period is not mistaken for agreement.
        Modes at f_slow ~ 0 are left out: a column pattern shared by the
        passes has no lag and would pull the estimate toward zero.
        """
        col = (x * self.mult * self.inner_rows).sum(0)
        th = np.angle(np.convolve(col, np.ones(9), mode="same"))
        th[0] = 0.0                                    # f_fast = 0 has no usable phase
        return np.unwrap(th)


_BANDS = {}


def bands(shape):
    if shape not in _BANDS:
        _BANDS[shape] = Bands(shape)
    return _BANDS[shape]


def transform(z):
    z = detrend(np.asarray(z, float))
    return np.fft.rfft2(z * _window(z.shape))


def fit_gain(tf, tb, ef, eb, bd):
    """c for which the lag-corrected passes tf + c ef and tb + c eb agree best."""
    sel = (bd.ix >= 3) & (bd.ix <= 6) & (bd.iy >= 1)
    tf, tb, ef, eb = (v[sel] for v in (tf, tb, ef, eb))
    q0 = np.sum(tf * np.conj(tb))
    q1 = np.sum(ef * np.conj(tb) + tf * np.conj(eb))
    q2 = np.sum(ef * np.conj(eb))
    p0 = np.sum(np.abs(tf) ** 2 + np.abs(tb) ** 2) / 2
    p1 = np.sum((tf * np.conj(ef)).real + (tb * np.conj(eb)).real)
    p2 = np.sum(np.abs(ef) ** 2 + np.abs(eb) ** 2) / 2
    c = C_GRID
    coh = (q0 + c * q1 + c * c * q2).real / np.maximum(p0 + c * p1 + c * c * p2, 1e-300)
    return float(c[int(np.argmax(coh))])


def stripe_rule(c, count):
    """Shared power counted as surface: stripe bands capped at the neighbouring band's density.

    A band at f_fast ~ 0 (or f_slow ~ 0) may hold no more shared power per
    Fourier mode than the nearest non-empty band next to it at the same
    f_slow (or f_fast). A surface without a preferred direction satisfies
    this; row offsets and column patterns do not. `count` is the number of
    modes per band, up to a common factor.
    """
    out = np.array(c, float)
    for k in range(1, NB):
        for band, line_s, line_n in (((k, 0), c[k, 1:], count[k, 1:]), ((0, k), c[1:, k], count[1:, k])):
            near = np.nonzero(line_n > 0)[0]
            if count[band] > 0 and len(near):
                j = near[0]
                out[band] = min(c[band], count[band] * max(line_s[j], 0.0) / line_n[j])
    return out


def amplitude_share(g):
    """Map a power fraction g to sqrt(g) / (sqrt(g) + sqrt(1 - g)), odd in g.

    Negative shared power (passes anti-correlated in a band) gives a negative
    value, so bands that hold only noise average to zero instead of adding a
    positive bias, and a stronger opposing pattern keeps lowering the result.
    """
    g = np.clip(g, -1.0, 1.0)
    a = np.sqrt(np.abs(g))
    return np.sign(g) * a / (a + np.sqrt(1.0 - np.abs(g)))


def ratio(s, p, floor):
    """Amplitude share of power s within single-pass power p: sqrt(s) / (sqrt(s) + sqrt(p + floor - s))."""
    return amplitude_share(np.divide(s, p + floor, out=np.zeros_like(p), where=(p + floor) > 0))


def band_table(q, bd):
    """Band quantities from band sums q (already summed over kept jackknife groups)."""
    shared, p = q["shared"], (q["pf"] + q["pb"]) / 2
    s = np.minimum(stripe_rule(shared, bd.count), p)
    s_in = np.clip(stripe_rule(q["inphase"], bd.count), -np.abs(s), np.abs(s))
    den = p + bd.floor
    gamma = np.divide(s, den, out=np.zeros_like(p), where=den > 0)
    r2 = np.divide(s_in, den, out=np.zeros_like(p), where=den > 0)
    t = dict(shared=shared, s=s, p=p, r2=r2, rho=amplitude_share(gamma), fidelity=amplitude_share(r2))
    t["detail"] = float((bd.weight * t["rho"]).sum())
    t["quality"] = float((bd.weight * t["fidelity"]).sum())
    return t


def in_phase(err):
    """Fraction of a component that is in phase with the surface: cos^2, zero beyond a quarter period."""
    return np.where(err < np.pi / 2, np.cos(err) ** 2, 0.0)


def analyse(zf, zb, ef=None, eb=None, gain=None):
    """Spectra, phases and band sums shared by score() and aligned_passes()."""
    bd = bands(zf.shape)
    tf, tb = transform(zf), transform(zb)
    x = tf * np.conj(tb)
    theta = bd.phase(x)                                # pass-to-pass phase of the topography
    aux = ef is not None
    if aux:
        fe, be = transform(ef), transform(eb)
        if gain is None:
            gain = fit_gain(tf, tb, fe, be, bd)
        uf, ub = tf + gain * fe, tb + gain * be
        delta = bd.phase(uf * np.conj(ub))             # displacement the lag correction leaves unexplained
        lag_f = bd.phase(tf * np.conj(ub)) - delta     # forward topography against its own corrected pass
        lag_b = delta - bd.phase(uf * np.conj(tb))     # backward likewise
        psi_f, psi_b = lag_f + delta / 2, lag_b - delta / 2  # each pass against the surface
    else:
        delta, psi_f, psi_b = None, theta / 2, -theta / 2
    rot = (x * np.exp(-1j * theta)[None, :]).real
    inphase = rot * ((in_phase(np.abs(psi_f)) + in_phase(np.abs(psi_b))) / 2)[None, :]
    q = dict(shared=bd.sums(rot), inphase=bd.sums(inphase), pf=bd.sums(np.abs(tf) ** 2), pb=bd.sums(np.abs(tb) ** 2))
    return dict(bd=bd, q=q, theta=theta, psi_f=psi_f, psi_b=psi_b, delta=delta, gain=gain, aux=aux)


def aligned_passes(zf, zb, ef=None, eb=None):
    """Both passes with their fast-axis phase against the surface removed (nm).

    A pure phase rotation per fast-axis frequency: amplitudes and noise are
    unchanged. Rows are treated as periodic after removing their end-to-end
    ramp, so a few pixels at each row end are unreliable.
    """
    a = analyse(np.asarray(zf, float), np.asarray(zb, float), ef, eb)
    out = []
    for z, psi in ((zf, a["psi_f"]), (zb, a["psi_b"])):
        z = np.asarray(z, float)
        m = z.shape[1]
        ramp = z[:, :1] + (z[:, -1:] - z[:, :1]) * np.arange(m)[None, :] / (m - 1)
        out.append(np.fft.irfft(np.fft.rfft(z - ramp, axis=1) * np.exp(-1j * psi)[None, :], m, axis=1) + ramp)
    return out[0], out[1], a


def score(zf, zb, ef=None, eb=None, gain=None, pixel_nm=2.0, detail=True):
    """Score one scan.

    zf, zb : forward and backward topography in nm, same orientation, fast
             axis along columns.
    ef, eb : optional feedback input minus setpoint of each pass, converted to
             nm with the calibrated deflection sensitivity.
    Returns `score` in [0, 1] (higher is better), its jackknife standard
    error, `detail` (lag-insensitive part) and component measurements.
    """
    zf, zb = np.asarray(zf, float), np.asarray(zb, float)
    if zf.ndim != 2 or zf.shape != zb.shape or min(zf.shape) < 64:
        raise ValueError("Need two 2-D topographies of equal shape, at least 64 pixels wide")
    if not (np.isfinite(zf).all() and np.isfinite(zb).all()):
        raise ValueError("Non-finite topography")
    aux = ef is not None and eb is not None
    if aux:
        ef, eb = np.asarray(ef, float), np.asarray(eb, float)
        if ef.shape != zf.shape or eb.shape != zf.shape or not (np.isfinite(ef).all() and np.isfinite(eb).all()):
            raise ValueError("Unusable feedback-input channel")
    else:
        ef = eb = None
    a = analyse(zf, zb, ef, eb, gain)
    bd, q = a["bd"], a["q"]
    full = band_table({k: v.sum(0) for k, v in q.items()}, bd)
    qs, ds = [], []
    for g in range(JACK):                              # delete-one-group jackknife over Fourier modes
        keep = np.arange(JACK) != g
        r = band_table({k: v[keep].sum(0) * (JACK / (JACK - 1)) for k, v in q.items()}, bd)
        qs.append(r["quality"])
        ds.append(r["detail"])
    se = lambda v: float(np.sqrt((JACK - 1) / JACK * np.sum((np.array(v) - np.mean(v)) ** 2)))
    quality, det = float(np.clip(full["quality"], 0.0, 1.0)), float(np.clip(full["detail"], 0.0, 1.0))
    out = dict(score=quality, score_se=se(qs), detail=det, detail_se=se(ds),
               tracking=float(np.clip(quality / det, 0.0, 1.0)) if det > 0 else 0.0,
               mode="topography+feedback_input" if aux else "topography_only", gain=a["gain"])
    out.update(components(full, a, pixel_nm))
    out["flags"] = flags(out)
    if detail:
        out["bands"] = dict(edges_cycles_per_pixel=EDGES.tolist(), detail=full["rho"].tolist(),
                            score=full["fidelity"].tolist(), shared_nm2=full["shared"].tolist(),
                            counted_nm2=full["s"].tolist(), single_pass_nm2=full["p"].tolist(),
                            inphase_fraction=full["r2"].tolist())
        idx = np.unique(np.round(np.geomspace(1, len(a["theta"]) - 1, 24)).astype(int))
        out["phase"] = dict(fast_frequency_cycles_per_pixel=(idx / zf.shape[1]).tolist(),
                            pass_to_pass_rad=a["theta"][idx].tolist(), forward_rad=a["psi_f"][idx].tolist(),
                            backward_rad=a["psi_b"][idx].tolist(),
                            unexplained_rad=None if a["delta"] is None else a["delta"][idx].tolist())
    return out


def components(full, a, pixel_nm):
    """Component measurements in nm, derived from the band table and phases."""
    bd = a["bd"]
    s, p, c = full["s"], full["p"], full["shared"]
    w = bd.weight > 0
    excess_row = np.clip(c[1:, 0] - s[1:, 0], 0, None)          # slow bands 1..7 at f_fast ~ 0
    rho = full["rho"]
    centers = np.sqrt(EDGES[1:-1] * EDGES[2:])

    def half(profile):
        prof = profile[1:]
        above = np.where(prof >= 0.5)[0]
        if len(above) == 0:
            return float("inf")
        k = above[-1]
        if k == len(prof) - 1:
            return float(pixel_nm / centers[-1])                # at the sampling limit
        t = (prof[k] - 0.5) / max(prof[k] - prof[k + 1], 1e-12)
        return float(pixel_nm / np.exp(np.log(centers[k]) + t * (np.log(centers[k + 1]) - np.log(centers[k]))))

    m = 2 * (len(a["theta"]) - 1)
    f = np.arange(len(a["theta"])) / m
    mid = (f >= 0.03) & (f <= 0.10)                             # periods of 10 to 33 pixels

    def lag_px(psi):
        return float(np.median(np.tan(-psi[mid]) / (2 * np.pi * f[mid])))

    out = dict(
        reproducible_nm=float(np.sqrt(max((s * w).sum(), 0.0))),  # rms of counted shared detail
        single_pass_nm=float(np.sqrt((p * w).sum())),
        unshared_nm=float(np.sqrt(np.clip((p - np.clip(c, 0, None)) * w, 0, None).sum())),
        row_stripe_nm=float(np.sqrt(excess_row[2:].sum())),     # line-to-line offsets, periods < 62 rows
        slow_drift_nm=float(np.sqrt(excess_row[:2].sum())),     # shared slow-axis drift, longer periods
        column_pattern_nm=float(np.sqrt(np.clip(c[0, 1:] - s[0, 1:], 0, None).sum())),
        reproducible_variance_fraction=float(max((s * w).sum(), 0.0) / max((p * w).sum(), 1e-300)),
        top_octave_detail_fast=float(rho[1:, 7].mean()), top_octave_detail_slow=float(rho[7, 1:].mean()),
        half_period_fast_nm=half(rho[1:, :].mean(0)), half_period_slow_nm=half(rho[:, 1:].mean(1)),
        lag_forward_px=lag_px(a["psi_f"]), lag_backward_px=lag_px(a["psi_b"]),
        unexplained_phase_rad=None if a["delta"] is None else float(np.median(np.abs(a["delta"][mid]))))
    return out


def flags(r):
    """Heuristic review triggers, not part of the score; absolute thresholds apply to this 2 nm grid only."""
    f = []
    if r["row_stripe_nm"] > r["reproducible_nm"]:           # line offsets larger than the reproducible detail
        f.append("row_stripes")
    if r["slow_drift_nm"] > r["reproducible_nm"]:
        f.append("slow_drift")
    if r["column_pattern_nm"] > 0.04:
        f.append("column_pattern")
    if r["tracking"] < 0.8:
        f.append("feedback_lag")
    if r["reproducible_nm"] < 0.05:
        f.append("little_shared_detail")
    if max(r["half_period_fast_nm"], r["half_period_slow_nm"]) > 40:
        f.append("low_reproducible_bandwidth")
    return f


def topo_only(a, b):
    """Two-array interface matching the frozen scorer's signature."""
    return score(a, b, detail=False)
