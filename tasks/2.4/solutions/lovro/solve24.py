"""2.4 Titan column, level L1: recover the 18 hidden projection-system parameters from probe positions on the camera.

Method
  * Focus the probe on the specimen (C3 1.45, specimen out) and steer it with the beam deflectors, which are not
    hidden at L1. For every projection-lens setting of the organisers' default design (each hidden lens stepped by
    -10, -3, +3, +10 %, each image deflector excited alone and with the diffraction / intermediate lens changed) and
    every probe state, measure the spot on the camera: centroid (x, y) and the log of its rms radius.
  * The public design is an exact model of the column with the hidden values as parameters (NominalModel, the
    oracle's own physics). The same image features are computed from model images, with fixed random numbers, so
    model and measurement go through identical image processing.
  * Maximum a posteriori fit with the challenge prior (Gauss-Newton in prior-sigma units, finite-difference Jacobian
    from model images in parallel). Uncertainty = posterior covariance, inflated by INFLATE (set on dev seeds 3,
    41-43 only).

Run (practice, in-process oracle, never the TEM twin):
    PYTHONPATH=../ext/MLM3_Challenges python solve24.py --seed 211 --local --out L1_211.json
Organisers' command line (server):
    python solve24.py --level L1 --seed <secret> --url http://127.0.0.1:8790 --out L1_<secret>.json --team name
"""
from __future__ import annotations
import argparse, json, math, os, sys, time
from concurrent.futures import ProcessPoolExecutor
import numpy as np

PRIOR = {"z_mm": 2.0, "half_width_rel": 0.15, "gain": 0.05, "deflector_gain_rel": 0.10, "rotation_deg": 5.0}
C3_FOCUS = 1.45
BINNING = 2
EXPOSURE = 0.01
MODEL_SEED = 12345
INFLATE = 2.0                         # posterior sigma inflation (dev seeds only)
SIG_XY = 2e-6                         # centroid noise floor, m on the camera
SIG_LOGR = 0.02
PROBES = [None, ("beam_deflector_lower", (1.0, 0.0)), ("beam_deflector_lower", (0.0, 1.0)),
          ("beam_deflector_upper", (1.0, 0.0)), ("beam_deflector_upper", (0.0, 1.0))]


def prior_sigma(key, nominal):
    return {"z_mm": PRIOR["z_mm"], "half_width_mm": PRIOR["half_width_rel"] * nominal.get("half_width_mm", 1.0),
            "gain": PRIOR["gain"], "gain_mT_per_unit": PRIOR["deflector_gain_rel"] * nominal.get("gain_mT_per_unit", 0.1),
            "rotation_deg": PRIOR["rotation_deg"]}[key]


def design(level="L1"):
    from mlm3.column_oracle.identifiability import default_design
    out = []
    for st in default_design(level):
        for p in PROBES:
            d = dict(st["deflector"])
            if p is not None:
                d[p[0]] = p[1]
            out.append(dict(lens=dict(st["lens"], c3_lens=C3_FOCUS), deflector=d))
    return out


def apply(col, st):
    col.reset()
    col.set_specimen(False)
    for n, v in st["lens"].items():
        col.set_lens(n, v)
    for n, v in st["deflector"].items():
        col.set_deflector(n, *v)


def features(shot):
    """centroid x, y (m, camera frame: x along columns, y up) and log rms radius; NaN if the spot is not on the camera"""
    im = np.asarray(shot["image"], float)
    tot = im.sum()
    if tot < 1000:
        return np.array([np.nan] * 3)
    n, px = im.shape[0], shot["pixel_size_m"]
    c = (np.arange(n) + 0.5) * px - n * px / 2
    w = im / tot
    wx, wy = w.sum(0), w.sum(1)
    x = float(wx @ c); y = float(wy @ (-c))
    edge = im[0].sum() + im[-1].sum() + im[:, 0].sum() + im[:, -1].sum()
    if edge > 1e-3 * tot:                              # clipped by the camera edge
        return np.array([np.nan] * 3)
    r2 = float(wx @ (c - x) ** 2 + wy @ (-c - y) ** 2)
    return np.array([x, y, 0.5 * math.log(max(r2, 1e-18))])


# ---------------------------------------------------------------- model side (worker processes)
_M = None


def _init(level):
    global _M
    from mlm3.column_oracle.identifiability import NominalModel
    _M = NominalModel(level)


def _model_feats(args):
    params, sts = args
    _M.set_params({tuple(k.split("|")): v for k, v in params.items()})
    out = []
    for st in sts:
        apply(_M, st)
        out.append(features(_M.acquire(exposure_s=EXPOSURE, binning=BINNING, seed=MODEL_SEED)))
    return np.array(out)


