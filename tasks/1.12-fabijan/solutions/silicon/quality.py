"""Silicon quality, calibrated for 2 nm pixels. Both inputs in nm."""
import numpy as np
from scipy.ndimage import gaussian_filter


def band(z):
    # Remove axis-coherent components before estimating common structure.
    z = z - z.mean(axis=1,keepdims=True)
    z -= z.mean(axis=0,keepdims=True)
    return gaussian_filter(z,1.3) - gaussian_filter(z,8.0)


def quality(a,b):
    if a.shape != (500,500) or a.shape != b.shape or not (np.isfinite(a).all() and np.isfinite(b).all()):
        raise ValueError("Need two finite 500 by 500 topographies in nm")
    a,b = a-a.mean(),b-b.mean()
    residual = float(np.std(a-b))
    mean = (a+b)*0.5
    lines = float(np.std(np.diff(mean.mean(axis=1)))/np.sqrt(2))
    window = np.hanning(mean.shape[1])
    profile = mean.mean(axis=0)
    # Estimate peak amplitude in the column profile above 10 cycles/frame.
    peak = float(2*np.max(np.abs(np.fft.rfft(window*profile)[10:]))/window.sum())
    detail = float(np.sqrt(max(0.,np.mean(band(a)*band(b)))))
    fine = float(np.std(np.diff(mean,axis=1)))
    cost = np.sqrt(residual**2 + (3*lines)**2 + (2*peak)**2)
    q = detail/(detail+cost) if detail else 0.
    flags = []
    if residual > .30:
        flags.append("direction_mismatch")
    if lines > .05:
        flags.append("row_steps")
    if peak > .04:
        flags.append("column_pattern")
    if detail < .05:
        flags.append("little_shared_detail")
    if fine < .05:
        flags.append("low_bandwidth")
    return dict(score=float(q),flags=flags,disagreement_nm=residual,line_nm=lines,
                column_peak_nm=peak,detail_nm=detail,fine_nm=fine)


def guarded(a,b):
    out = quality(a,b)
    # A heavily smoothed pair can agree because both lost spatial frequencies.
    z = (a+b)*.5
    z -= z.mean(axis=1,keepdims=True)
    z -= z.mean(axis=0,keepdims=True)
    power = np.mean(np.abs(np.fft.rfft(z*np.hanning(z.shape[1]),axis=1))**2,axis=0)
    ratio = float(np.sqrt(power[188:].mean()/max(power[63:126].mean(),1e-24)))
    out["band_ratio"] = ratio
    flags = out["flags"]
    if "low_bandwidth" in flags:
        flags.remove("low_bandwidth")
    if ratio < .1:
        flags.append("low_bandwidth")
    out["score"] *= min(1.,ratio/.1)
    return out


methods = {"quality": quality, "guarded": guarded}
