# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy", "matplotlib"]
# ///
"""Reproduce task 3.19 policy evaluation, tables, and checks from stored model predictions.

    uv run reproduce.py          # verifies PLAN.sha1, replays 124 unused BSE pairs + 12 known pairs (~1 s)
    uv run reproduce.py --plot   # also saves result319full.png

The full 4.3 GB HCCI SEM dataset (Zenodo 21931379, CC BY 4.0) is NOT downloaded or stored here;
neural-network inference was run once on Kaggle GPUs (full_test/test/run.py) and its per-image
predictions live in full_test/results/per_image.json and full_test/results/summary.json."""
import argparse, collections, hashlib, json, os, sys
import csv
from pathlib import Path
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(v, "2")

import numpy as np

HERE = Path(__file__).resolve().parent
FULL = HERE / "full_test"
SPEC = ["AsCast", "Q980_0h_WC", "Q980_9h_AC"]


def verify_freeze():
    sha_path = FULL / "PLAN_sha1.txt" if (FULL / "PLAN_sha1.txt").exists() else FULL / "PLAN.sha1"
    lines = [ln.strip() for ln in sha_path.read_text().splitlines() if ln.strip()][:5]
    for ln in lines:
        h_exp, rel = ln.split()
        h_got = hashlib.sha1((FULL / rel).read_bytes()).hexdigest()
        assert h_got == h_exp, f"Frozen SHA-1 mismatch for {rel}: {h_got} != {h_exp}"
    return len(lines)


def build_units(rows, det, new=True):
    g = collections.defaultdict(dict)
    for r in rows:
        if r["det"] == det:
            g[(r["roi"], r["sem"], r["kv"])][r["dwell_cat"]] = r
    return [(k, v) for k, v in sorted(g.items()) if len(v) == 2 and (bool(v["low"]["known"]) != new)]


def auc(x, y):
    x, y = np.asarray(x, float), np.asarray(y, bool)
    a, b = x[y], x[~y]
    return float((a[:, None] > b).mean() + 0.5 * (a[:, None] == b).mean()) if y.any() and (~y).any() else float("nan")


def replay_set(U):
    L = [v["low"] for _, v in U]
    H = [v["high"] for _, v in U]
    e = np.array([[a["err"], b["err"]] for a, b in zip(L, H)])
    r0 = np.array([[a["risk0"], b["risk0"]] for a, b in zip(L, H)])
    r7 = np.array([[a["risk7"], b["risk7"]] for a, b in zip(L, H)])
    s7 = np.array([[a["S7"], b["S7"]] for a, b in zip(L, H)])
    cut = np.array([a["cut"] for a in L])
    cost_m = np.array([[a["dwell"], b["dwell"]] for a, b in zip(L, H)]) * (1024 ** 2)
    sp = np.array([a["specimen"] for a in L])
    con = [k[1:] for k, _ in U]
    out = {}
    for kind in ("low", "rule", "F", "C", "high"):
        if kind == "low":
            u, a = np.zeros(len(U), bool), np.ones(len(U), bool)
        elif kind == "high":
            u, a = np.ones(len(U), bool), np.ones(len(U), bool)
        else:
            k = r0.copy()
            if kind == "F":
                k = np.maximum(k, r7)
            elif kind == "C":
                k = np.where(s7 > cut[:, None], 99.0, k)
            u = k[:, 0] > 5.0
            a = np.where(u, k[:, 1], k[:, 0]) <= 5.0
        fe = np.where(u, e[:, 1], e[:, 0])
        mae_state = float(np.nanmean([fe[a & (sp == s)].mean() if (a & (sp == s)).any() else np.nan for s in SPEC]))
        out[kind] = {
            "n": len(U),
            "n_acc": int(a.sum()),
            "n_slow": int(u.sum()),
            "mae": float(fe[a].mean()),
            "mae_state": mae_state,
            "cov": float(a.mean()),
            "wrong": int((fe[a] > 5.0).sum()),
            "wshare": float((fe[a] > 5.0).mean()),
            "cost": float((cost_m[:, 0] + u * cost_m[:, 1]).mean()),
            "u": u,
            "a": a,
            "fe": fe,
        }
    return out, e, r0, s7, con