class Model:
    def __init__(self, level, keys, D, workers):
        self.keys, self.D = keys, D
        self.pool = ProcessPoolExecutor(workers, initializer=_init, initargs=(level,))
        self.chunks = [D[i:i + 20] for i in range(0, len(D), 20)]

    def eval_many(self, vecs):
        """features for several parameter vectors (absolute values), each (len(D), 3)"""
        jobs = [({"|".join(k): float(v) for k, v in zip(self.keys, vec)}, ch) for vec in vecs for ch in self.chunks]
        res = list(self.pool.map(_model_feats, jobs))
        nc = len(self.chunks)
        return [np.concatenate(res[i * nc:(i + 1) * nc]) for i in range(len(vecs))]


def flat(F):
    return F.reshape(-1)


def weights(F):
    return np.tile([1 / SIG_XY, 1 / SIG_XY, 1 / SIG_LOGR], len(F))


def solve(col, level="L1", workers=None, log=print, max_iter=6):
    from mlm3.column_oracle.identifiability import NominalModel
    t0 = time.time()
    nominal = col.nominal()
    hidden = col.hidden_parameters()
    base_model = NominalModel(level)
    keys = sorted(base_model.base)
    assert sorted("%s.%s" % k for k in keys) == sorted("%s.%s" % (n, p) for n, ps in hidden.items() for p in ps)
    x_nom = np.array([base_model.base[k] for k in keys])
    ps = np.array([prior_sigma(k[1], nominal[k[0]]) for k in keys])
    D = design(level)
    # measure
    obs = []
    for st in D:
        apply(col, st)
        obs.append(features(col.acquire(exposure_s=EXPOSURE, binning=BINNING)))
    obs = np.array(obs)
    log("measured %d settings in %.0f s" % (len(D), time.time() - t0))
    model = Model(level, keys, D, workers or max(1, (os.cpu_count() or 2) - 1))
    W = weights(obs)
    u = np.zeros(len(keys))                         # parameters in prior-sigma units around nominal
    J = None
    h = 0.05
    for it in range(max_iter):
        vecs = [x_nom + u * ps]
        if J is None or it == 2:
            vecs += [x_nom + (u + h * np.eye(len(keys))[j]) * ps for j in range(len(keys))]
        out = model.eval_many(vecs)
        f0 = flat(out[0])
        if len(out) > 1:
            J = np.stack([(flat(o) - f0) / h for o in out[1:]], 1)
        r = flat(obs) - f0
        ok = np.isfinite(r) & np.all(np.isfinite(J), 1)
        Jw, rw = J[ok] * W[ok, None], r[ok] * W[ok]
        H = Jw.T @ Jw + np.eye(len(keys))
        g = Jw.T @ rw - u
        step = np.linalg.solve(H, g)
        step *= min(1.0, 1.5 / max(np.abs(step).max(), 1e-12))      # stay within 1.5 prior sigma per step
        u = u + step
        log("iter %d: chi2 %.1f on %d features, max step %.3f prior sigma (%.0f s)"
            % (it, float(rw @ rw), int(ok.sum()), float(np.abs(step).max()), time.time() - t0))
        if np.abs(step).max() < 0.002:
            break
    C = np.linalg.inv(H)
    sig_u = np.sqrt(np.diag(C)) * INFLATE
    model.pool.shutdown()
    est, ident = {}, {}
    for k, ui, si, p in zip(keys, u, sig_u, ps):
        v = x_nom[keys.index(k)] + ui * p
        est.setdefault(k[0], {})[k[1]] = [float(v), float(min(si, 1.0) * p)]
        ratio = si / INFLATE
        ident["%s.%s" % k] = "well" if ratio < 0.1 else "coarse" if ratio < 0.5 else "not"
    return est, ident, len(D)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--level", default="L1"); ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--url", default="http://127.0.0.1:8790"); ap.add_argument("--out", required=True)
    ap.add_argument("--team", default="graz"); ap.add_argument("--local", action="store_true")
    ap.add_argument("--workers", type=int, default=None)
    a = ap.parse_args()
    if a.local:
        from mlm3.column_oracle import ColumnOracle
        col = ColumnOracle(a.level, seed=a.seed)
    else:
        from mlm3.column_oracle.client import ColumnClient
        col = ColumnClient(a.url)
    est, ident, n = solve(col, a.level, a.workers)
    sub = {"team": a.team, "level": a.level, "seed": a.seed, "acquisitions": round(n / math.sqrt(BINNING), 2),
           "estimates": est, "identifiability": ident}
    json.dump(sub, open(a.out, "w"), indent=1)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
