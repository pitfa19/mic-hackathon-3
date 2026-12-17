"""Experimenter's side, steps 3 and 4: what was really there, what was found, how well it was measured.   python score3.py RUNDIR NAME..."""
import json, pathlib, sys
import numpy as np, temtwin
from take_images import HERE
HALF, MINLEN, TOL = 1008., 100., 15.


def true_stage(cmds, times, h=25.):
    """Where each commanded stop really was (nm): 50 nm of stage play, plus the creep that every move adds and never gives back."""
    p = np.zeros(2); out = []; v = np.zeros(2); drift = np.zeros(2); t0 = 0.
    for c, t in zip(cmds, times):
        t = t - .75                                   # middle of the survey; the move ended about 1 s before
        drift = drift + v * 60 * (1 - np.exp(-(t - t0) / 60)); v = v * np.exp(-(t - t0) / 60); t0 = t
        q = np.clip(p, np.array(c) - h, np.array(c) + h); v = np.clip(v + 1e-3 * (q - p), -.5, .5); p = q
        drift = drift + v * .5
        out.append(p + drift)
    return out


def objects(truth, c, half):
    b = (np.r_[c - half, c + half] * 1e-9).tolist(); O = {}
    for t in truth.tubes(*b): O.setdefault(t["bundle"] or t["strand"], []).append(t)
    R = []
    for k, T in O.items():
        L = {}
        for t in T:
            a, e = np.array(t["a"][:2]) * 1e9 - c, np.array(t["b"][:2]) * 1e9 - c
            s = np.linspace(0, 1, max(2, int(np.hypot(*(e - a)) / 4) + 1)); p = a + s[:, None] * (e - a)
            L.setdefault(t["strand"], dict(p=[], d=t["outer"] * 1e9, w=len(t["walls"])))["p"].append((p, np.full(len(p), np.arctan2(*(e - a)[::-1]))))
        st = list(L.values()); P = np.concatenate([q[0] for s in st for q in s["p"]]); A = np.concatenate([q[1] for s in st for q in s["p"]])
        m = np.abs(P).max(1) < half; first = np.concatenate([q[0] for q in st[0]["p"]]); inside = (np.abs(first).max(1) < half).sum() * 4.
        R.append(dict(P=P, A=A, d=float(np.mean([s["d"] for s in st])), dmax=max(s["d"] for s in st), w=st[0]["w"], n=len(st), inside=float(inside)))
    return R


def near(o, p, th):
    d = np.hypot(*(o["P"] - p).T); i = d.argmin()
    ok = d < max(d[i] + 4, 4); da = np.abs((o["A"][ok] - th + np.pi / 2) % np.pi - np.pi / 2).min()
    return d[i], da