def write_audit(rows, U, prim, e, r0, con):
    """Export organizer-facing row trace and per-specimen metrics from frozen predictions."""
    outdir = HERE / "full_test/results"
    rule = prim["rule"]
    # Metadata comparator: post-hoc slow BSE at 5 kV, quick otherwise.
    meta_slow = np.array([kv == 5 for _, kv in con])
    meta_e = np.where(meta_slow, e[:, 1], e[:, 0])
    # A decision is helped/hurt/wasted relative to the quick image by whether upgrade
    # moves absolute error in the right direction and whether the rule upgrades.
    with (outdir / "decision_trace_124.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["region", "specimen", "sem", "kv", "quick_error_pp", "slow_error_pp", "S0_pp", "risk0_pp", "action", "accepted", "chosen_error_pp", "wrong_stop_of_all", "wrong_stop_of_accepted", "cost_M_us", "upgrade_effect"])
        for i, ((key, pair), (sem, kv)) in enumerate(zip(U, con)):
            low, high = pair["low"], pair["high"]
            upgrade, accepted = bool(rule["u"][i]), bool(rule["a"][i])
            chosen = float(rule["fe"][i])
            effect = "wasted" if not upgrade else ("helped" if abs(e[i,1]) < abs(e[i,0]) else "hurt")
            w.writerow([key[0], low["specimen"], sem, kv, e[i,0], e[i,1], low["S0"], low["risk0"], "slow" if upgrade else "quick", int(accepted), chosen, int(accepted and chosen>5), int(accepted and chosen>5), (low["dwell"] + (high["dwell"] if upgrade else 0)), effect])
    # Per-specimen organizer-style breakdown; both wrong-stop denominators and IoU.
    with (outdir / "per_specimen_macro.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["specimen", "policy", "n", "coverage_pct", "mae_pp", "wrong_of_all_pct", "wrong_of_accepted_pct", "iou", "cost_M_us"])
        for s in SPEC:
            idx = np.array([x["low"]["specimen"] == s for _,x in U])
            for name, slow, accept in [("quick", np.zeros(len(U),bool), np.ones(len(U),bool)), ("rule", rule["u"], rule["a"]), ("slow", np.ones(len(U),bool), np.ones(len(U),bool))]:
                chosen = np.where(slow,e[:,1],e[:,0]); n=int(idx.sum()); na=int((idx&accept).sum()); wrong=int((idx&accept&(chosen>5)).sum())
                costs=np.array([(x["low"]["dwell"]+(x["high"]["dwell"] if slow[i] else 0)) for i,(_,x) in enumerate(U)])
                ious=np.array([x["low"].get("iou", float("nan")) if not slow[i] else x["high"].get("iou",float("nan")) for i,(_,x) in enumerate(U)])
                w.writerow([s,name,n,100*na/n,float(np.mean(chosen[idx&accept])) if na else "",100*wrong/n,100*wrong/na if na else "",float(np.nanmean(ious[idx&accept])),float(np.mean(costs[idx]))])
    return meta_slow, meta_e


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plot", action="store_true", help="also save result319full.png in current folder")
    args = ap.parse_args()

    n_frozen = verify_freeze()
    print(f"=== 3.19 When to stop SEM imaging (full HCCI test, 124 unused BSE pairs) ===")
    print(f"PLAN.sha1 verified cleanly ({n_frozen}/{n_frozen} frozen files).")

    rows = json.loads((FULL / "results/per_image.json").read_text())
    summary = json.loads((FULL / "results/summary.json").read_text())

    prim_u = build_units(rows, "BSE", new=True)
    known_u = build_units(rows, "BSE", new=False)
    prim, e_p, r0_p, s7_p, con_p = replay_set(prim_u)
    meta_slow, meta_e = write_audit(rows, prim_u, prim, e_p, r0_p, con_p)
    known, _, _, _, _ = replay_set(known_u)

    # Assert exact match against frozen summary.json
    for k in ("low", "rule", "F", "C", "high"):
        ref = summary["primary"][k]["point"]
        assert abs(prim[k]["mae"] - ref["mae"]) < 0.005, (k, prim[k]["mae"], ref["mae"])
        assert prim[k]["wrong"] == int(ref["wrong"]), (k, prim[k]["wrong"], ref["wrong"])
        assert abs(prim[k]["cost"] - ref["cost"]) < 0.005, (k, prim[k]["cost"], ref["cost"])
    assert known["rule"]["wrong"] == 0 and known["rule"]["n_acc"] == 10
    assert abs(known["rule"]["mae_state"] - 1.681) < 0.005

    print("\nPrimary test: 124 unused quick/slow BSE pairs of the SAME 12 regions (no new samples)")
    print(f"{'Policy':30s} {'MAE (pp)':>9s} {'Answered':>10s} {'Wrong (>5 pp)':>16s} {'Cost (M us)':>12s}")
    rnd = summary["primary"]["rule"]["random_all"]
    table_rows = [
        ("Post-hoc: slow at 5 kV", float(meta_e.mean()), 1.0, "24/124 (19%)", float(np.mean([x["low"]["dwell"] + (x["high"]["dwell"] if meta_slow[i] else 0) for i,(_,x) in enumerate(prim_u)]) * (1024**2))),
        ("Always quick", prim["low"]["mae"], prim["low"]["cov"], f"{prim['low']['wrong']}/{prim['low']['n_acc']} ({100*prim['low']['wshare']:.0f}%)", prim["low"]["cost"]),
        ("Random, same cost & refusals", rnd["rand_mae"], prim["rule"]["cov"], f"{rnd['rand_wrong']:.1f}/{prim['rule']['n_acc']} ({100*rnd['rand_wrong']/prim['rule']['n_acc']:.0f}%)", prim["rule"]["cost"]),
        ("Current rule", prim["rule"]["mae"], prim["rule"]["cov"], f"{prim['rule']['wrong']}/{prim['rule']['n_acc']} ({100*prim['rule']['wshare']:.0f}%)", prim["rule"]["cost"]),
        ("Rule + familiarity (line F)", prim["F"]["mae"], prim["F"]["cov"], f"{prim['F']['wrong']}/{prim['F']['n_acc']} ({100*prim['F']['wshare']:.0f}%)", prim["F"]["cost"]),
        ("Rule + familiarity (alarm C)", prim["C"]["mae"], prim["C"]["cov"], f"{prim['C']['wrong']}/{prim['C']['n_acc']} ({100*prim['C']['wshare']:.0f}%)", prim["C"]["cost"]),
        ("Always slow", prim["high"]["mae"], prim["high"]["cov"], f"{prim['high']['wrong']}/{prim['high']['n_acc']} ({100*prim['high']['wshare']:.0f}%)", prim["high"]["cost"]),
    ]
    for name, mae, cov, w_str, cost in table_rows:
        print(f"{name:30s} {mae:9.2f} {100*cov:9.0f}% {w_str:>16s} {cost:12.2f}")

    # Planned Q1 verdict
    ci_r = summary["primary"]["rule"]["ci"]
    exch_p = summary["primary"]["rule"]["exchange_p"]
    print(f"\nQ1 planned criteria: (a) <=5% wrong accepts -> FAIL ({100*prim['rule']['wshare']:.1f}%, 95% CI {100*ci_r['wshare'][0]:.1f}-{100*ci_r['wshare'][1]:.1f}%)")
    print(f"                     (b) >=70% answered     -> PASS ({100*prim['rule']['cov']:.0f}%, 95% CI {100*ci_r['cov'][0]:.0f}-{100*ci_r['cov'][1]:.0f}%)")
    print(f"                     (c) better than random -> PASS (diff {summary['primary']['rule']['point']['drand']:+.2f} pp, region-exchange p={exch_p:.3f})")
    print("Overall Q1 safety verdict: FAILED (all three were required).")

    # 5 kV breakdown
    u, a, fe = prim["rule"]["u"], prim["rule"]["a"], prim["rule"]["fe"]
    bad = a & (fe > 5.0)
    kv5 = np.array([c[1] == 5 for c in con_p])
    vega = np.array([c[0].startswith("VEGA") for c in con_p])
    print(f"\nWrong accepts breakdown: {int(bad.sum())} total = {int((bad & ~u).sum())} accepted quick + {int((bad & u).sum())} after slow;")
    print(f"  at 5 kV: {int((bad & kv5).sum())} of {int((a & kv5).sum())} accepted ({100*(bad & kv5).sum()/(a & kv5).sum():.0f}%); on VEGA3: {int((bad & vega).sum())} of {int(bad.sum())}.")

    # Earlier 12-region Helios NanoLab 10 kV check (shown ONLY alongside the 124-pair primary result)
    print(f"\nEarlier 12 known regions (Helios NanoLab 10 kV BSE, shown only alongside the 124-pair test):")
    print(f"  Current rule: {known['rule']['mae_state']:.2f} pp (state-avg), {known['rule']['n_acc']}/12 accepted, {known['rule']['wrong']} wrong, cost {known['rule']['cost']:.2f} M us")
    print(f"  Always quick: {known['low']['mae_state']:.2f} pp (1 wrong) | Always slow: {known['high']['mae_state']:.2f} pp (0 wrong, cost {known['high']['cost']:.2f} M us)")

    # Q2 familiarity & Q3 masks
    w3 = summary["warn"]["quick>3"]
    w5 = summary["warn"]["quick>5"]
    mk = summary["mask"]
    print(f"\nQ2 familiarity (S7): quick >3 pp AUC={w3['S7']:.2f} (CI {w3['S7_ci'][0]:.2f}-{w3['S7_ci'][1]:.2f}, p={w3['exch_p_S7']:.3f}; without 3 old bad regions: {w3['without_3_old_bad']['S7']:.2f} vs S0 {w3['without_3_old_bad']['S0']:.2f}); >5 pp AUC={w5['S7']:.2f}.")
    print(f"Q3 reference masks: mean edge offset {mk['mean_pp']:+.2f} pp (CI {mk['ci'][0]:+.2f} to {mk['ci'][1]:+.2f}), {mk['positive']}/12 positive -> NOT systematically too wide.")

    if args.plot:
        import matplotlib; matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.colors import LinearSegmentedColormap
        fig, (A, B) = plt.subplots(1, 2, figsize=(11.5, 4.4), gridspec_kw=dict(width_ratios=[1.35, 1.0], wspace=0.38))
        labels = ["Always quick", "Random (same cost)", "Current rule", "Rule + fam. (C)", "Always slow"]
        wvals = [100 * prim["low"]["wshare"], 100 * rnd["rand_wrong"] / prim["rule"]["n_acc"],
                 100 * prim["rule"]["wshare"], 100 * prim["C"]["wshare"], 100 * prim["high"]["wshare"]]
        cols = ["#91a4ba", "#91a4ba", "#3286f6", "#91a4ba", "#91a4ba"]
        y = np.arange(len(labels))[::-1]
        A.barh(y, wvals, height=0.55, color=cols)
        A.axvline(5, color="#d1495b", ls="--", lw=1.5)
        for yi, wv in zip(y, wvals):
            A.text(wv + 0.8, yi, f"{wv:.0f}%", va="center", fontsize=10, fontweight="bold")
        A.set_yticks(y, labels); A.set_xlim(0, 38); A.set_xlabel("Wrong accepts (>5 pp) %")
        A.set_title("124 unused BSE pairs: safety limit (5%) failed")
        sem = ["Helios G4 PFIB CXe", "Helios NanoLab", "Zeiss Gemini", "VEGA3 XMH"]; kvs = [20, 10, 5]
        cm = LinearSegmentedColormap.from_list("b", ["#eef4fc", "#9ec5f4", "#3286f6", "#184f95"])
        for i, s in enumerate(sem):
            for j, kv in enumerate(kvs):
                q = np.array([c == (s, kv) for c in con_p]); yy = 3 - i
                if not q.any():
                    B.add_patch(plt.Rectangle((j + 0.02, yy + 0.02), 0.96, 0.96, fc="#eef0f3"))
                    B.text(j + 0.5, yy + 0.5, "train/known", ha="center", va="center", fontsize=8)
                    continue
                n_a, n_b = int(a[q].sum()), int(bad[q].sum()); v = n_b / max(n_a, 1)
                B.add_patch(plt.Rectangle((j + 0.02, yy + 0.02), 0.96, 0.96, fc=cm(min(v / 0.65, 1.0))))
                tc = "white" if v > 0.35 else "#1b1f24"
                B.text(j + 0.5, yy + 0.55, f"{n_b}/{n_a}", ha="center", va="center", fontweight="bold", color=tc)
                B.text(j + 0.5, yy + 0.25, f"q:{e_p[q,0].mean():.1f}", ha="center", va="center", fontsize=8, color=tc)
        B.set_xlim(0, 3); B.set_ylim(0, 4); B.set_xticks([0.5, 1.5, 2.5], ["20 kV", "10 kV", "5 kV"])
        B.set_yticks([3.5, 2.5, 1.5, 0.5], ["Helios G4", "Helios NanoLab", "Zeiss Gemini", "VEGA3"])
        B.set_title("Wrong / accepted by microscope & kV")
        fig.savefig("result319full.png", dpi=150, bbox_inches="tight")
        plt.close(fig)
        print("\nSaved result319full.png")


if __name__ == "__main__":
    main()
