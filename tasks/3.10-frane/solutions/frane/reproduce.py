"""One command rebuilds every reported number and figure from the saved results in results/ (no scans, no 1.7 GB data).

    python3 reproduce.py     # writes out/numbers.json, out/tables.md, out/figures/*.pdf|png and prints the checks
                             # (our recomputation against the values the original runs saved); exit code 1 on any mismatch

Needs numpy, scipy and matplotlib only (no torch). Takes a few seconds.
It does NOT rerun the validation scoring: that was done once, after the freeze, and must not be repeated.
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

import figures
import report

HERE = Path(__file__).resolve().parent


def checks(N):
    """(description, ok) pairs: our recomputation against what the original runs wrote down."""
    o, s, b = N["official"]["val"], N["strict"]["val"], N["baseline"]
    sv = o["saved_bootstrap"]
    out = [
        ("validation: caught / early / missed = 35 / 2 / 3", (o["valid"], o["early"], o["missed"]) == (35, 2, 3)),
        ("validation: mean delay 74.45, median 3 (official rule)", abs(o["mean"] - 74.45) < 1e-9 and o["median"] == 3),
        ("validation: bootstrap interval equals the saved one (mean)", np.allclose(o["mean_ci"], sv["latency_mean"][1:], atol=1e-9)),
        ("validation: bootstrap interval equals the saved one (median)", np.allclose(o["median_ci"], sv["latency_median"][1:], atol=1e-9)),
        ("validation: 1 of 10 clean scans alarmed (official and strict)", o["clean_alarms"]["k"] == 1 and s["clean_alarms"]["k"] == 1),
        ("validation: strict limit mean 72.925", abs(s["mean"] - 72.925) < 1e-9),
        ("baseline: 16 / 1 / 23, mean 283.175, median 184", (b["valid"], b["early"], b["missed"], b["mean"], b["median"]) == (16, 1, 23, 283.175, 184.0)),
        ("paired difference to the baseline: -208.7 [-282.0, -142.1]", abs(b["paired_mean_diff"] + 208.725) < 1e-6),
        ("Fisher p, 35 vs 33 of 40 = 0.76", round(b["fisher_p_vs_uegn"], 2) == 0.76),
        ("public clean scans: 2 alarms of 40 (official), 3 of 40 (strict)",
         sum(v["clean_alarms"] for v in N["by_source"]["official"].values()) == 2 and sum(v["clean_alarms"] for v in N["by_source"]["strict"].values()) == 3),
        ("both official alarms on outside images: analytic 0 of 34, outside 2 of 6",
         N["by_source"]["official"]["analytic"]["clean_alarms"] == 0 and N["by_source"]["official"]["analytic"]["clean_n"] == 34
         and sum(N["by_source"]["official"][k]["clean_alarms"] for k in ("SimuScan", "afMLevel")) == 2
         and sum(N["by_source"]["official"][k]["clean_n"] for k in ("SimuScan", "afMLevel")) == 6),
        ("training scans with real DNA images (afMLevel): 3 of 8 caught",
         sum(1 for r in json.loads((report.RES / "final_scores.json").read_text())["train_official"]["per_scan"]
             if r["source"] == "afMLevel" and r["degradation_class"] > 0 and r["outcome"] == "valid") == 3),
        ("validation scans 0-19: 11 of 14 caught; 20-49: 24 of 26", (N["val_parts"]["first20"]["caught"], N["val_parts"]["last30"]["caught"]) == (11, 24)),
        ("calibration: 38 of 1,000 clean simulated scans, upper limit 4.95 %", N["calibration"]["overall_1000"]["k"] == 38 and abs(N["calibration"]["overall_1000"]["upper95"] - 0.0495) < 1e-4),
        ("gate: version 2 mean delay 65.1 against 147.7 lines on 320 new damaged scans", abs(N["gate2"]["mean_v2"][0] - 65.1) < .1 and abs(N["gate2"]["mean_v1"][0] - 147.7) < .1),
    ]
    R = N["robustness"]
    if R:
        a0 = R["damaged"]["official"]["A0"]["abrupt"]
        out += [("robustness: 120 abrupt-type scans at 1-line onset, median delay 3", a0["median"] == 3 and a0["n"] == 120),
                ("robustness: every cell has at least 100 scans (except the 30 public clean scans)",
                 all(v["n"] >= 100 for k, v in R["clean"]["official"].items() if not k.startswith("E_")) and R["damaged"]["official"]["A0"]["all"]["n"] >= 100),
                ("robustness: tau values equal the frozen ones", R["tau"] == {"official": 0.5036087936832458, "strict": 0.4376822103164105}),
                ("robustness: the 30 public training clean scans alarm 1 (official) and 2 (strict) times, as in the final run's saved results",
                 (R["clean"]["official"]["E_none"]["k"], R["clean"]["strict"]["E_none"]["k"]) == (N["official"]["train"]["clean_alarms"]["k"], N["strict"]["train"]["clean_alarms"]["k"]) == (1, 2))]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(HERE / "out"))
    a = ap.parse_args(argv)
    N = report.numbers()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "numbers.json").write_text(json.dumps(N, indent=1, default=float) + "\n")
    (out / "tables.md").write_text(report.tables(N))
    made = figures.save_all(N, out / "figures")
    results = checks(N)
    for text, ok in results:
        print(("ok    " if ok else "FAIL  ") + text)
    print(f"wrote {out}/numbers.json, tables.md, figures/ ({', '.join(made)})")
    bad = [t for t, ok in results if not ok]
    if bad:
        print(f"{len(bad)} check(s) failed")
        return 1
    print("all numbers reproduced from the saved results")
    return 0


if __name__ == "__main__":
    sys.exit(main())
