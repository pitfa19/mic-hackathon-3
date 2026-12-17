"""2.4 L1: a richer regression design than the four-shot ridge, chosen only by cross-validation on a synthetic bank.
Shots (specimen out, bin 16, 0.01 s): undeflected; image deflector upper x, y and lower x, y at 0.1; and the four
hidden lenses each stepped to excitation 1.02 (one at a time). Features: centroid x, y and log RMS radius per shot.
Bank: N_BANK clipped-Gaussian designs (+-2 prior units) on the public NominalModel, observed with shot noise.
Regressors compared by 5-fold CV on the bank: linear ridge and ridge on linear + quadratic features, lambda grid.
The CV-best one is refit on the whole bank; sd = its CV residual RMS per parameter (clipped to [0.1, 1]).
Practice seeds 211-220 are only scored, never used for any choice.
Run: PYTHONPATH=../ext/MLM3_Challenges python ridge24b.py  -> runs_r/rich_<seed>.json, rich_summary.json"""
import json, time
from pathlib import Path
import numpy as np
from solve24 import features, prior_sigma
HERE = Path(__file__).resolve().parent
OUT = HERE / "runs_r"; OUT.mkdir(exist_ok=True)
SEEDS = range(211, 221); N_BANK, RNG = 512, 741185; BIN, EXP = 16, 0.01
LENSES = ["diffraction_lens", "intermediate_lens", "projector_lens_1", "projector_lens_2"]
SHOTS = [({}, {})] + [({}, {n: xy}) for n in ("image_deflector_upper", "image_deflector_lower") for xy in ((0.1, 0.0), (0.0, 0.1))] \
        + [({l: 1.02}, {}) for l in LENSES]


def observe(col, seed=None):
    out = []
    for j, (lens, defl) in enumerate(SHOTS):
        col.reset(); col.set_specimen(False)
        for n, v in lens.items(): col.set_lens(n, v)
        for n, xy in defl.items(): col.set_deflector(n, *xy)
        sh = col.acquire(exposure_s=EXP, binning=BIN) if seed is None else col.acquire(exposure_s=EXP, binning=BIN, seed=seed + j)
        out.append(features(sh))
    f = np.array(out); f[:, :2] *= 1e3                                   # mm on the camera
    return f.ravel()


def quad(Z):
    iu = np.triu_indices(Z.shape[1])
    return np.c_[Z, (Z[:, :, None] * Z[:, None, :])[:, iu[0], iu[1]]]


def ridge(A, U, lam):
    A1 = np.c_[np.ones(len(A)), A]; P = np.eye(A1.shape[1]) * lam; P[0, 0] = 0
    return np.linalg.solve(A1.T @ A1 + P, A1.T @ U)


