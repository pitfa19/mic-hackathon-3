"""Estimates from saved runs. Reads the first recipe line, the run log and the fits; never the truth of the specimen.   python estimate.py SPLIT RUNDIR OUTDIR NAME...
Training recipes serve as the learned habits: all 33 for the eval split, the other 32 for a training specimen."""
import json, pathlib, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, post2 as V
P, ROOT = V.P, V.ROOT
def rows(run, split, nm, tmax=60):
    J = json.loads((run / f"{split}-{nm}.json").read_text()); L = {r["stop"]: r["lines"] for r in J["log"] if r["kind"] == "survey"}
    F = P.dedupe([f for f in json.loads((run / f"{split}-{nm}.fits.json").read_text()) if f["kind"] != "reject"], L); return P.rows([f for f in F if f["t"] <= tmax])
def one(a):
    split, run, nm = a; O = [r for r in P.load() if split != "train" or r["name"] != nm]; log = P.estimator.read_log(ROOT / f"src/tem_cnt_data/{split}/{nm}.toml"); D = rows(run, split, nm)
    p1, p2 = V.Prior1(O, log), V.Prior2(O, log); (q1, e1), (q2, e2) = p1.estimate(D), p2.estimate(D); return nm, dict(v1=q1, v2=q2, log=p1.rule(log)), dict(tubes=len(D), expected_v1=e1, expected_v2=e2, shift=p2.shift, ess=p2.ess)
if __name__ == "__main__":
    split, run, out = sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(3) as ex: A = list(ex.map(one, [(split, run, n) for n in sys.argv[4:]]))
    for k in ("v1", "v2", "log"): np.savez(out / f"est_{k}.npz", **{n: q[k] for n, q, _ in A})
    (out / "info.json").write_text(json.dumps({n: i for n, _, i in A}, default=float)); print("estimates written", len(A))
