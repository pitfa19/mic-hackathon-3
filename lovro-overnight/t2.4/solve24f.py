"""2.4 L1, fast variant of solve24.py: same measurement, same image features, same MAP objective in prior-sigma units.
Only the Jacobian changes. solve24.py differentiated rendered model images (18 x 185 renders at 0.65 s each, which
did not finish in 25 min). Here it comes from the model's ray-traced observables (camera centroid, log spot radius;
3.5 ms per state), mapped to the image features by a per-feature linear fit across all design states at the current
parameters (corr 0.998 / 0.998 / 0.974 at nominal). Residuals are still image-based (model images rendered with fixed
noise, in parallel), so model and measurement keep going through identical image processing.
Levenberg-Marquardt damping: a step is kept only if the MAP objective (chi2 + |u|^2) decreases.

Run (practice, in-process oracle, never the TEM twin):
    PYTHONPATH=../ext/MLM3_Challenges python solve24f.py --seeds 211,212 --out-dir runs
Each seed writes runs/L1_<seed>.json (submission format) and, for practice seeds, runs/L1_<seed>_score.json from the
official tem_twin3.column_oracle.score (truth is read only there, after the estimate is written)."""
from __future__ import annotations
import argparse, json, math, os, time
from pathlib import Path
import numpy as np
import solve24 as S

FEAT_OBS = (4, 5, 8)          # observables index for camera x, camera y, log camera spot radius
SURROGATE = True              # stage 1: nonlinear fit on the ray-traced surrogate before the image-based polish
SURR_NFEV = 60                # surrogate least-squares evaluations (each 185 ray traces, ~1.7 s; Jacobian = 18 of them)


def obs_feats(M, D, params):
    M.set_params(params)
    out = []
    for st in D:
        S.apply(M, st)
        y, _ = M.observables()
        out.append(y[list(FEAT_OBS)])
    return np.array(out)


