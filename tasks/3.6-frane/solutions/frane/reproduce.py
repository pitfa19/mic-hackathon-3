"""One entry command: rebuild every table and figure of task 3.6 from the small saved files in data/. No simulator, no organiser data.

    python3 reproduce.py                    # about 30 s: tables, length, dose, figures, hash check, two re-estimates from saved measurements
    python3 reproduce.py --recompute-all    # also re-estimates all 25 public-replay specimens (both versions) from the saved measurements, about 3 minutes
    python3 reproduce.py --out results      # where to write (default: results/)

Needs numpy, scipy, matplotlib (see requirements.txt). SIMULATION ONLY. What is rebuilt and what is only stored:
- rebuilt here: the tables and figures (from the frozen scorer outputs, the saved measurements and estimates), the length tables, the dose per
  specimen, and the estimate itself for specimens you choose (the frozen posterior run again on the saved measurements: identical numbers).
- stored, not rebuilt: the images and the fits (need the simulator, `run_live.py`), and the organiser's scorer output for the 25 public-replay
  specimens (needs the organiser's recipes). The 6 failed-first-version and tuning details are in plans/.
"""
import argparse
import csv
import hashlib
import json
import os
import pathlib
import sys
import time

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(v, "2")
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402
from tem36 import DATA, dose, figs, length, recipes, saved, tables, verify_frozen  # noqa: E402


# What the reports and the task brief state, against what the saved files give (nm unless stated). tol is the allowed difference.
def claims(d, L):
    R, M = d["replay"], d["main"]
    return [
        ("public replay, log rule, mean of 25", 0.430, R["mean"]["log"], .0006), ("public replay, agent version 1, mean of 25", 0.152, R["mean"]["v1"], .0006), ("public replay, version 2, mean of 25", 0.169, R["mean"]["v2"], .0006),
        ("public replay, better than the log rule", 19, R["v1_over_log"]["better"], 0), ("public replay, worse than the log rule", 6, R["v1_over_log"]["worse"], 0),
        ("public replay without S15, S24: log rule", 0.391, R["without_S15_S24"]["log"], .0006), ("public replay without S15, S24: agent", 0.158, R["without_S15_S24"]["v1"], .0006),
        ("public replay gain over the log rule", 0.277, R["v1_over_log"]["gain"], .0006), ("public replay gain, standard error", 0.083, R["v1_over_log"]["se"], .0006),
        ("27 test recipes, agent at 60 s", 0.172, M["own"]["mean"], .0006), ("27 test recipes, log rule", 0.502, M["rule"]["mean"], .0006), ("27 test recipes, better than the log rule", 22, M["rule"]["better"], 0),
        ("27 test recipes, worse than the log rule", 5, M["rule"]["worse"], 0), ("27 test recipes, gain over the log rule", 0.330, M["rule"]["gain"], .0006), ("27 test recipes, gain standard error", 0.107, M["rule"]["se"], .0006),
        ("27 test recipes, 95 % range upper end (report: 0.56)", 0.56, M["rule"]["hi"], .0006),
        ("run-to-run standard deviation of one recipe, version 1", 0.20, d["spread"]["v1_sd_rms"], .005), ("length: images and log together, distribution error (nm)", 192, L["images and log together"]["distribution_error_nm"], .5),
        ("length: log rule, distribution error (nm)", 238, L["log rule"]["distribution_error_nm"], .5), ("length: gain 46 nm", 46, L["images and log together"]["gain"], .5),
    ]


def sha_of(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, default=float).encode()).hexdigest()


