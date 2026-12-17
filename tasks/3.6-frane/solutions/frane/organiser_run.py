"""For the ORGANISER: run the agent on a folder of hidden specimens and write the estimates in score.py's format.

    python organiser_run.py --specimens /path/to/test --out mine.npz [--train /path/to/tem_cnt_data/train] [--version 1|2]
    python score.py mine.npz /path/to/test          # the organiser's own scorer

What this reads: for every `S<n>.toml` in the folder, ONLY its first line (the reactor log) from this process. The images come from the
simulator, which has to load the whole recipe to draw them; it runs in a separate process that answers only the requests of
`frozen/safe_scope.py` (images and stage moves; no truth, no faults, no specimen exchange; image shift capped at 1 um). Nothing else of
a recipe is opened, and no file is written next to the recipes. The scorer's truth is never touched.

Estimates use the habits learned from the 33 TRAINING recipes (the table that ships in saved/train_recipes.json, or `--train DIR` to read
the organiser's train/*.toml instead; the numbers are the same). Version 1 is the frozen agent's estimate (primary); version 2 is the
post-hoc variant that tolerates a wrong 0.85 rule.

Each specimen gets 60 s of simulated microscope time (`--tmax`), seed 5000 + number, about 2 minutes of computer time here.
Results per specimen are kept in the work folder (`--work`, default `work_<out>/`) so a stopped run resumes where it stopped.
To try it on training specimens: `--leave-out-same-name` drops a specimen's own training recipe from the habits (otherwise it would see itself).
"""
import argparse
import json
import pathlib
import re
import sys

import numpy as np

from tem36 import live, recipes


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--specimens", required=True, help="folder with S<n>.toml files (hidden test folder)")
    ap.add_argument("--out", required=True, help="output .npz, keys S1, S2, ... each 1000 diameters (nm)")
    ap.add_argument("--train", default=None, help="organiser's train/ folder (optional; default: the bundled table)")
    ap.add_argument("--version", type=int, choices=(1, 2), default=1)
    ap.add_argument("--tmax", type=float, default=60.)
    ap.add_argument("--only", nargs="*", help="only these specimen names, e.g. S3 S5")
    ap.add_argument("--work", default=None)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--leave-out-same-name", action="store_true", help="for trials on training specimens only")
    a = ap.parse_args()
    folder = pathlib.Path(a.specimens); out = pathlib.Path(a.out); work = pathlib.Path(a.work or f"work_{out.stem}")
    R = recipes.load_training(a.train); key = f"v{a.version}"
    files = sorted((f for f in folder.glob("*.toml") if re.fullmatch(r"S\d+", f.stem)), key=lambda f: int(f.stem[1:]))
    if a.only:
        files = [f for f in files if f.stem in a.only]
    est = {}
    for f in files:
        sp = f.stem; k = int(sp[1:])
        log = recipes.first_line(f)                                  # line 1 only
        others = [r for r in R if not (a.leave_out_same_name and r["name"] == sp)]
        res = work / sp / f"est_{key}.npy"
        if res.exists():
            est[sp] = np.load(res); print(sp, "done earlier"); continue
        live.image_and_measure(folder, "eval", sp, work / sp, 5000 + k, a.tmax, a.workers)
        q, info, _ = live.estimate_specimen(work / sp, "eval", sp, log, others, a.tmax, versions=(key,))
        res.parent.mkdir(parents=True, exist_ok=True); np.save(res, q[key]); est[sp] = q[key]
        print(f"{sp}: {info['tubes']} tubes, expected error {info['expected'][key]:.3f} nm", flush=True)
    np.savez(out, **est)
    print(f"wrote {out} ({len(est)} specimens, version {a.version}); now: python score.py {out} {folder}")


if __name__ == "__main__":
    sys.exit(main())
