"""One-time collector: copies the SAVED results of the work folder into compact files in results/.

Nothing is scored here. It only reads result files written earlier (the one final run, the calibration, the gate,
the organisers' baseline run on the same scans) plus the public manifests (scan source and pixel size), and writes
results/final_scores.json, baseline.json, calibration.json, gate2.json, freeze.json.
`reproduce.py` then rebuilds every number and figure from results/ alone.

    python3 build/collect_results.py --swarm DIR
"""
import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
OUT = HERE / "results"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--swarm", required=True)
    s = Path(ap.parse_args().swarm)
    OUT.mkdir(exist_ok=True)

    final = json.loads((s / "work/final_runs/FINAL_VAL_RESULTS.json").read_text())
    man = {}
    for split in ("train", "val"):
        for e in json.loads((s / f"dl/pkg/data/release/{split}/manifest_{split}.json").read_text()):
            man[e["scan_id"]] = dict(source=e["sample_source"], pixel_size_nm=e["pixel_size_nm"])

    def rows(block):
        keep = ("scan_id", "degradation_class", "onset_line", "predicted_onset", "predicted_class", "latency_lines", "outcome", "radius_rmse")
        return [dict({k: r[k] for k in keep if k in r}, **man[r["scan_id"]]) for r in block["per_scan"]]

    def summary(block):
        return {k: v for k, v in block.items() if k != "per_scan"}

    scores = dict(thresholds=final["thresholds"], note="Per-scan results of the one final run (validation) and of the public training scans, read from the saved run. No scan was rescored.")
    for split, tag in (("val", "val"), ("train", "train")):
        for rule in ("official", "strict"):
            block = final[f"{tag}_at_tau_{rule}"]
            scores[f"{split}_{rule}"] = dict(tau=block["tau"], summary=summary(block), per_scan=rows(block))
    (OUT / "final_scores.json").write_text(json.dumps(scores) + "\n")

    base = json.loads((s / "work/baseline_runs/score_val_tautrain.json").read_text())
    paired = json.loads((s / "work/v2/final_vs_baseline.json").read_text())
    (OUT / "baseline.json").write_text(json.dumps(dict(
        note="Organisers' baseline detector, run by us with their scorer on the same 50 validation scans (tau 0.5000257, their calibrated value).",
        summary=base, paired_delays=paired), indent=1) + "\n")

    cal = json.loads((s / "work/calibration_v2/calibration_summary.json").read_text())
    (OUT / "calibration.json").write_text(json.dumps(cal, indent=1) + "\n")
    (OUT / "gate2.json").write_text((s / "work/v2/GATE2_RESULT.json").read_text())

    freeze = json.loads((s / "work/v2/FREEZE_V2.json").read_text())
    shipped = {k: v for k, v in freeze["sha256"].items() if (HERE / k).exists()}
    (OUT / "freeze.json").write_text(json.dumps(dict(
        frozen_at=freeze["time"], note="SHA-256 of the files frozen before the validation scans were scored once. sim_dataset.py (training data generator) is not shipped.",
        sha256=shipped, other_frozen_files=sorted(set(freeze["sha256"]) - set(shipped))), indent=1) + "\n")
    print("wrote", sorted(p.name for p in OUT.iterdir()))


if __name__ == "__main__":
    main()
