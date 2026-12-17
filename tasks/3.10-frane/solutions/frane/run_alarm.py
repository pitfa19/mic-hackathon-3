"""Run the tip-wear alarm on a folder of scans in the organisers' public format, one line at a time.

    python3 run_alarm.py FOLDER --out alarms.csv
    python3 run_alarm.py FOLDER --manifest FOLDER/manifest_train.json --tau strict --save-p p_traces/

FOLDER holds one .npz per scan with arrays `height_trace` and `height_retrace` (lines x columns, nm), the layout of the
organisers' data/release folders. The pixel size comes from a manifest (a JSON list whose entries have `file` or
`scan_id` and `pixel_size_nm`, found automatically as manifest*.json in FOLDER) or from --pixel-size-nm for all scans.
The gated .afmr containers need the organisers' own harness and are not read here.
Labels in a manifest (onset, class) are never read: the alarm sees pixel size and lines only.

Output: a CSV with scan_id, n_lines, pixel_size_nm, tau, alarm_line (-1 = no alarm) and max_p.
Exit code 0 when all scans ran.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

import numpy as np

import tipwear

TAUS = {"official": tipwear.TAU_OFFICIAL, "strict": tipwear.TAU_STRICT}


def find_manifest(folder: Path, given: str | None):
    if given:
        return Path(given)
    hits = sorted(folder.glob("manifest*.json"))
    return hits[0] if hits else None


def pixel_sizes(manifest: Path | None) -> dict:
    """file name -> pixel size, from a manifest list. Only the file name and pixel size are read."""
    if manifest is None:
        return {}
    entries = json.loads(manifest.read_text())
    if isinstance(entries, dict):
        entries = entries.get("scans", [])
    sizes = {}
    for e in entries:
        if "pixel_size_nm" not in e:
            continue
        for key in ("file", "scan_id"):
            if key in e:
                sizes[Path(str(e[key])).stem] = float(e["pixel_size_nm"])
    return sizes


def load_scan(path: Path):
    with np.load(path, allow_pickle=False) as z:
        if "height_trace" not in z.files or "height_retrace" not in z.files:
            raise KeyError(f"{path.name}: needs arrays height_trace and height_retrace, found {z.files}")
        return np.asarray(z["height_trace"], np.float32), np.asarray(z["height_retrace"], np.float32)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("--out", default="alarms.csv")
    ap.add_argument("--manifest", help="manifest JSON with pixel_size_nm per scan (default: manifest*.json in FOLDER)")
    ap.add_argument("--pixel-size-nm", type=float, help="one pixel size for every scan without a manifest entry")
    ap.add_argument("--tau", default="official", help="official, strict, or a number between 0 and 1")
    ap.add_argument("--save-p", help="folder for one .npy of per-line alarm probabilities per scan")
    a = ap.parse_args(argv)

    folder = Path(a.folder)
    tau = TAUS[a.tau] if a.tau in TAUS else float(a.tau)
    files = sorted(folder.glob("*.npz"))
    if not files:
        hint = " The gated .afmr containers need the organisers' harness." if list(folder.glob("*.afmr")) else ""
        sys.exit(f"No .npz scans in {folder}.{hint}")
    sizes = pixel_sizes(find_manifest(folder, a.manifest))
    if a.save_p:
        Path(a.save_p).mkdir(parents=True, exist_ok=True)

    rows = []
    for f in files:
        if f.name.startswith("manifest"):
            continue
        pitch = sizes.get(f.stem, a.pixel_size_nm)
        if pitch is None:
            sys.exit(f"No pixel size for {f.name}: give --manifest or --pixel-size-nm")
        trace, retrace = load_scan(f)
        p, line = tipwear.run_scan(trace, retrace, pitch, tau)
        rows.append(dict(scan_id=f.stem, n_lines=trace.shape[0], pixel_size_nm=pitch, tau=tau,
                         alarm_line=line, max_p=round(float(p.max()), 6)))
        if a.save_p:
            np.save(Path(a.save_p) / f"{f.stem}.npy", p)
        print(f"{f.stem}: {'alarm on line %d' % line if line >= 0 else 'no alarm'} (max p {p.max():.3f})", flush=True)

    with open(a.out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    fired = sum(r["alarm_line"] >= 0 for r in rows)
    print(f"{len(rows)} scans, {fired} with an alarm, written to {a.out}")


if __name__ == "__main__":
    main()
