"""Every table of the package, recomputed from the small saved files in saved/. No simulator, no organiser data.

Error = 1-Wasserstein distance between the estimated and the true diameter distribution, in nm (lower is better).
`DEV` are the 6 development recipes used to set the agent's constants; the other 27 training recipes are the "test recipes".
"""
import math

import numpy as np

from . import DATA
from .saved import load_json

DEV = ("S3", "S9", "S12", "S15", "S22", "S31")
TIMES = (0, 5, 10, 20, 40, 60, 90, 120)
K60 = TIMES.index(60)


def _paired(base, ours, seed=0, n=10000):
    """Gain of `ours` over `base` (positive = ours better): gain (mean), standard error, 95 % bootstrap range, median, better, worse."""
    g = np.asarray(base, float) - np.asarray(ours, float); m = np.isfinite(g); g = g[m]
    b = np.random.default_rng(seed).choice(g, (n, len(g))).mean(1)
    return dict(gain=float(g.mean()), se=float(g.std(ddof=1) / len(g) ** .5), lo=float(np.quantile(b, .025)), hi=float(np.quantile(b, .975)), median=float(np.median(g)),
                better=int((g > 0).sum()), worse=int((g < 0).sum()), n=int(len(g)))


def step6():
    A = load_json("step6.json.gz")
    return [a for a in A if a["name"] not in DEV], A


def main_comparison():
    """27 test recipes at 60 s: own images + log, against the log rule and the control arms (frozen step 6 output)."""
    A, A33 = step6()
    arm = lambda k: np.array([a[k] if k in ("rule", "average") else a["curve"][k][K60] for a in A], float)
    own = arm("own"); rows = {"own": dict(mean=float(own.mean()), median=float(np.median(own)))}
    for k, label in (("rule", "log rule only (0 s of microscope)"), ("nearest", "images of the nearest-catalyst specimen + log"), ("shared", "shared images pooled from other specimens + log"),
                     ("average", "average distribution of the other recipes"), ("raw", "own images without the log")):
        v = arm(k); rows[k] = dict(label=label, mean=float(v[np.isfinite(v)].mean()), **_paired(v, own))
    own33 = np.array([a["curve"]["own"][K60] for a in A33]); rule33 = np.array([a["rule"] for a in A33])
    rows["all33"] = dict(own=float(own33.mean()), rule=float(rule33.mean()), **_paired(rule33, own33))
    sec = {}
    for name, sel in (("with a second group", [a for a in A if a["second"]]), ("without", [a for a in A if not a["second"]])):
        o = np.array([a["curve"]["own"][K60] for a in sel]); r = np.array([a["rule"] for a in sel]); sec[name] = dict(count=len(sel), rule=float(r.mean()), own=float(o.mean()), **_paired(r, o))
    rows["second"] = sec
    return rows


def time_curve():
    A, _ = step6(); g = lambda k: np.array([a["curve"][k] for a in A], float)
    own, near = g("own"), g("nearest"); rule = np.array([a["rule"] for a in A]); se = own.std(0, ddof=1) / len(A) ** .5
    return dict(times=list(TIMES), own=own.mean(0).tolist(), own_se=se.tolist(), nearest=near.mean(0).tolist(), shared=np.nanmean(g("shared"), 0).tolist(), rule=float(rule.mean()),
                average=float(np.mean([a["average"] for a in A])), tubes=np.mean(g("n"), 0).tolist(),
                stop_rule=dict(error=float(np.mean([a["stop"][1] for a in A])), time=float(np.mean([a["stop"][0] for a in A])), min=float(min(a["stop"][0] for a in A)), max=float(max(a["stop"][0] for a in A))))


