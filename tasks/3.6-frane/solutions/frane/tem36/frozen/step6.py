"""Steps 5-6: all arms at equal microscope time, leave-one-out on the training recipes.   python step6.py RUNDIR OUT.json NAME..."""
import json, pathlib, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import posterior as P

TIMES = (0, 5, 10, 20, 40, 60, 90, 120)
TAU, NMIN, TFIRST = 1e-3, 10, 10.       # stop rule: expected gain per second (nm/s), least objects, least time; set on development recipes


def one(a):
    root, nm = a; R = P.load(); F = P.load_run(root); i = [r["name"] for r in R].index(nm); r = R[i]; O = R[:i] + R[i + 1:]
    pr = P.Prior(O, r["log"]); T = r["T"]; est = lambda fs: pr.estimate(P.rows(fs))
    res = dict(name=nm, second=P.second(r) is not None, main=r["groups"][0][1], rule=P.w1(pr.rule(r["log"]), T), average=P.w1(np.mean([o["T"] for o in O], 0), T))
    cand = [o for o in O if o["name"] in F]; nb = min(cand, key=lambda o: abs(np.log(o["log"]["catalyst_nm"] / r["log"]["catalyst_nm"])))
    own, near = F[nm], F[nb["name"]]; res["nearest_name"] = nb["name"]; c = {k: [] for k in ("own", "nearest", "shared", "raw", "n", "exp", "ess")}
    pool = [f for o in cand for f in F[o["name"]] if f["t"] <= 60]; rng = np.random.default_rng(i)
    for t in TIMES:
        k = [f for f in own if f["t"] <= t]; q, e = est(k); c["own"].append(P.w1(q, T)); c["n"].append(len(k)); c["exp"].append(e); c["ess"].append(pr.ess)
        if t == 60: res["q60"] = q.tolist()
        c["nearest"].append(P.w1(est([f for f in near if f["t"] <= t])[0], T))
        c["shared"].append(float(np.mean([P.w1(est([pool[j] for j in rng.choice(len(pool), min(len(k), len(pool)), replace=False)])[0], T) for _ in range(3)])))
        c["raw"].append(P.w1(np.quantile(np.repeat([f["d"] for f in k], [f["n"] for f in k]), P.Q200), T) if k else None)
    res["curve"] = c; res["T"] = T.tolist(); res["qrule"] = pr.rule(r["log"]).tolist()
    # stop rule, checked every 5 s: expected error / (2 t) is the expected gain per second if error falls like 1/sqrt(t)
    for t in range(int(TFIRST), 121, 5):
        k = [f for f in own if f["t"] <= t]
        if len(k) < NMIN and t < 120: continue
        q, e = est(k); res["stop"] = [t, P.w1(q, T), len(k)]
        if e / (2 * t) < TAU: break
    return res


def summary(A, t=60):
    k = TIMES.index(t); n = len(A); g = lambda a: np.array([x[a] if a in ("rule", "average") else x["curve"][a][k] for x in A], float); o = g("own"); rng = np.random.default_rng(0)
    print(f"  own images {o.mean():.3f} (median {np.median(o):.3f}), n = {n}, objects {np.mean([x['curve']['n'][k] for x in A]):.0f}")
    for a in ("rule", "nearest", "shared", "average", "raw"):
        v = g(a); d = v - o; m = np.isfinite(d); d = d[m]; b = rng.choice(d, (10000, len(d))).mean(1)
        print(f"  {a:8s} {v[m].mean():.3f} | minus own {d.mean():+.3f} +- {d.std(ddof=1) / len(d) ** .5:.3f} (95% {np.quantile(b, .025):+.3f} to {np.quantile(b, .975):+.3f}) | own better {(d > 0).sum()}, worse {(d < 0).sum()}")


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex: A = list(ex.map(one, [(sys.argv[1], n) for n in sys.argv[3:]]))
    json.dump(A, open(sys.argv[2], "w"))
    for a in A: print(f"{a['name']:4s}{'2nd' if a['second'] else '   '} rule {a['rule']:.3f} | own " + " ".join(f"{x:.3f}" for x in a["curve"]["own"]) + f" | n {a['curve']['n']} expected {a['curve']['exp'][TIMES.index(60)]:.2f} | nearest {a.get('nearest_name')} {a['curve']['nearest'][TIMES.index(60)]:.3f} | shared {a['curve']['shared'][TIMES.index(60)]:.3f} | stop {a['stop'][0]:.0f} s {a['stop'][1]:.3f}")
    print("times", TIMES)
    for nm, s in (("all", A), ("second group", [a for a in A if a["second"]]), ("no second group", [a for a in A if not a["second"]])):
        if len(s) > 1: print(nm); summary(s)
    print("stop rule: mean error", np.mean([a["stop"][1] for a in A]).round(3), "mean time", np.mean([a["stop"][0] for a in A]).round(1), "s")
