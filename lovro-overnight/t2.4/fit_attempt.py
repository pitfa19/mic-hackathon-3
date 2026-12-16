"""2.4 stretch probe (beyond the nominal baseline): fit the 12 hidden LENS parameters of L1 from image-derived
magnification and rotation only (grating FFT peak, the organisers' notebook function), with the organisers'
NominalModel as forward model and the challenge prior as regulariser. Deflectors stay at nominal +/- prior sigma.
Copied from tasks/2.4-lovro/baseline/baselines with a seed argument: python fit_attempt.py out.json SEED.
The fit never reads truth; truth is used only by the official score() at the end (practice seed)."""
import json, sys, time
import numpy as np
from scipy.optimize import least_squares
from mlm3.column_oracle import ColumnOracle
from mlm3.column_oracle.identifiability import NominalModel, default_design
from mlm3.column_oracle.score import score, prior_sigma

GRATING_M = 463e-9
def grating(img, px, pad=8):
    im = (img - img.mean()) * np.outer(np.hanning(img.shape[0]), np.hanning(img.shape[1]))
    n = img.shape[0] * pad
    P = np.abs(np.fft.fftshift(np.fft.fft2(im, s=(n, n))))**2
    c = n // 2; r = 3 * pad
    P[c-r:c+r+1, c-r:c+r+1] = 0
    j, i = np.unravel_index(np.argmax(P), P.shape)
    v = lambda a, b, d: 0.5 * (a - d) / (a - 2 * b + d) if (a - 2 * b + d) != 0 else 0.0
    dj = v(P[j-1, i], P[j, i], P[j+1, i]); di = v(P[j, i-1], P[j, i], P[j, i+1])
    ky, kx = (j + dj - c) / (n * px), (i + di - c) / (n * px)
    return np.log(1 / np.hypot(kx, ky) / GRATING_M), np.degrees(np.arctan2(-ky, kx)) % 90

def measure(col, st):
    col.reset(); col.set_lens("c3_lens", 0.5)
    for n, e in st["lens"].items(): col.set_lens(n, e)
    s = col.acquire(binning=1, exposure_s=0.02)
    c = s["image"].shape[0] // 2
    return grating(s["image"][c-256:c+256, c-256:c+256].astype(float), s["pixel_size_m"])

def predict(model, st):
    model.reset(); model.set_lens("c3_lens", 0.5)
    for n, e in st["lens"].items(): model.set_lens(n, e)
    y, _ = model.observables()
    return y[9], np.degrees(y[10])

wrap = lambda d: (d + 45) % 90 - 45
design = [st for st in default_design("L1") if not st["deflector"]]
model = NominalModel("L1")
# convention calibration on the PUBLIC model only: image-derived values against the model's own observables
cal = np.array([(*measure(model, st), *predict(model, st)) for st in design])
dM, dA_plus, dA_minus = cal[:, 0] - cal[:, 2], wrap(cal[:, 1] - cal[:, 3]), wrap(cal[:, 1] + cal[:, 3])
sgn = 1.0 if dA_plus.std() < dA_minus.std() else -1.0
dA = dA_plus if sgn > 0 else dA_minus
print("calibration on the nominal model, %d settings: logM offset %.4f +/- %.4f | angle offset %.2f +/- %.2f deg (sign %+d)"
      % (len(design), dM.mean(), dM.std(), dA.mean(), dA.std(), sgn))
ok = (np.abs(dM - np.median(dM)) < 0.02) & (np.abs(dA - np.median(dA)) < 1.0)
print("settings where the image analysis agrees with the model: %d / %d" % (ok.sum(), len(ok)))
for st, a, b, k in zip(design, dM, dA, ok): print("  %-34s logM img-model %+7.3f  angle img-model %+6.2f deg  %s" % (json.dumps(st["lens"]), a, b, "ok" if k else "MISMATCH"))
if "--calibrate-only" in sys.argv: sys.exit()
design = [st for st, k in zip(design, ok) if k]; offM, offA = np.median(dM[ok]), np.median(dA[ok])

SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 3
oracle = ColumnOracle("L1", seed=SEED)                       # the hidden column, public calls only
t0 = time.time(); obs = np.array([measure(oracle, st) for st in design])
print("oracle: %d acquisitions in %.0f s" % (len(design), time.time() - t0))
keys = [k for k in sorted(model.base) if k[0].endswith(("lens", "lens_1", "lens_2"))]
x0 = np.array([model.base[k] for k in keys]); ps = np.array([prior_sigma(k[1], model.public_nominal[k[0]]) for k in keys])
SM, SA = 0.003, 0.2                                        # assumed measurement noise: 0.3 % magnification, 0.2 deg
def resid(x):
    model.set_params(dict(zip(keys, x)))
    p = np.array([predict(model, st) for st in design])
    return np.concatenate([(obs[:, 0] - offM - p[:, 0]) / SM, wrap(obs[:, 1] - offA - sgn * p[:, 1]) / SA, (x - x0) / ps])
t0 = time.time(); r0 = resid(x0); fit = least_squares(resid, x0, x_scale=ps, diff_step=1e-3, max_nfev=60)
C = np.linalg.inv(fit.jac.T @ fit.jac); sig = 2 * np.sqrt(np.diag(C))                   # 2x inflated 1-sigma
print("fit: chi2 %.1f -> %.1f in %.0f s (%d evaluations)" % (np.sum(r0**2), np.sum(fit.fun**2), time.time() - t0, fit.nfev))
nom, truth = oracle.public_nominal, oracle.truth()
est = {n: {k: [nom[n].get(k, 1.0 if k == "gain" else 0.0), prior_sigma(k, nom[n])] for k in d} for n, d in truth.items()}
for (n, k), v, s in zip(keys, fit.x, sig): est[n][k] = [float(v), float(min(s, prior_sigma(k, nom[n])))]
sub = {"team": "fit-attempt", "level": "L1", "seed": SEED, "acquisitions": len(design), "estimates": est}
json.dump(sub, open(sys.argv[1], "w"), indent=1)
r = score(sub, truth, nom)
for row in r["rows"]: print("%-40s error %+9.4g  prior %7.3g  acc %.3f  int %.3f" % (row["parameter"], row["error"], row["prior_sigma"], row["accuracy"], row["interval"]))
print("lens-only fit: score %.3f (accuracy %.3f, interval %.3f)" % (r["total"], r["accuracy"], r["interval"]))