def recompute(names, out):
    """Run the frozen estimate again on the saved measurements of public-replay specimens and compare with the saved estimates."""
    R = recipes.load_training(); logs = json.loads((DATA / "replay_logs.json").read_text()); runs = saved.run_records("eval"); E = np.load(DATA / "replay_estimates.npz"); rows = []
    for n in names:
        t = time.time(); q, info = saved.estimates(runs[n], R, logs[n])
        rows.append((n, info["tubes"], *(float(np.abs(q[k] - E[f"{k}_{n}"]).max()) for k in ("log", "v1", "v2")), time.time() - t))
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(HERE / "results")); ap.add_argument("--recompute-all", action="store_true"); ap.add_argument("--no-figures", action="store_true")
    a = ap.parse_args(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True); t0 = time.time(); log = []
    P = lambda *s: (print(*s, flush=True), log.append(" ".join(map(str, s))))
    P("task 3.6 package: simulation only. Rebuilding from data/ (no simulator).")
    H = verify_frozen(); bad = [n for n, ok in H if not ok]; P(f"frozen files byte-identical to their hashes: {len(H) - len(bad)} of {len(H)}" + (f"  DIFFERENT: {bad}" if bad else ""))
    md, d = tables.markdown(); L = length.evaluate(); d["length"] = L
    rows = dose.table(); ds = dose.summary(rows); d["dose"] = ds
    with open(out / "dose_per_specimen.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); [w.writerow({k: (round(v, 3) if isinstance(v, float) and abs(v) < 1e6 else v) for k, v in r.items()}) for r in rows]
    c = dose.calibration()
    md += "\n## 7. Length (does not work well enough; 27 test recipes, 60 s)\n\n| Method | median length typically off by | length distribution error (nm) |\n|---|---:|---:|\n"
    for k in ("log rule", "images alone", "images and log together"): md += f"| {k} | {L[k]['median_off_pct']:.0f} % | {L[k]['distribution_error_nm']:.0f} |\n"
    g = L["images and log together"]; md += f"\nImages and log together beat the log rule by {g['gain']:.0f} ± {g['gain_se']:.0f} nm, better on {g['better']} of {g['of']} (planned limit: 2 standard errors). Only {L['lines']['both_ends']} of {L['lines']['total']} survey lines ({100 * L['lines']['share']:.0f} %) have both ends inside the field (per recipe {L['lines']['per_recipe_min']} to {L['lines']['per_recipe_max']}). Images alone: the worst recipe's length is read as {L['images_alone_worst_ratio']:.2f} times the true median.\n"
    t = ds["train"]; e = ds["eval"]
    md += (f"\n## 8. Electron dose (computed from the saved logs and the simulator's recorded dose rate)\n\nBeam current {c['current_A'] * 1e9:.3f} nA, dose rate {c['dose_rate_e_per_A2_s']:.2f} electrons per square angstrom per second at the centre of the illuminated spot (about {np.sqrt(4 * c['spot_area_um2'] / np.pi):.1f} µm across), "
           f"the same for every image (c2 = 21.0 in all of them). Model checked against the simulator's own readout after every image of a live run on S12 (120 images, largest difference {c['max_rel_error_model_vs_dose_max_all_images'] * 100:.2f} %) and a second live run on S22 (other seed, same current and rate, largest difference 0.06 %).\n\n"
           "| per specimen, 60 s of microscope time | stops | close-ups | beam on (s) | largest dose at one position (e/Å²) | mean dose per stop (e/Å²) | electrons sent in (×10¹⁰) |\n|---|---:|---:|---:|---:|---:|---:|\n")
    for k, lab in (("train", "33 training specimens"), ("eval", "25 public-replay specimens")):
        s = ds[k]; md += f"| {lab}, mean (range) | {s['stops']['mean']:.0f} ({s['stops']['min']:.0f}-{s['stops']['max']:.0f}) | {s['closeups']['mean']:.0f} ({s['closeups']['min']:.0f}-{s['closeups']['max']:.0f}) | {s['beam_on_s']['mean']:.1f} | {s['max_dose']['mean']:.0f} ({s['max_dose']['min']:.0f}-{s['max_dose']['max']:.0f}) | {s['mean_dose']['mean']:.0f} | {s['electrons']['mean'] / 1e10:.1f} |\n"
    md += "\nPer specimen: `dose_per_specimen.csv`. The simulator records the dose; this agent never reads it and has no dose limit, and the task text sets none. I did not check what damage the simulator applies at these doses.\n"
    (out / "tables.md").write_text(md); (out / "tables.json").write_text(json.dumps(d, indent=1, default=float)); P(f"tables written: {out / 'tables.md'} ({time.time() - t0:.0f} s)")
    if not a.no_figures:
        P("figures:", ", ".join(figs.make_all(out / "figures")), f"({time.time() - t0:.0f} s)")
    bad_claims = 0; lines = ["claim | stated | recomputed from the saved files | status"]
    for lab, stated, got, tol in claims(d, L):
        ok = abs(stated - got) <= tol; bad_claims += not ok; lines.append(f"{lab} | {stated} | {got:.4g} | {'matches' if ok else 'DIFFERENT, use the recomputed number'}")
    (out / "claims_vs_recomputed.txt").write_text("\n".join(lines) + "\n"); P(f"numbers in the reports against the saved files: {len(lines) - 1 - bad_claims} match, {bad_claims} differ (list: {out / 'claims_vs_recomputed.txt'})")
    for ln in lines[1:]:
        if "DIFFERENT" in ln: P("   ", ln)
    names = [f"S{i}" for i in range(1, 26)] if a.recompute_all else ["S1", "S12"]
    rc = recompute(names, out); worst = max(max(r[2:5]) for r in rc)
    P(f"estimate re-run from saved measurements for {len(rc)} public-replay specimens: largest difference to the saved estimate {worst:.2e} nm ({time.time() - t0:.0f} s)")
    (out / "recompute_check.txt").write_text("spec tubes max|diff| log, v1, v2 (nm), seconds\n" + "\n".join(f"{r[0]} {r[1]} {r[2]:.2e} {r[3]:.2e} {r[4]:.2e} {r[5]:.1f}" for r in rc) + "\n")
    (out / "results.sha256").write_text(sha_of({k: d[k] for k in ("main", "time", "finding", "replay", "stress", "spread", "length", "dose")}) + "\n")
    (out / "reproduce.log").write_text("\n".join(log) + "\n"); P(f"done in {time.time() - t0:.0f} s. Hash of all numbers: {(out / 'results.sha256').read_text().strip()[:16]}...")
    return 1 if bad or worst > 1e-9 else 0


if __name__ == "__main__":
    sys.exit(main())
