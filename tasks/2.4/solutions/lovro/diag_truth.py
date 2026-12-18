"""2.4 diagnostic: MAP objective (solve24 features) at nominal, at the truth and at a saved estimate, on one practice
seed. If the truth itself leaves a large chi2, the model/measurement image chain disagrees and no optimizer can fix it.
Run: PYTHONPATH=../ext/MLM3_Challenges python diag_truth.py 211 runs/L1_211.json"""
import sys, json, os, time, numpy as np
import solve24 as S
if __name__ == "__main__":
    from mlm3.column_oracle import ColumnOracle
    from mlm3.column_oracle.identifiability import NominalModel
    seed, est_path = int(sys.argv[1]), sys.argv[2]
    col = ColumnOracle("L1", seed=seed); M = NominalModel("L1"); keys = sorted(M.base)
    D = S.design("L1"); t0 = time.time()
    obs = []
    for st in D:
        S.apply(col, st); obs.append(S.features(col.acquire(exposure_s=S.EXPOSURE, binning=S.BINNING)))
    obs = np.array(obs); W = S.weights(obs)
    truth = col.truth(allow=False); est = json.load(open(est_path))["estimates"]
    vecs = {"nominal": [M.base[k] for k in keys], "truth": [truth[k[0]][k[1]] for k in keys], "estimate": [est[k[0]][k[1]][0] for k in keys]}
    model = S.Model("L1", keys, D, max(1, os.cpu_count() - 2)); model.chunks = [D[i:i + 1] for i in range(len(D))]
    for name, v in vecs.items():
        F = model.eval_many([np.array(v)])[0]; r = obs - F
        ok = np.isfinite(r).all(1)
        chi = (r[ok] * W.reshape(-1, 3)[ok]) ** 2
        print("%-8s chi2 %.4g  on %d states; rms residual x %.1f um, y %.1f um, log r %.3f  (%.0f s)" % (
            name, chi.sum(), ok.sum(), 1e6 * np.sqrt(np.mean(r[ok, 0] ** 2)), 1e6 * np.sqrt(np.mean(r[ok, 1] ** 2)), np.sqrt(np.mean(r[ok, 2] ** 2)), time.time() - t0), flush=True)
    model.pool.shutdown()