def finding():
    """Found objects and measurement accuracy on the 27 test recipes (frozen score3 output, which needed the truth to produce)."""
    S = load_json("score3_all33.json.gz"); O = [o for o in S["objects"] if o["sp"] not in DEV]; D = [d for d in S["lines"] if d[0] not in DEV]; M = [m for m in S["meas"] if m["sp"] not in DEV]
    fr = lambda s: (sum(o["found"] for o in s), len(s))
    out = dict(all=fr(O), real_detections=(sum(bool(d[1]) for d in D), len(D)), thin=fr([o for o in O if o["d"] < 2.5]), mid=fr([o for o in O if 2.5 <= o["d"] < 5]), thick=fr([o for o in O if o["d"] >= 5]),
               sw_bundle=fr([o for o in O if o["w"] == 1 and o["n"] > 1]), sw_lone=fr([o for o in O if o["w"] == 1 and o["n"] == 1]),
               lone_08_10=fr([o for o in O if o["w"] == 1 and o["n"] == 1 and .8 <= o["d"] < 1.0]), lone_lt08=fr([o for o in O if o["w"] == 1 and o["n"] == 1 and o["d"] < .8]))
    L = [m for m in M if m["true"] and m["true"]["n"] == 1 and m["kind"] != "reject"]; e = np.array([abs(m["d"] - m["true"]["d"]) for m in L])
    out["lone_measure"] = dict(n=len(L), median=float(np.median(e)), p90=float(np.quantile(e, .9)))
    B = [m for m in M if m["true"] and m["true"]["n"] > 1 and m["kind"] != "reject"]; e = np.array([abs(m["d"] - m["true"]["d"]) for m in B])
    out["bundle_measure"] = dict(n=len(B), median=float(np.median(e)), over_half=float(np.mean(e > .5)), called_single=float(np.mean([m["kind"] == "lone" for m in B])))
    out["accepted_with_nothing_there"] = (sum(m["kind"] != "reject" and not m["true"] for m in M), len(M))
    return out


def replay():
    """Public replay, 25 eval specimens: the organiser's score.py output saved once per estimate file."""
    S = load_json("replay_scores.json"); names = [f"S{i}" for i in range(1, 26)]
    A = {k: np.array([S[k][n] for n in names]) for k in ("log", "v1", "v2")}; tubes = [S["info"][n]["tubes"] for n in names]
    out = dict(names=names, tubes=tubes, log=A["log"].tolist(), v1=A["v1"].tolist(), v2=A["v2"].tolist(), mean={k: float(v.mean()) for k, v in A.items()}, median={k: float(np.median(v)) for k, v in A.items()})
    out["v1_over_log"] = _paired(A["log"], A["v1"]); out["v2_over_log"] = _paired(A["log"], A["v2"]); out["v2_over_v1"] = _paired(A["v1"], A["v2"])
    g = A["log"] - A["v1"]; out["v1_gain_without_best3"] = float(np.sort(g)[:-3].mean())
    keep = np.array([n not in ("S15", "S24") for n in names]); out["without_S15_S24"] = dict(log=float(A["log"][keep].mean()), v1=float(A["v1"][keep].mean()), **_paired(A["log"][keep], A["v1"][keep]))
    top = np.argsort(-g)[:3]; out["top3_share"] = float(g[np.argsort(-g)[:3]].sum() / g.sum()); out["top3"] = [names[i] for i in top]
    worst = np.argsort(g)[:2]; out["worst"] = [(names[i], float(A["log"][i]), float(A["v1"][i])) for i in worst]
    return out


def stress():
    """The 0.85 rule made wrong on purpose: constant multiplied by `off`. Mean error of the log rule, version 1 and version 2."""
    OFF = (1., .95, 1.05, .9, 1.1, .8, 1.2); res = {}
    for tag in ("dev", "test"):
        A = load_json(f"stress_{tag}.json.gz"); key = "0.1,0.8"
        get = lambda f: [float(np.mean([f(a) for a in A if a["off"] == o])) for o in OFF]
        res[tag] = dict(off=list(OFF), rule=get(lambda a: a["rule"]), v1=get(lambda a: a["v1"]), v2=get(lambda a: a["v2"][key] if isinstance(a["v2"], dict) and key in a["v2"] else float("nan")), n=len({a["name"] for a in A}))
    return res


