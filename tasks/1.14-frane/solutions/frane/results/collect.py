"""How the files in results/ were made from the full research folder. A reader does not need to run this.
    python results/collect.py RESEARCH_FOLDER"""
import csv, json, pathlib, pickle, sys
import numpy as np
S = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(__file__).resolve().parent
r3 = lambda v: float(f"{float(v):.4g}")
dump = lambda name, o: (OUT / name).write_text(json.dumps(o, indent=1) + "\n")

# 1. final rows 75-99, scored once. "ours" = a/a1, "even" = b/b_even (a different model, evenly spaced points)
L = json.loads((S / "final/result_locked.json").read_text()); o = {}
for seg in ("Forward", "Backward"):
    for m in (8, 15, 38):
        o[f"{seg}|{m}"] = {n: {k: [r3(x) for x in v] for k, v in L[f"{seg}|{m}|{key}"].items() if k != "positions"}
                           for n, key in (("linear", "linear"), ("ours", "a/a1"), ("even", "b/b_even"))}
        o[f"{seg}|{m}"]["ours minus linear, median of paired differences [95 % range]"] = {k: [r3(x) for x in v[:3]] for k, v in L[f"{seg}|{m}|a/a1 - linear"].items()}
o["positions"] = {m: L[f"Forward|{m}|a/a1"]["positions"] for m in (8, 15, 38)}
o["note"] = "each metric is [median, 95th percentile] over 2,500 curves, % of each curve's range; trained on Forward rows 0-69"
dump("final_rows.json", o)

# 2. new material inside the first map: SIMPLE learned version (one Gaussian, even points). ours (a/a1) was not run here.
T = json.loads((S / "d/stress.json").read_text()); o = {}
for case in ("normal", "cluster 0->1", "cluster 1->0", *[f"cluster {c} +{n} full" for c in ("0->1", "1->0") for n in (10, 50, 200)]):
    q = T[f"15|{case}"]; o[case] = {"linear": {k: r3(q["lin"][k][0]) for k in ("rmse", "peak", "adhesion")},
                                  "simple_even": {k: r3(q["u"][k][0]) for k in ("rmse", "peak", "adhesion")},
                                  "simple_chosen": {k: r3(q["qr"][k][0]) for k in ("rmse", "peak", "adhesion")}}
o["note"] = "15 points, development rows. cluster 0 = low-adhesion material, 1 = high-adhesion. simple = one Gaussian, not the final method"
dump("new_material.json", o)

# 3. are 15 points enough for the measurement? SIMPLE learned version, even points
o = {}
for r in csv.DictReader(open(S / "c/results.csv")):
    if r["method"] in ("linear", "gauss-u") and r["points"] in ("8", "15", "25", "38"):
        o.setdefault(f"{r['method']}|{r['points']}", {})[r["measure"]] = {k: r3(r[k]) for k in ("bias", "scatter", "sc_rel", "r", "kappa", "kappa_FB") if r[k] not in ("", "nan", "None")}
o["note"] = "scatter in nN, aJ, N/m or GPa; sc_rel = scatter / repeat spread (Forward against Backward); kappa = agreement of the two-class map with the full-curve map; gauss-u = simple learned version, even points"
dump("measurements.json", o)

# 4. second dataset, 12 Bruker maps
C = [x for p in ("dev", "final") for x in pickle.load(open(S / f"e/out/ctrl_{p}.pkl", "rb"))]
B = [x for p in ("dev", "final") for x in pickle.load(open(S / f"e/out/b_{p}.pkl", "rb"))]
DEV = ["S0", "S2", "S5", "S10", "X0", "X1", "X2", "X5", "X10"]; FIN = ["S15", "X15", "X1b"]; Q = ("rmse", "peak", "adhesion", "work")
g = lambda R, q, **k: np.mean([x[q] for x in R if all(x[a] == b for a, b in k.items())]); o = {"maps": {}, "ratio_to_linear": {}}
for mp in DEV + FIN:
    for m in (13, 26, 64):
        d = {n: {q: r3(g(C, q, map=mp, m=m, n=50, method=x)) for q in Q} for n, x in (("linear", "linear"), ("learned_50", "mix"), *([("a1_50", "A1")] if m < 64 else []))}
        d["old_maps_only"] = {q: r3(g(B, q, map=mp, m=m, method="zero-newprobe")) for q in Q}; o["maps"][f"{mp}|{m}"] = d
for m in (13, 26, 64):
    for nm, ms in (("dev", DEV), ("final", FIN), ("all", DEV + FIN)):
        e = o["ratio_to_linear"][f"{m}|{nm}"] = {}
        for x in ("learned_50", "old_maps_only"):
            for q in ("rmse", "adhesion", "peak"):
                v = np.array([np.log(o["maps"][f"{p}|{m}"][x][q] / o["maps"][f"{p}|{m}"]["linear"][q]) for p in ms]); e[f"{x} {q}"] = [r3(np.exp(v.mean())), f"{int((v < 0).sum())}/{len(ms)} maps won"]
al = lambda x: max(x["flag_maha"], x["flag_loo"]) > .25; o["alarm"] = {}
for nm, ms in (("dev", DEV), ("final", FIN)):
    P = [x for x in B if x["map"] in ms and x["m"] < 64 and (x["method"].startswith("pair") or x["method"] in ("zero-newprobe", "zero-othermaps"))]
    bad = [x for x in P if x["d_rmse"] > 0]; ok = [x for x in P if x["d_rmse"] <= 0]
    o["alarm"][nm] = {"failures caught": f"{sum(map(al, bad))}/{len(bad)}", "false alarms": f"{sum(map(al, ok))}/{len(ok)}"}
o["note"] = "nN (work in aJ), medians over contact pixels, mean of 5 draws of the 50 curves. learned_50 = simple version (one Gaussian, even points) with 50 full curves of the new map; a1_50 = the final method on the same 50 curves"
dump("second_dataset.json", o); print(json.dumps(o["ratio_to_linear"], indent=1), o["alarm"])