def solve_fast(col, level="L1", workers=None, log=lambda *a: print(*a, flush=True), max_iter=6, init=None):
    from mlm3.column_oracle.identifiability import NominalModel
    t0 = time.time()
    nominal, hidden = col.nominal(), col.hidden_parameters()
    M = NominalModel(level)
    keys = sorted(M.base)
    assert sorted("%s.%s" % k for k in keys) == sorted("%s.%s" % (n, p) for n, ps in hidden.items() for p in ps)
    x_nom = np.array([M.base[k] for k in keys])
    ps = np.array([S.prior_sigma(k[1], nominal[k[0]]) for k in keys])
    D = S.design(level)
    obs = []
    for st in D:
        S.apply(col, st)
        obs.append(S.features(col.acquire(exposure_s=S.EXPOSURE, binning=S.BINNING)))
    obs = np.array(obs)
    log("measured %d settings in %.0f s" % (len(D), time.time() - t0))
    model = S.Model(level, keys, D, workers or max(1, (os.cpu_count() or 2) - 2))
    model.chunks = [D[i:i + 1] for i in range(len(D))]          # one state per job: better load balance (~1 min per evaluation)
    W = S.weights(obs)
    P = lambda u: {k: float(v) for k, v in zip(keys, x_nom + u * ps)}

    def img_feats(u):
        return model.eval_many([x_nom + u * ps])[0]

    def objective(u, F):
        r = S.flat(obs) - S.flat(F); ok = np.isfinite(r)
        rw = r[ok] * W[ok]
        return float(rw @ rw + u @ u), ok

    def jacobian(u, F):
        O0 = obs_feats(M, D, P(u))
        scale = np.ones(3)
        for i in range(3):                          # map observables to image features at the current point
            ok = np.isfinite(F[:, i])
            scale[i] = np.polyfit(O0[ok, i], F[ok, i], 1)[0]
        h = 0.05; cols = []
        for j in range(len(keys)):
            Oj = obs_feats(M, D, P(u + h * np.eye(len(keys))[j]))
            cols.append(S.flat((Oj - O0) * scale) / h)
        return np.stack(cols, 1), scale

    u = np.zeros(len(keys))
    if init is not None:                            # continue from a saved estimate (its values, in prior-sigma units)
        u = np.array([(init[k[0]][k[1]][0] - x_nom[i]) / ps[i] for i, k in enumerate(keys)])
    F = img_feats(u); f, _ = objective(u, F); lam = 1e-2
    log("start: objective %.1f (%.0f s)" % (f, time.time() - t0))
    if SURROGATE and init is None:
        # stage 1: full nonlinear MAP fit on the ray-traced surrogate, mapped to image features by a per-feature
        # affine fit across the design at nominal (images and observables at the same parameters)
        from scipy.optimize import least_squares
        O0 = obs_feats(M, D, P(u)); ab = []
        for i in range(3):
            ok = np.isfinite(F[:, i]); ab.append(np.polyfit(O0[ok, i], F[ok, i], 1))
        ab = np.array(ab)
        okf = np.isfinite(S.flat(obs)); Wf = W
        def res(v):
            Fs = ab[:, 1] + ab[:, 0] * obs_feats(M, D, P(v))
            r = (S.flat(obs) - S.flat(Fs)) * Wf
            return np.r_[np.where(okf, r, 0.0), v]
        ls = least_squares(res, u, bounds=(-6, 6), diff_step=0.01, x_scale=1.0, max_nfev=SURR_NFEV)
        Fn = img_feats(ls.x); fn, _ = objective(ls.x, Fn)
        log("surrogate fit: %d evaluations, surrogate cost %.4g, image objective %.1f -> %.1f (%.0f s)"
            % (ls.nfev, 2 * ls.cost, f, fn, time.time() - t0))
        if fn < f:
            u, F, f = ls.x, Fn, fn
    H = None
    for it in range(max_iter):
        J, scale = jacobian(u, F)
        r = S.flat(obs) - S.flat(F); ok = np.isfinite(r) & np.all(np.isfinite(J), 1)
        Jw, rw = J[ok] * W[ok, None], r[ok] * W[ok]
        H = Jw.T @ Jw + np.eye(len(keys)); g = Jw.T @ rw - u
        accepted = False
        for _ in range(6):
            step = np.linalg.solve(H + lam * np.diag(np.diag(H)), g)
            step *= min(1.0, 1.5 / max(np.abs(step).max(), 1e-12))
            Fn = img_feats(u + step); fn, _ = objective(u + step, Fn)
            if fn < f:
                u, F, f, accepted = u + step, Fn, fn, True; lam = max(lam / 3, 1e-4); break
            lam *= 5
        log("iter %d: objective %.1f, max step %.3f prior sigma, lambda %.2g, obs->image scale %s, %s (%.0f s)"
            % (it, f, float(np.abs(step).max()), lam, np.round(scale, 3), "kept" if accepted else "rejected", time.time() - t0))
        if not accepted or np.abs(step).max() < 0.003:
            break
    model.pool.shutdown()
    sig_u = np.sqrt(np.diag(np.linalg.inv(H))) * S.INFLATE
    est, ident = {}, {}
    for k, ui, si, p in zip(keys, u, sig_u, ps):
        est.setdefault(k[0], {})[k[1]] = [float(x_nom[keys.index(k)] + ui * p), float(min(si, 1.0) * p)]
        ratio = si / S.INFLATE
        ident["%s.%s" % k] = "well" if ratio < 0.1 else "coarse" if ratio < 0.5 else "not"
    return est, ident, len(D)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--level", default="L1"); ap.add_argument("--seeds", required=True)
    ap.add_argument("--out-dir", default="runs"); ap.add_argument("--workers", type=int, default=None)
    ap.add_argument("--init", default=None, help="continue from this submission JSON (single seed)")
    ap.add_argument("--iters", type=int, default=6)
    a = ap.parse_args()
    from mlm3.column_oracle import ColumnOracle
    out = Path(__file__).resolve().parent / a.out_dir; out.mkdir(exist_ok=True)
    for seed in [int(s) for s in a.seeds.split(",")]:
        t = time.time()
        init = json.load(open(a.init))["estimates"] if a.init else None
        est, ident, n = solve_fast(ColumnOracle(a.level, seed=seed), a.level, a.workers, max_iter=a.iters, init=init)
        sub = {"team": "graz", "level": a.level, "seed": seed, "acquisitions": round(n / math.sqrt(S.BINNING), 2),
               "estimates": est, "identifiability": ident}
        p = out / ("%s_%d.json" % (a.level, seed)); json.dump(sub, open(p, "w"), indent=1)
        if seed < 1000:                              # practice seed: official scorer (reads truth only here)
            from mlm3.column_oracle.score import score
            o = ColumnOracle(a.level, seed)
            res = score(sub, o.truth(allow=False), o.public_nominal)
            json.dump(res, open(out / ("%s_%d_score.json" % (a.level, seed)), "w"), indent=1)
            print("seed %d: score %.3f (accuracy %.3f, interval %.3f)  %.0f s" % (seed, res["total"], res["accuracy"], res["interval"], time.time() - t), flush=True)


if __name__ == "__main__":
    main()