def spread():
    """Ten recipes imaged three times (original run, seeds 3000 and 4000), both versions on the same images."""
    S = __import__("json").loads((DATA / "spread_scores.json").read_text()); runs = ("original", "seed3000", "seed4000"); names = list(S["original"]["info"])
    out = dict(names=names, means={k: [float(np.mean([S[r][k][n] for n in names])) for r in runs] for k in ("log", "v1", "v2")})
    d = []
    for n in names:
        v = [S[r]["v1"][n] for r in runs]
        d += [abs(v[0] - v[1]), abs(v[0] - v[2]), abs(v[1] - v[2])]
    sd = [np.std([S[r]["v1"][n] for r in runs], ddof=1) for n in names]; out["v1_sd_rms"] = float(np.sqrt(np.mean(np.square(sd)))); out["v1_sd_median"] = float(np.median(sd))
    out["v1_pair_diff_rms"] = float(np.sqrt(np.mean(np.square(d)))); out["v1_pair_diff_median"] = float(np.median(d))
    out["v1_beats_log"] = sum(S[r]["v1"][n] < S[r]["log"][n] for r in runs for n in names); out["v2_beats_log"] = sum(S[r]["v2"][n] < S[r]["log"][n] for r in runs for n in names); out["runs"] = len(runs) * len(names)
    rng = {n: (min(S[r]["v1"][n] for r in runs), max(S[r]["v1"][n] for r in runs)) for n in names}; out["range"] = rng
    out["s17_never_helped"] = all(S[r]["v1"]["S17"] >= S[r]["log"]["S17"] - 1e-9 for r in runs)
    return out


def side():
    return __import__("json").loads((DATA / "side_results.json").read_text())


def _fmt(x, k=3):
    return f"{x:.{k}f}"


