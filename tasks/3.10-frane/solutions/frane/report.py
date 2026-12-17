"""Every reported number, computed from the saved results in results/ (no scans, no network, no 1.7 GB data).

`numbers()` returns one nested dict; `tables()` turns it into markdown. `reproduce.py` writes both and checks them
against the values saved by the original runs.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

import stats_utils as su

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
N_LINES = 1024
ABRUPT = (2, 3, 4)                    # fracture, double tip, debris. Class 1 (blunting) is gradual by nature.
CLASS_NAMES = {1: "blunting", 2: "fracture", 3: "double tip", 4: "debris"}
PUBLIC_ENTRIES = {                    # self-reported by their authors, same 2-in-40 rule, not rerun by us
    "uegn/hackathon-project": dict(valid=33, early=1, missed=6, mean=112.7, median=2.5, macro_f1=0.78, radius_nm=11.6,
                                   url="https://github.com/uegn/hackathon-project"),
    "AIxiaolong275, detector v6": dict(valid=26, early=2, missed=12, mean=200.25, median=168.5, macro_f1=0.61, radius_nm=6.0,
                                       url="https://github.com/AIxiaolong275/mic-hackathon-3-310-spm-tip-degradation"),
}
# Cells of the robustness table (ROBUSTNESS_PLAN.md): label shown in the table
CLEAN_CELLS = [("C0", "clean, nothing changed"), ("C1_0.5nm", "one glitch line, 0.5 nm"), ("C1_1nm", "one glitch line, 1 nm"),
               ("C1_2nm", "one glitch line, 2 nm"), ("C1_5nm", "one glitch line, 5 nm"),
               ("C2_zramp", "slow height drift (0.02 nm/line)"), ("C2_latdrift", "slow sideways drift (0.15 px/line)"),
               ("D_rough", "rough textures (our generator)"), ("B_clean", "flat surface, no damage")]


def load(name):
    return json.loads((RES / name).read_text())


def delay_stats(rows, trig_key=None):
    """rows: dicts with outcome and latency. Returns counts and mean/median with bootstrap intervals."""
    lat = np.array([r["latency_lines"] for r in rows], float)
    out = [r["outcome"] for r in rows]
    mean, mlo, mhi = su.bootstrap_ci(lat, np.mean)
    med, dlo, dhi = su.bootstrap_ci(lat, np.median)
    return dict(n=len(rows), valid=out.count("valid"), early=out.count("premature") + out.count("early"), missed=out.count("missed"),
                mean=mean, mean_ci=[mlo, mhi], median=med, median_ci=[dlo, dhi],
                valid_within_5=int(sum(1 for r in rows if r["outcome"] == "valid" and r["latency_lines"] <= 5)))


def rate(k, n):
    lo, hi = su.clopper_pearson(k, n)
    return dict(k=int(k), n=int(n), rate=k / n if n else None, ci=[lo, hi], upper95=su.clopper_pearson_upper(k, n))


def final_block(rule):
    """Validation and training numbers at one threshold, recomputed from the per-scan rows."""
    S = load("final_scores.json")
    res = {}
    for split in ("val", "train"):
        block = S[f"{split}_{rule}"]
        rows = block["per_scan"]
        dam = [r for r in rows if r["degradation_class"] > 0]
        clean = [r for r in rows if r["degradation_class"] == 0]
        d = delay_stats(dam)
        d["clean_alarms"] = rate(sum(r["predicted_onset"] >= 0 for r in clean), len(clean))
        d["tau"] = block["tau"]
        d["macro_f1_saved"] = block["summary"]["macro_f1"]
        d["radius_rmse_saved"] = block["summary"]["radius_rmse_nm_classes_1_2"]["mean"]
        d["saved_bootstrap"] = block["summary"]["bootstrap_ci95"]
        d["by_class"] = {CLASS_NAMES[c]: dict(n=len(x), mean=float(np.mean([r["latency_lines"] for r in x])),
                                              median=float(np.median([r["latency_lines"] for r in x])),
                                              valid=sum(r["outcome"] == "valid" for r in x))
                         for c in CLASS_NAMES for x in [[r for r in dam if r["degradation_class"] == c]]}
        res[split] = d
    return res


def by_source():
    """Clean alarms and catches per scan source on the 40 public clean scans and the damaged scans (official threshold)."""
    S = load("final_scores.json")
    out = {}
    for rule in ("official", "strict"):
        rows = S[f"val_{rule}"]["per_scan"] + S[f"train_{rule}"]["per_scan"]
        o = {}
        for src in ("analytic", "SimuScan", "afMLevel"):
            clean = [r for r in rows if r["degradation_class"] == 0 and r["source"] == src]
            dam = [r for r in rows if r["degradation_class"] > 0 and r["source"] == src]
            o[src] = dict(clean_n=len(clean), clean_alarms=sum(r["predicted_onset"] >= 0 for r in clean), damaged_n=len(dam),
                          caught=sum(r["outcome"] == "valid" for r in dam))
        out[rule] = o
    return out


def val_parts():
    """Validation scans 0-19 (used in older repo work) against 20-49."""
    rows = load("final_scores.json")["val_official"]["per_scan"]
    res = {}
    for name, sel in (("first20", lambda i: i < 20), ("last30", lambda i: i >= 20)):
        part = [r for r in rows if sel(int(r["scan_id"].split("_")[-1]))]
        dam = [r for r in part if r["degradation_class"] > 0]
        clean = [r for r in part if r["degradation_class"] == 0]
        res[name] = dict(damaged=len(dam), caught=sum(r["outcome"] == "valid" for r in dam), clean=len(clean),
                         clean_alarms=sum(r["predicted_onset"] >= 0 for r in clean),
                         median=float(np.median([r["latency_lines"] for r in dam])))
    return res


def baseline_block():
    B = load("baseline.json")
    s = B["summary"]
    ours = final_block("official")["val"]
    paired = B["paired_delays"]
    return dict(valid=s["trigger_outcomes_degraded"]["valid"], early=s["trigger_outcomes_degraded"]["premature"],
                missed=s["trigger_outcomes_degraded"]["missed"], mean=s["latency_lines"]["mean"], median=s["latency_lines"]["median"],
                macro_f1=s["macro_f1"], clean_alarms=round(s["false_alarm_rate_clean"] * 10), tau=s["tau"],
                paired_mean_diff=paired["diff"]["mean"], paired_ci=paired["diff"]["ci"],
                fisher_p_vs_baseline=su.fisher_two_sided(ours["valid"], 40, s["trigger_outcomes_degraded"]["valid"], 40),
                fisher_p_vs_uegn=su.fisher_two_sided(ours["valid"], 40, PUBLIC_ENTRIES["uegn/hackathon-project"]["valid"], 40),
                fisher_p_vs_aixiaolong=su.fisher_two_sided(ours["valid"], 40, PUBLIC_ENTRIES["AIxiaolong275, detector v6"]["valid"], 40))


def robustness():
    """The table made after the final result (new simulated scans and training scans only)."""
    path = RES / "robustness_records.json"
    if not path.exists():
        return None
    R = json.loads(path.read_text())
    recs = R["records"]
    out = {"tau": R["tau"], "seed0": R["seed0"], "damaged": {}, "clean": {}}
    for tau_name in ("official", "strict"):
        key = f"trig_{tau_name}"
        out["damaged"][tau_name] = {}
        for cell in ("A0", "A10", "A50"):
            rows = [r for r in recs if r["cell"] == cell]
            lat = []
            for r in rows:
                t, onset = r[key], r["onset"]
                if t < 0:
                    lat.append(dict(cls=r["cls"], latency_lines=N_LINES - onset, outcome="missed"))
                elif t < onset:
                    lat.append(dict(cls=r["cls"], latency_lines=N_LINES - onset, outcome="early"))
                else:
                    lat.append(dict(cls=r["cls"], latency_lines=t - onset, outcome="valid"))
            out["damaged"][tau_name][cell] = dict(all=delay_stats(lat), abrupt=delay_stats([x for x in lat if x["cls"] in ABRUPT]),
                                                  blunting=delay_stats([x for x in lat if x["cls"] == 1]),
                                                  by_class={CLASS_NAMES[c]: delay_stats([x for x in lat if x["cls"] == c]) for c in CLASS_NAMES})
        flat = [r for r in recs if r["cell"] == "B_damaged"]
        out["damaged"][tau_name]["B_damaged"] = dict(n=len(flat), alarm_after_onset=sum(r[key] >= r["onset"] for r in flat),
                                                     alarm_before_onset=sum(0 <= r[key] < r["onset"] for r in flat))
        out["clean"][tau_name] = {}
        for cell, label in CLEAN_CELLS + [("E_none", "public training clean scans (30)"), ("E_glitch2nm", "public training clean, 2 nm glitch (30)")]:
            rows = [r for r in recs if r["cell"] == cell]
            out["clean"][tau_name][cell] = dict(label=label, **rate(sum(r[key] >= 0 for r in rows), len(rows)))
    return out


def numbers():
    N = dict(official=final_block("official"), strict=final_block("strict"), by_source=by_source(), val_parts=val_parts(),
             baseline=baseline_block(), public_entries=PUBLIC_ENTRIES, calibration=load("calibration.json"), gate2=load("gate2.json"),
             robustness=robustness())
    return N


def pct(x):
    return f"{100 * x:.1f}\\%".replace("\\%", " %")


def fmt_ci(v, ci, d=1):
    return f"{v:.{d}f} [{ci[0]:.{d}f}, {ci[1]:.{d}f}]"


def tables(N):
    """Markdown tables, the same numbers as the paper."""
    o, b = N["official"]["val"], N["baseline"]
    t = ["## Table 1. Final result: 50 public validation scans, simulated damage, scored once\n",
         "| | Caught / early / missed (of 40) | Mean delay, lines | Median delay | Clean alarms (of 10) |", "|---|---:|---:|---:|---:|",
         f"| Ours, organisers' rule (tau {o['tau']:.4f}) | {o['valid']} / {o['early']} / {o['missed']} | {fmt_ci(o['mean'], o['mean_ci'])} | {fmt_ci(o['median'], o['median_ci'])} | {o['clean_alarms']['k']} |",
         f"| Ours, strict limit (tau {N['strict']['val']['tau']:.4f}) | {N['strict']['val']['valid']} / {N['strict']['val']['early']} / {N['strict']['val']['missed']} | {fmt_ci(N['strict']['val']['mean'], N['strict']['val']['mean_ci'])} | {fmt_ci(N['strict']['val']['median'], N['strict']['val']['median_ci'])} | {N['strict']['val']['clean_alarms']['k']} |",
         f"| Organisers' baseline (their scorer, same scans) | {b['valid']} / {b['early']} / {b['missed']} | {b['mean']:.1f} | {b['median']:.1f} | {b['clean_alarms']} |"]
    for name, e in PUBLIC_ENTRIES.items():
        t.append(f"| {name} (self-reported, not rerun) | {e['valid']} / {e['early']} / {e['missed']} | {e['mean']} | {e['median']} | n/a |")
    t += ["", f"Paired difference in mean delay against the baseline: {b['paired_mean_diff']:.1f} lines [{b['paired_ci'][0]:.1f}, {b['paired_ci'][1]:.1f}].",
          f"Fisher exact, 35 vs 33 of 40 (uegn): p = {b['fisher_p_vs_uegn']:.2f}. vs 26 of 40 (AIxiaolong275): p = {b['fisher_p_vs_aixiaolong']:.3f}. vs baseline 16 of 40: p = {b['fisher_p_vs_baseline']:.1e}.", ""]
    s = N["by_source"]["official"]
    t += ["## Table 2. Where the alarms and misses are (official threshold)\n", "| Source | Clean scans with alarm (40 public clean scans) | Damaged scans caught (validation and training, 160 damaged) |", "|---|---:|---:|"]
    for src in ("analytic", "SimuScan", "afMLevel"):
        t.append(f"| {src} | {s[src]['clean_alarms']} of {s[src]['clean_n']} | {s[src]['caught']} of {s[src]['damaged_n']} |")
    vp = N["val_parts"]
    t += ["", f"Validation scans 0-19 (used in older repo work): {vp['first20']['caught']} of {vp['first20']['damaged']} caught, {vp['first20']['clean_alarms']} of {vp['first20']['clean']} clean alarms. Scans 20-49: {vp['last30']['caught']} of {vp['last30']['damaged']} caught, {vp['last30']['clean_alarms']} of {vp['last30']['clean']}.", ""]
    R = N["robustness"]
    if R:
        t += ["## Table 3. Robustness, made after the final result (new simulated scans and training scans only, detector frozen)\n",
              "### Damaged scans: how fast the onset is (the same 160 scans in each row)\n",
              "| Threshold | Onset spread over | Scans | Caught / early / missed | Mean delay | Median delay | Alarm within 5 lines |", "|---|---|---|---:|---:|---:|---:|"]
        for tau_name in ("official", "strict"):
            for cell, lab in (("A0", "1 line (as the simulator)"), ("A10", "10 lines"), ("A50", "50 lines")):
                for sub, nm in (("abrupt", "120 abrupt types"), ("all", "all 160")):
                    d = R["damaged"][tau_name][cell][sub]
                    t.append(f"| {tau_name} | {lab} | {nm} | {d['valid']} / {d['early']} / {d['missed']} | {fmt_ci(d['mean'], d['mean_ci'])} | {fmt_ci(d['median'], d['median_ci'], 1)} | {d['valid_within_5']} |")
        bd = R["damaged"]["official"]["B_damaged"]
        t += ["", f"Damaged flat surface (120 scans, official threshold): alarm after the onset in {bd['alarm_after_onset']}, before it in {bd['alarm_before_onset']}.", "",
              "### Clean scans: alarms\n", "| Change | Scans | Official: alarms [95 % interval] | Strict: alarms [95 % interval] |", "|---|---:|---:|---:|"]
        for cell, _ in CLEAN_CELLS + [("E_none", ""), ("E_glitch2nm", "")]:
            a, c = R["clean"]["official"][cell], R["clean"]["strict"][cell]
            t.append(f"| {a['label']} | {a['n']} | {a['k']} ({pct(a['rate'])}) [{pct(a['ci'][0])}, {pct(a['ci'][1])}] | {c['k']} ({pct(c['rate'])}) [{pct(c['ci'][0])}, {pct(c['ci'][1])}] |")
    return "\n".join(t) + "\n"