if __name__ == "__main__":
    from mlm3.column_oracle import ColumnOracle
    from mlm3.column_oracle.identifiability import NominalModel
    from mlm3.column_oracle.score import score
    t0 = time.time()
    ref = ColumnOracle("L1", seed=SEEDS[0]); nominal = ref.public_nominal() if callable(getattr(ref, "public_nominal", None)) else ref.nominal()
    hidden = ref.hidden_parameters(); keys = [(e, k) for e, ks in hidden.items() for k in ks]
    sig = np.array([prior_sigma(k, nominal[e]) for e, k in keys]); nom = np.array([nominal[e][k] for e, k in keys])
    M = NominalModel("L1"); rng = np.random.default_rng(RNG)
    U = np.clip(rng.standard_normal((N_BANK, len(keys))), -2, 2); X = []
    for i, u in enumerate(U):
        M.set_params({k: float(v) for k, v in zip(keys, nom + u * sig)})
        X.append(observe(M, seed=100 * i))
        if i % 64 == 63: print("bank %d (%.0f s)" % (i + 1, time.time() - t0), flush=True)
    X = np.array(X); ok = np.isfinite(X).all(1); X, U = X[ok], U[ok]
    mu, sd = X.mean(0), X.std(0) + 1e-12; Z = (X - mu) / sd
    folds = np.arange(len(Z)) % 5; best = None
    for kind, F in (("linear", lambda z: z), ("quadratic", quad)):
        A = F(Z)
        for lam in (0.01, 0.1, 1, 10, 100):
            pred = np.zeros_like(U)
            for k in range(5):
                tr, te = folds != k, folds == k
                W = ridge(A[tr], U[tr], lam * tr.sum()); pred[te] = np.clip(np.c_[np.ones(te.sum()), A[te]] @ W, -2, 2)
            rms = np.sqrt(((pred - U) ** 2).mean(0)); acc = np.maximum(0, 1 - np.abs(pred - U)).mean()
            print("%-9s lambda %6.2f x n: CV rms median %.3f, CV accuracy %.3f" % (kind, lam, np.median(rms), acc), flush=True)
            if best is None or acc > best[0]: best = (acc, kind, lam, rms)
    acc, kind, lam, rms = best; F = quad if kind == "quadratic" else (lambda z: z)
    W = ridge(F(Z), U, lam * len(Z)); sdu = np.clip(rms, 0.1, 1.0)
    print("chosen %s lambda %.2f (CV accuracy %.3f); %d/%d bank rows usable; %.0f s" % (kind, lam, acc, ok.sum(), N_BANK, time.time() - t0), flush=True)
    summ, rows = {}, []
    for seed in SEEDS:
        col = ColumnOracle("L1", seed=seed); x = observe(col)
        u = np.clip(np.r_[1, F(((x - mu) / sd)[None])[0]] @ W, -2, 2) if np.isfinite(x).all() else np.zeros(len(keys))
        sub = {"team": "graz", "level": "L1", "seed": seed, "acquisitions": len(SHOTS), "estimates": {}}
        for (e, k), v, s0, s1, r in zip(keys, u, nom, sig, sdu):
            sub["estimates"].setdefault(e, {})[k] = [float(s0 + v * s1), float(r * s1)]
        json.dump(sub, open(OUT / ("rich_%d.json" % seed), "w"), indent=1)
        o = ColumnOracle("L1", seed); r = score(sub, o.truth(allow=False), o.public_nominal)
        summ[seed] = dict(total=r["total"], accuracy=r["accuracy"], interval=r["interval"])
        rows += [dict(seed=seed, parameter=q["parameter"], err_sigma=q["error"] / q["prior_sigma"], accuracy=q["accuracy"], interval=q["interval"]) for q in r["rows"]]
        print("seed %d: total %.3f (accuracy %.3f, interval %.3f)" % (seed, r["total"], r["accuracy"], r["interval"]), flush=True)
    tot = np.mean([v["total"] for v in summ.values()])
    print("mean total %.4f (rebuilt four-shot ridge 0.4264, documented 0.4312)" % tot)
    fam = lambda p: {"z_mm": "z position", "half_width_mm": "half-width", "gain": "lens gain", "gain_mT_per_unit": "deflector gain", "rotation_deg": "rotation"}[p.split(".")[1]]
    table = {}
    for fname in ("z position", "deflector gain", "lens gain", "half-width", "rotation"):
        rr = [r for r in rows if fam(r["parameter"]) == fname]; e = np.abs([r["err_sigma"] for r in rr])
        table[fname] = dict(mean_abs_err_sigma=float(e.mean()), accuracy=float(np.mean([r["accuracy"] for r in rr])), interval=float(np.mean([r["interval"] for r in rr])))
        print("%-15s mean|e|/s %.2f accuracy %.3f interval %.3f" % (fname, e.mean(), table[fname]["accuracy"], table[fname]["interval"]))
    json.dump(dict(choice=dict(kind=kind, lam=lam, cv_accuracy=acc), per_seed=summ, mean_total=tot, families=table, rows=rows), open(HERE / "rich_summary.json", "w"), indent=1)
