"""Step 1: nanotube diameter distribution from the reactor log alone (first line of each recipe). Standard library only.

    python3 estimator.py            leave-one-out on the 33 training recipes; writes out/est_*.npz if numpy is there

Rule (every constant is fitted, none typed in):
  main diameter = k * catalyst_nm
  if that is below `cut` (thin, single-walled growth): a double-walled group at dw_ratio * main, holding a share dw_feed * feed
  every group is lognormal with the same spread `sigma`; 0.4 nm is the scorer's own floor.
The rule describes the organiser's recipe generator, not nature. Training truth is used for fitting only.
The eval folder is never read here.
"""
import math, pathlib, re, statistics as st, tomllib

HERE = pathlib.Path(__file__).resolve().parent
TRAIN = HERE / "src/tem_cnt_data/train"
Q = [(i + .5) / 1000 for i in range(1000)]
FLOOR = 0.4
PHI = st.NormalDist().cdf


def parse_log(line):
    return {k: float(v) for k, v in re.findall(r"(\w+) = ([\d.]+)", line)}


def read_log(path):
    """The first line only: the rest of a recipe is the truth."""
    with open(path) as f:
        return parse_log(f.readline())


def quantiles(groups, q=Q):
    """Quantiles of a lognormal mixture [(weight, median, sigma)], floored; exact (bisection), no sampling."""
    W = sum(g[0] for g in groups)
    cdf = lambda x: sum(w * PHI(math.log(x / m) / s) for w, m, s in groups) / W
    out, lo0 = [], 1e-3
    for p in q:
        lo, hi = lo0, 500.
        for _ in range(45):
            mid = math.sqrt(lo * hi)
            lo, hi = (mid, hi) if cdf(mid) < p else (lo, mid)
        lo0 = lo
        out.append(max(hi, FLOOR))
    return out


def fit(recipes):
    """Constants from training recipes (dicts with log and truth groups)."""
    thin = [r for r in recipes if r["walls"][0] == [1, 1]]
    thick = [r for r in recipes if r["walls"][0] != [1, 1]]
    k = st.median(r["groups"][0][1] / r["log"]["catalyst_nm"] for r in recipes)
    main = lambda r: k * r["log"]["catalyst_nm"]
    return {"k": k, "sigma": st.mean(r["groups"][0][2] for r in recipes),
            "cut": math.sqrt(max(map(main, thin)) * min(map(main, thick))),
            "dw_ratio": st.median(r["groups"][1][1] / r["groups"][0][1] for r in thin),
            "dw_feed": st.median(r["groups"][1][0] / (r["groups"][0][0] + r["groups"][1][0]) / r["log"]["feed"] for r in thin)}


def groups(log, c):
    m, s = c["k"] * log["catalyst_nm"], c["sigma"]
    if m >= c["cut"]:
        return [(1., m, s)]
    w = c["dw_feed"] * log["feed"]
    return [(1 - w, m, s), (w, c["dw_ratio"] * m, s)]


def predict(log, c):
    """1000 diameters (nm) standing for the specimen's distribution."""
    return quantiles(groups(log, c))


def load_training():
    R = []
    for p in sorted(TRAIN.glob("*.toml"), key=lambda p: int(p.stem[1:])):
        d = tomllib.loads(p.read_text())
        K = [k for c in d["cnt"] for k in c["kind"]]
        R.append({"name": p.stem, "log": read_log(p), "groups": [(k["weight"], *k["d"]) for k in K], "walls": [k["walls"] for k in K]})
    return R


def main():
    R = load_training()
    w1 = lambda a, b: st.mean(abs(x - y) for x, y in zip(a, b))
    # the 0.85 claim
    ks = [r["groups"][0][1] / r["log"]["catalyst_nm"] for r in R]
    err = [abs(r["groups"][0][1] / (.85 * r["log"]["catalyst_nm"]) - 1) for r in R]
    # catalyst is printed to 2 decimals: what rounding alone allows
    rnd = [.005 / r["log"]["catalyst_nm"] for r in R]
    print(f"main/catalyst: n={len(ks)} min {min(ks):.4f} max {max(ks):.4f} median {st.median(ks):.5f}; within 2-decimal rounding of 0.85: {sum(e <= x * 1.001 for e, x in zip(err, rnd))}/{len(R)}")
    print(f"main group is the heaviest: {sum(r['groups'][0][0] >= max(g[0] for g in r['groups']) for r in R)}/{len(R)}")
    est = {k: {} for k in ("catalyst", "old_H2", "rule", "k_only")}
    rows, folds = [], []
    for i, r in enumerate(R):
        T, log = quantiles(r["groups"]), r["log"]
        c = fit(R[:i] + R[i + 1:])
        folds.append(c)
        g = groups(log, c)
        e = {"catalyst": [log["catalyst_nm"]] * 1000, "old_H2": quantiles([(1., log["catalyst_nm"], .22)]),
             "k_only": quantiles([(1., c["k"] * log["catalyst_nm"], c["sigma"])]), "rule": quantiles(g)}
        for k in est:
            est[k][r["name"]] = e[k]
        second = len(r["groups"]) > (2 if r["walls"][0] == [1, 1] else 1)
        rows.append((r["name"], second, {k: w1(e[k], T) for k in e}))
    print("constants over folds:", {k: f"{min(c[k] for c in folds):.4f}..{max(c[k] for c in folds):.4f}" for k in folds[0]})
    print("all-33 constants:", {k: round(v, 5) for k, v in fit(R).items()})
    for n, s, e in rows:
        print(f"{n:4s}{' 2nd' if s else '    '}", *(f"{k} {v:.3f}" for k, v in e.items()))
    for k in est:
        v = [e[k] for *_, e in rows]
        print(f"mean {k:9s} {st.mean(v):.4f}  median {st.median(v):.3f}  max {max(v):.2f}")
    d = [e["old_H2"] - e["rule"] for *_, e in rows]
    print(f"rule vs old: {sum(x > 0 for x in d)}/33 better, paired gain {st.mean(d):.3f} +- {st.stdev(d) / 33 ** .5:.3f}")
    a, b = [e["rule"] for _, s, e in rows if s], [e["rule"] for _, s, e in rows if not s]
    print(f"second group: n={len(a)} mean {st.mean(a):.3f}; without: n={len(b)} mean {st.mean(b):.3f}; share of error {sum(a) / (sum(a) + sum(b)):.0%}")
    try:
        import numpy as np
        for k in est:
            np.savez(HERE / f"out/est_train_{k}.npz", **est[k])
        print("saved out/est_train_*.npz for score.py")
    except ImportError:
        print("numpy not installed yet: no npz written")


if __name__ == "__main__":
    main()
