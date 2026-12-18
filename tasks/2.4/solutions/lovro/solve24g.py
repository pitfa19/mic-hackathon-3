"""2.4 L1, global variant: bank regression for the start, surrogate least squares to polish.
Measurement and image features are those of solve24.py (185 design states, bin 2, 0.01 s). The ray-traced surrogate
(NominalModel.observables: camera x, y, log spot radius) is mapped to image features by one per-feature affine fit at
nominal (seed-independent, cached). Stages per column:
  1. start: ridge regression from the mapped features to the 18 prior-unit parameters, trained on a seed-independent
     bank of surrogate observables over clipped-Gaussian designs (cached);
  2. polish: MAP least squares on the surrogate (chi2 in image-feature units + |u|^2) from that start and from nominal;
     the lower objective wins;
  3. sd: from the Gauss-Newton covariance at the solution, scaled by INFLATE and floored at FLOOR (prior units);
     INFLATE and FLOOR are chosen on the team's development seeds (3, 41, 42, 43) only.
Modes:
  python solve24g.py cache                    build the nominal map and the bank
  python solve24g.py diag 211                 diagnostic: surrogate fit started at the truth (never a prediction)
  python solve24g.py run 3,41,42,43 [tag]     estimates + official score (truth read only by score())
Run with PYTHONPATH=../ext/MLM3_Challenges."""
import json, math, os, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import solve24 as S
HERE = Path(__file__).resolve().parent
CACHE = HERE / "cache_g"; CACHE.mkdir(exist_ok=True)
OUT = HERE / "runs_g"; OUT.mkdir(exist_ok=True)
FEAT_OBS = (4, 5, 8)
N_BANK, BANK_RNG, CLIP = 2000, 20261217, 2.5
INFLATE, FLOOR = float(os.environ.get("INFLATE", 3.0)), float(os.environ.get("FLOOR", 0.05))
_M = None


def setup():
    from mlm3.column_oracle.identifiability import NominalModel
    from mlm3.column_oracle import ColumnOracle
    M = NominalModel("L1"); keys = sorted(M.base); x_nom = np.array([M.base[k] for k in keys])
    nominal = ColumnOracle("L1", seed=3).nominal()
    ps = np.array([S.prior_sigma(k[1], nominal[k[0]]) for k in keys])
    return M, keys, x_nom, ps, S.design("L1")


def obs_feats(M, D, params):
    M.set_params(params); out = []
    for st in D:
        S.apply(M, st); y, _ = M.observables(); out.append(y[list(FEAT_OBS)])
    return np.array(out)


def _bank_init():
    global _M, _CTX
    _M, *_rest = setup(); _CTX = _rest


def _bank_job(u):
    keys, x_nom, ps, D = _CTX
    return obs_feats(_M, D, {k: float(v) for k, v in zip(keys, x_nom + u * ps)})


def build_cache():
    M, keys, x_nom, ps, D = setup(); t0 = time.time()
    if not (CACHE / "map.npz").exists():
        model = S.Model("L1", keys, D, max(1, (os.cpu_count() or 2) - 3)); model.chunks = [D[i:i + 1] for i in range(len(D))]
        F = model.eval_many([x_nom])[0]; model.pool.shutdown()
        O = obs_feats(M, D, {k: float(v) for k, v in zip(keys, x_nom)}); ab = []
        for i in range(3):
            ok = np.isfinite(F[:, i]); ab.append(np.polyfit(O[ok, i], F[ok, i], 1))
            print("feature %d: slope %.4g, corr %.4f" % (i, ab[-1][0], np.corrcoef(O[ok, i], F[ok, i])[0, 1]), flush=True)
        np.savez(CACHE / "map.npz", ab=np.array(ab), F=F, O=O); print("map %.0f s" % (time.time() - t0), flush=True)
    if not (CACHE / "bank.npz").exists():
        U = np.clip(np.random.default_rng(BANK_RNG).standard_normal((N_BANK, len(keys))), -CLIP, CLIP)
        with ProcessPoolExecutor(max(1, (os.cpu_count() or 2) - 3), initializer=_bank_init) as ex:
            O = np.array(list(ex.map(_bank_job, U, chunksize=20)))
        np.savez(CACHE / "bank.npz", U=U, O=O); print("bank %d x %s, %.0f s" % (len(U), O.shape[1:], time.time() - t0), flush=True)


def measure(seed):
    p = OUT / ("obs_%d.npy" % seed)
    if p.exists(): return np.load(p)
    from mlm3.column_oracle import ColumnOracle
    col = ColumnOracle("L1", seed=seed); D = S.design("L1"); obs = []
    for st in D:
        S.apply(col, st); obs.append(S.features(col.acquire(exposure_s=S.EXPOSURE, binning=S.BINNING)))
    obs = np.array(obs); np.save(p, obs); return obs