def markdown():
    """All tables as one Markdown text, plus the dict behind it."""
    M, T, F, R, X, Sp = main_comparison(), time_curve(), finding(), replay(), stress(), spread()
    L = []
    p = lambda s="": L.append(s)
    g = lambda d: f"{d['gain']:.3f} ± {d['se']:.3f}"
    p("# Tables (recomputed from saved/, simulation only)\n")
    p("## 1. Main comparison at 60 s of simulated microscope time, 27 test recipes (training recipes not used for tuning)\n")
    p("| Estimate | mean error (nm) | own images better by (± standard error) | 95 % range | better / worse |\n|---|---:|---:|---|---:|")
    p(f"| **Own images + log (version 1)** | **{_fmt(M['own']['mean'])}** | | | |")
    for k in ("rule", "nearest", "shared", "average", "raw"):
        r = M[k]; p(f"| {r['label']} | {_fmt(r['mean'])} | {g(r)} | {r['lo']:.2f} to {r['hi']:.2f} | {r['better']} / {r['worse']} |")
    a = M["all33"]; p(f"\nAll 33 recipes, including the 6 used for tuning: {_fmt(a['own'])} against {_fmt(a['rule'])} nm, {a['better']} better and {a['worse']} worse.\n")
    p("| Test recipes | n | log rule | own images | gain | better / worse |\n|---|---:|---:|---:|---:|---:|")
    for k, r in M["second"].items(): p(f"| {k} | {r['count']} | {_fmt(r['rule'])} | {_fmt(r['own'])} | {g(r)} | {r['better']} / {r['worse']} |")
    p("\n## 2. Error against microscope time (mean over the 27 test recipes)\n")
    p("| Microscope time (s) | " + " | ".join(str(t) for t in T["times"]) + " |\n|---|" + "---:|" * len(T["times"]))
    p("| own images + log (nm) | " + " | ".join(_fmt(v) for v in T["own"]) + " |"); p("| nearest-catalyst images + log (nm) | " + " | ".join(_fmt(v) for v in T["nearest"]) + " |")
    p("| shared images + log (nm) | " + " | ".join(_fmt(v) for v in T["shared"]) + " |"); p("| mean tubes measured | " + " | ".join(f"{v:.0f}" for v in T["tubes"]) + " |")
    p(f"\nLog rule (uses no microscope time): {_fmt(T['rule'])} nm. Stop rule (stop when expected gain is under 0.001 nm/s): {_fmt(T['stop_rule']['error'])} nm after {T['stop_rule']['time']:.0f} s on average ({T['stop_rule']['min']:.0f} to {T['stop_rule']['max']:.0f} s).\n")
    p("## 3. Finding and measuring tubes (27 test recipes)\n")
    f = lambda k: f"{F[k][0]} of {F[k][1]} ({100 * F[k][0] / F[k][1]:.0f} %)"
    p("| Tubes | Found |\n|---|---:|")
    for k, lab in (("all", "all objects"), ("thin", "thin, under 2.5 nm"), ("mid", "2.5 to 5 nm"), ("thick", "thick, over 5 nm"), ("sw_bundle", "single-walled in bundles"), ("sw_lone", "single-walled, lone"), ("lone_08_10", "lone, 0.8 to 1.0 nm"), ("lone_lt08", "lone, under 0.8 nm")): p(f"| {lab} | {f(k)} |")
    p(f"\nDetections that were real: {f('real_detections')}. Lone tubes measured: median error {F['lone_measure']['median']:.3f} nm (90 % within {F['lone_measure']['p90']:.2f}). "
      f"Bundles: median error of the mean tube width {F['bundle_measure']['median']:.3f} nm, {100 * F['bundle_measure']['over_half']:.0f} % off by more than 0.5 nm, {100 * F['bundle_measure']['called_single']:.0f} % taken for one tube. "
      f"Close-ups accepted with no true tube matched: {F['accepted_with_nothing_there'][0]} of {F['accepted_with_nothing_there'][1]}.\n")
    p("## 4. Public replay, 25 evaluation specimens (not blind), organiser's score.py\n")
    p("| | log rule | version 1 (primary) | version 2 (post hoc) |\n|---|---:|---:|---:|")
    p(f"| mean error (nm) | {R['mean']['log']:.3f} | **{R['mean']['v1']:.3f}** | {R['mean']['v2']:.3f} |"); p(f"| median error (nm) | {R['median']['log']:.3f} | {R['median']['v1']:.3f} | {R['median']['v2']:.3f} |")
    v1, v2 = R["v1_over_log"], R["v2_over_log"]
    p(f"| gain over the log rule | | {g(v1)} (95 % {v1['lo']:.2f} to {v1['hi']:.2f}) | {g(v2)} (95 % {v2['lo']:.2f} to {v2['hi']:.2f}) |"); p(f"| better / worse than the log rule | | {v1['better']} / {v1['worse']} | {v2['better']} / {v2['worse']} |")
    w = R["without_S15_S24"]; p(f"\nWithout S15 and S24 (opened in full by an earlier agent): log rule {w['log']:.3f}, version 1 {w['v1']:.3f}, gain {g(w)} (95 % {w['lo']:.2f} to {w['hi']:.2f}), {w['better']} better and {w['worse']} worse. "
                                f"Gain without the best three specimens: {R['v1_gain_without_best3']:.3f} nm. The best three ({', '.join(R['top3'])}) make {100 * R['top3_share']:.0f} % of the total gain. "
                                f"Worst: " + "; ".join(f"{n} ({a_:.3f} against {b_:.3f})" for n, a_, b_ in R["worst"]) + ".\n")
    p("| Specimen | tubes | log rule | version 1 | version 2 |\n|---|---:|---:|---:|---:|")
    for i, n in enumerate(R["names"]): p(f"| {n} | {R['tubes'][i]} | {R['log'][i]:.3f} | {R['v1'][i]:.3f} | {R['v2'][i]:.3f} |")
    p("\n## 5. If the 0.85 rule is wrong (constant multiplied by the factor; mean error in nm)\n")
    for tag, lab in (("dev", "6 development recipes"), ("test", "27 test recipes")):
        s = X[tag]; p(f"**{lab}**\n\n| factor | " + " | ".join(f"{o:.2f}" for o in s["off"]) + " |\n|---|" + "---:|" * len(s["off"]))
        for k, nm in (("rule", "log rule"), ("v1", "version 1"), ("v2", "version 2")): p(f"| {nm} | " + " | ".join(_fmt(v) for v in s[k]) + " |")
        p()
    p("## 6. Run-to-run spread (10 test recipes, three runs)\n")
    p("| mean of the 10 | original | seed 3000 | seed 4000 |\n|---|---:|---:|---:|")
    for k, lab in (("log", "log rule"), ("v1", "version 1"), ("v2", "version 2")): p(f"| {lab} | " + " | ".join(_fmt(v) for v in Sp["means"][k]) + " |")
    p(f"\nFor one recipe the error of version 1 varies between runs with a standard deviation of {Sp['v1_sd_rms']:.2f} nm (root mean square over the {len(Sp['names'])} recipes; median {Sp['v1_sd_median']:.2f}); two runs differ by {Sp['v1_pair_diff_rms']:.2f} nm (root mean square over {3 * len(Sp['names'])} pairs; median {Sp['v1_pair_diff_median']:.2f}). "
      f"Version 1 beats the log rule in {Sp['v1_beats_log']} of {Sp['runs']} runs, version 2 in {Sp['v2_beats_log']}. S17 is never helped: {Sp['s17_never_helped']}.\n")
    return "\n".join(L), dict(main=M, time=T, finding=F, replay=R, stress=X, spread=Sp)
