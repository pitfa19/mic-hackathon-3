"""2.4 L1: rebuild of the team's four-shot ridge (review 06, methods/2.4.md), then the per-family error table the board
asks for, on practice seeds 211-220.
Method as documented:
  bank   64 independent 18-dim Gaussian design perturbations in prior units, clipped to +-2 (RNG 741185), each observed
         on the public NominalModel;
  shots  specimen out; image deflector upper x = 0.1, then image deflector lower x = 0.1; bin 16, 0.01 s;
         camera centroid (row sign reversed) and log RMS radius;
  feats  log centroid lengths, both directions, direction difference modulo pi, both log radii; centred and scaled
         by the bank's moments;
  fit    ridge, penalty 0.04 x bank size, on prior-unit perturbations; estimates clipped to +-2;
         4 shots on the column = two disjoint passes (U, L, U, L), estimates averaged;
  sd     residual RMS on the bank rows, clipped to [0.15, 1] prior units.
Not byte-identical to the archived run (that code isn't saved), so the score is compared to the documented 0.431.
Truth is read only by the official score() after every estimate is written.
Run: PYTHONPATH=../ext/MLM3_Challenges python ridge24.py  -> runs_r/ridge_<seed>.json, ridge_summary.json"""
import json, math, time
from pathlib import Path
import numpy as np
from solve24 import features, prior_sigma
HERE = Path(__file__).resolve().parent
OUT = HERE / "runs_r"; OUT.mkdir(exist_ok=True)
SEEDS = range(211, 221); N_BANK, RNG = 64, 741185; LAM = 0.04 * N_BANK; BIN, EXP = 16, 0.01
SHOTS = [("image_deflector_upper", (0.1, 0.0)), ("image_deflector_lower", (0.1, 0.0))]


def shoot(col, name, xy, seed=None):
    col.reset(); col.set_specimen(False); col.set_deflector(name, *xy)
    return features(col.acquire(exposure_s=EXP, binning=BIN) if seed is None else col.acquire(exposure_s=EXP, binning=BIN, seed=seed))


def feats(fu, fl):
    au, al = math.atan2(fu[1], fu[0]), math.atan2(fl[1], fl[0])
    d = (au - al) % math.pi
    return np.array([math.log(math.hypot(fu[0], fu[1])), math.log(math.hypot(fl[0], fl[1])),
                     math.cos(au), math.sin(au), math.cos(al), math.sin(al), math.cos(2 * d), math.sin(2 * d), fu[2], fl[2]])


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
        X.append(feats(*[shoot(M, n, xy, seed=1000 * i + j) for j, (n, xy) in enumerate(SHOTS)]))
    X = np.array(X); ok = np.isfinite(X).all(1); X, U = X[ok], U[ok]
    mu, sd = X.mean(0), X.std(0) + 1e-12; Z = (X - mu) / sd
    A = np.c_[np.ones(len(Z)), Z]; P = np.eye(A.shape[1]) * LAM; P[0, 0] = 0
    W = np.linalg.solve(A.T @ A + P, A.T @ U)
    res_sd = np.clip(np.sqrt(((A @ W - U) ** 2).mean(0)), 0.15, 1.0)
    print("bank %d/%d usable, %d features; train residual RMS (prior units) median %.2f; %.0f s" % (ok.sum(), N_BANK, X.shape[1], np.median(res_sd), time.time() - t0), flush=True)
    rows, summ = [], {}
    for seed in SEEDS:
        col = ColumnOracle("L1", seed=seed)
        f = [shoot(col, n, xy) for _ in range(2) for n, xy in SHOTS]          # 4 shots: U, L, U, L
        est = []
        for p in range(2):
            x = feats(f[2 * p], f[2 * p + 1])
            est.append(np.clip(np.r_[1, (x - mu) / sd] @ W, -2, 2) if np.isfinite(x).all() else np.zeros(len(keys)))
        u = np.mean(est, 0)
        sub = {"team": "graz", "level": "L1", "seed": seed, "acquisitions": 4, "estimates": {}}
        for (e, k), v, s0, s1, r in zip(keys, u, nom, sig, res_sd):
            sub["estimates"].setdefault(e, {})[k] = [float(s0 + v * s1), float(r * s1)]
        json.dump(sub, open(OUT / ("ridge_%d.json" % seed), "w"), indent=1)       # estimate frozen before truth
        o = ColumnOracle("L1", seed)
        r = score(sub, o.truth(allow=False), o.public_nominal)
        summ[seed] = dict(total=r["total"], accuracy=r["accuracy"], interval=r["interval"])
        for row in r["rows"]:
            rows.append(dict(seed=seed, parameter=row["parameter"], err_sigma=row["error"] / row["prior_sigma"], accuracy=row["accuracy"], interval=row["interval"]))
        print("seed %d: total %.3f (accuracy %.3f, interval %.3f)" % (seed, r["total"], r["accuracy"], r["interval"]), flush=True)
    tot = np.mean([v["total"] for v in summ.values()])
    print("mean total %.4f over %d seeds (documented ridge 0.4312, nominal 0.4096)" % (tot, len(summ)))
    fam = lambda p: {"z_mm": "z position", "half_width_mm": "half-width", "gain": "lens gain", "gain_mT_per_unit": "deflector gain", "rotation_deg": "rotation"}[p.split(".")[1]]
    print("%-15s %4s %10s %10s %9s %9s  worst parameter (mean |e|/sigma)" % ("family", "n", "mean|e|/s", "max|e|/s", "accuracy", "interval"))
    table = {}
    for fname in ("z position", "deflector gain", "lens gain", "half-width", "rotation"):
        rr = [r for r in rows if fam(r["parameter"]) == fname]; e = np.abs([r["err_sigma"] for r in rr])
        per = {}
        for r in rr: per.setdefault(r["parameter"], []).append(abs(r["err_sigma"]))
        worst = max(per, key=lambda p: np.mean(per[p]))
        table[fname] = dict(n=len(rr), mean_abs_err_sigma=float(e.mean()), max_abs_err_sigma=float(e.max()), accuracy=float(np.mean([r["accuracy"] for r in rr])),
                            interval=float(np.mean([r["interval"] for r in rr])), worst=worst, worst_mean=float(np.mean(per[worst])))
        t = table[fname]; print("%-15s %4d %10.2f %10.2f %9.3f %9.3f  %s (%.2f)" % (fname, t["n"], t["mean_abs_err_sigma"], t["max_abs_err_sigma"], t["accuracy"], t["interval"], worst, t["worst_mean"]))
    json.dump(dict(per_seed=summ, mean_total=tot, families=table, rows=rows), open(HERE / "ridge_summary.json", "w"), indent=1)
    print("%.0f s" % (time.time() - t0))