def fit(seed, start_truth=False):
    from scipy.optimize import least_squares
    M, keys, x_nom, ps, D = setup()
    ab = np.load(CACHE / "map.npz")["ab"]
    if not start_truth:
        bank = np.load(CACHE / "bank.npz"); U, O = bank["U"], bank["O"]
    obs = measure(seed); W = S.weights(obs); okf = np.isfinite(S.flat(obs))
    P = lambda u: {k: float(v) for k, v in zip(keys, x_nom + u * ps)}
    mapped = lambda Ob: ab[:, 1] + ab[:, 0] * Ob

    def res(v):
        r = (S.flat(obs) - S.flat(mapped(obs_feats(M, D, P(v))))) * W
        return np.r_[np.where(okf, r, 0.0), v]
    starts = {}
    if start_truth:
        from mlm3.column_oracle import ColumnOracle
        tr = ColumnOracle("L1", seed=seed).truth(allow=False)
        starts["truth"] = np.array([(tr[k[0]][k[1]] - x0) / p for k, x0, p in zip(keys, x_nom, ps)])
    else:
        # ridge from mapped bank features (finite measured columns only) to prior units
        Xb = np.array([S.flat(mapped(o)) for o in O])[:, okf] * W[okf]; xq = S.flat(obs)[okf] * W[okf]
        mu, sd = Xb.mean(0), Xb.std(0) + 1e-9; Z = (Xb - mu) / sd
        A = np.c_[np.ones(len(Z)), Z]; Pn = np.eye(A.shape[1]) * 1e-2 * len(Z); Pn[0, 0] = 0
        Wr = np.linalg.solve(A.T @ A + Pn, A.T @ U)
        starts["ridge"] = np.clip(np.r_[1, (xq - mu) / sd] @ Wr, -3, 3)
        # nearest bank design in weighted feature space as a second start
        d = (((Xb - xq) / sd) ** 2).sum(1); starts["nearest"] = U[d.argmin()]
        starts["nominal"] = np.zeros(len(keys))
    best = None
    for name, u0 in starts.items():
        t = time.time(); ls = least_squares(res, u0, bounds=(-6, 6), diff_step=0.01, max_nfev=200)
        f = 2 * ls.cost; print("  start %-8s cost %.4g -> %.4g (%d evals, %.0f s)" % (name, float((res(u0) ** 2).sum()), f, ls.nfev, time.time() - t), flush=True)
        if best is None or f < best[0]: best = (f, name, ls)
    f, name, ls = best; J = ls.jac
    try: C = np.linalg.inv(J.T @ J)
    except np.linalg.LinAlgError: C = np.eye(len(keys))
    return keys, x_nom, ps, ls.x, np.sqrt(np.clip(np.diag(C), 0, None)), name, f


def submission(seed, keys, x_nom, ps, u, su):
    est = {}
    for k, x0, p, ui, si in zip(keys, x_nom, ps, u, su):
        est.setdefault(k[0], {})[k[1]] = [float(x0 + ui * p), float(min(max(si * INFLATE, FLOOR), 1.0) * p)]
    return {"team": "graz", "level": "L1", "seed": seed, "acquisitions": round(185 / math.sqrt(S.BINNING), 2), "estimates": est}


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "cache": build_cache(); sys.exit()
    from mlm3.column_oracle import ColumnOracle
    from mlm3.column_oracle.score import score
    seeds = [int(s) for s in sys.argv[2].split(",")]; tag = sys.argv[3] if len(sys.argv) > 3 else "g"
    for seed in seeds:
        t0 = time.time(); print("seed %d" % seed, flush=True)
        keys, x_nom, ps, u, su, name, f = fit(seed, start_truth=(mode == "diag"))
        np.savez(OUT / ("fit_%s_%d.npz" % (tag, seed)), u=u, su=su, f=f, start=name)
        sub = submission(seed, keys, x_nom, ps, u, su)
        json.dump(sub, open(OUT / ("%s_%d.json" % (tag, seed)), "w"), indent=1)       # frozen before scoring
        o = ColumnOracle("L1", seed); r = score(sub, o.truth(allow=False), o.public_nominal)
        e = np.array([q["error"] / q["prior_sigma"] for q in r["rows"]])
        print("seed %d (%s start, cost %.4g): total %.3f (accuracy %.3f, interval %.3f), median |e| %.3f sigma, max %.2f; %.0f s"
              % (seed, name, f, r["total"], r["accuracy"], r["interval"], np.median(np.abs(e)), np.abs(e).max(), time.time() - t0), flush=True)
        json.dump(dict(score=r, start=name, cost=f, su=su.tolist(), u=u.tolist()), open(OUT / ("%s_%d_score.json" % (tag, seed)), "w"), indent=1)