def main(root, names):
    root = pathlib.Path(root); O_, D_, M_ = [], [], []
    for nm in names:
        sp = nm.split("-")[1]; J = json.loads((root / f"{nm}.json").read_text()); F = json.loads((root / f"{nm}.fits.json").read_text())
        _, truth = temtwin.open(nm, samples=[(HERE / f"src/tem_cnt_data/train/{sp}.toml").read_text()], seed=J["seed"], n=64)
        S = [r for r in J["log"] if r["kind"] == "survey"]; C = true_stage([s["stage"] for s in S], [s["t"] for s in S])
        for k, (s, c) in enumerate(zip(S, C)):
            obj = [o for o in objects(truth, c, HALF)]
            for o in obj: o["hits"] = 0
            for l in s["lines"]:
                p = np.array(l["xy"]); n = len(p); sel = range(min(2, n // 2), n - min(2, n // 2), max(1, n // 12)); votes = {}
                for i in sel:
                    a, b = p[max(i - 2, 0)], p[min(i + 2, n - 1)]; th = np.arctan2(*(b - a)[::-1])
                    for j, o in enumerate(obj):
                        d, da = near(o, p[i], th)
                        if d < TOL + o["dmax"] / 2 * (o["n"] > 1) and da < np.deg2rad(10): votes[j] = votes.get(j, 0) + 1; break
                j = max(votes, key=votes.get) if votes else None
                D_.append((sp, j is not None and votes[j] >= 1, l["length"], l["peak"]))
                if j is not None: obj[j]["hits"] += 1
            for o in obj:
                if o["inside"] >= MINLEN: O_.append(dict(sp=sp, stop=k, d=o["d"], w=o["w"], n=o["n"], inside=o["inside"], found=o["hits"] > 0, hits=o["hits"]))
            for f in F:
                if f["stop"] != k: continue
                ang = f["theta"]; q = np.array(f["at"]) + f["offset"] * np.array([-np.sin(ang), np.cos(ang)]); best = None
                for o in obj:
                    d, da = near(o, q, ang)
                    if d < 14 + o["dmax"] * (o["n"] > 1) and da < .3 and (best is None or d < best[0]): best = (d, o)
                M_.append(dict(sp=sp, stop=k, line=f["line"], t=f["t"], kind=f["kind"], d=f["d"], n=f["n"], walls=f["walls"], z=f["z"], chi=f["chi"], lone_d=f.get("lone_d"), true=best and dict(d=best[1]["d"], dmax=best[1]["dmax"], n=best[1]["n"], w=best[1]["w"])))
    json.dump(dict(objects=O_, lines=[list(map(lambda v: v.item() if hasattr(v, "item") else v, r)) for r in D_], meas=M_), open(root / "score3.json", "w"))
    report(O_, D_, M_)


def report(O, D, M):
    fr = lambda s: f"{sum(o['found'] for o in s)}/{len(s)} = {np.mean([o['found'] for o in s]):.0%}" if s else "-"
    print("FOUND all", fr(O), "| detections real", f"{sum(bool(d[1]) for d in D)}/{len(D)} = {np.mean([bool(d[1]) for d in D]):.0%}", "| repeat detections", sum(max(o["hits"] - 1, 0) for o in O))
    print(" thin <2.5", fr([o for o in O if o["d"] < 2.5]), "| 2.5-5", fr([o for o in O if 2.5 <= o["d"] < 5]), "| >5", fr([o for o in O if o["d"] >= 5]))
    print(" single-walled lone", fr([o for o in O if o["w"] == 1 and o["n"] == 1]), "| single-walled bundle", fr([o for o in O if o["w"] == 1 and o["n"] > 1]), "| 2-3 walls", fr([o for o in O if o["w"] in (2, 3)]), "| 4+ walls", fr([o for o in O if o["w"] > 3]), "| d<1.3 lone", fr([o for o in O if o["d"] < 1.3 and o["n"] == 1]))
    for s in sorted({o["sp"] for o in O}, key=lambda s: int(s[1:])):
        q = [o for o in O if o["sp"] == s]; m = [x for x in M if x["sp"] == s and x["kind"] != "reject" and x["true"]]
        print(f"  {s:4s} found {fr(q)} | stops {len({o['stop'] for o in q})} | measured {len(m)} | med err {np.median([abs(x['d'] - x['true']['d']) for x in m]) if m else float('nan'):.3f}")
    print("CLOSE-UPS", len(M), {k: sum(m["kind"] == k for m in M) for k in ("lone", "bundle", "reject")}, "| accepted with nothing there", sum(m["kind"] != "reject" and not m["true"] for m in M))
    for nm, sel in (("truly lone", lambda m: m["true"]["n"] == 1), ("truly bundle", lambda m: m["true"]["n"] > 1), ("lone single-walled", lambda m: m["true"]["n"] == 1 and m["true"]["w"] == 1)):
        a = [m for m in M if m["true"] and sel(m)]; g = [m for m in a if m["kind"] != "reject"]
        if not g: continue
        e = np.array([abs(m["d"] - m["true"]["d"]) for m in g])
        print(f" {nm}: {len(a)} imaged, accepted {len(g)}, median err {np.median(e):.3f}, p90 {np.quantile(e, .9):.3f}, >0.5 nm {np.mean(e > .5):.1%}, called bundle {np.mean([m['kind'] == 'bundle' for m in g]):.0%}, tube count err median {np.median([abs(m['n'] - m['true']['n']) for m in g]):.0f}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
