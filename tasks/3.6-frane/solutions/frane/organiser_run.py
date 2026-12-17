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

Unfamiliar folders are handled (`tem36/hidden.py`): any `*.toml` name (the output key is the file stem, which is what score.py reads; names that are not
`S<n>` get a safe alias for the simulator and a note), scientific notation and spacing in the log line, a missing or unusable `catalyst_nm` or `feed`
(falls back to the images with a broad prior and says so), an impossible feed (capped, with a warning), no tube found (the estimate is the prior,
with a warning). An estimate that is not finite is an error for that specimen. If no specimen can be estimated, NO file is written and the exit status
is 1; if some are missing, the file is written, the missing ones are listed, and the exit status is 3. For normal input the output is bit-identical
to the public replay's path.

Each specimen gets 60 s of simulated microscope time (`--tmax`), seed 5000 + number, about 2 minutes of computer time here.
Results per specimen are kept in the work folder (`--work`, default `work_<out>/`) so a stopped run resumes where it stopped.
To try it on training specimens: `--leave-out-same-name` drops a specimen's own training recipe from the habits (otherwise it would see itself).
"""
import argparse
import json
import pathlib
import shutil
import sys

import numpy as np

from tem36 import hidden, live, recipes


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--specimens", required=True, help="folder with *.toml recipes (hidden test folder); names S<n>.toml are what score.py expects")
    ap.add_argument("--out", required=True, help="output .npz, one key per file stem (S1, S2, ...), each 1000 diameters (nm)")
    ap.add_argument("--train", default=None, help="organiser's train/ folder (optional; default: the bundled table)")
    ap.add_argument("--version", type=int, choices=(1, 2), default=1)
    ap.add_argument("--tmax", type=float, default=60.)
    ap.add_argument("--only", nargs="*", help="only these file stems, e.g. S3 S5")
    ap.add_argument("--work", default=None)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--leave-out-same-name", action="store_true", help="for trials on training specimens only")
    a = ap.parse_args()
    folder = pathlib.Path(a.specimens); out = pathlib.Path(a.out); work = pathlib.Path(a.work or f"work_{out.stem}")
    if not folder.is_dir():
        sys.exit(f"ERROR: {folder} is not a folder. Nothing written.")
    R = recipes.load_training(a.train); key = f"v{a.version}"
    files = sorted(folder.glob("*.toml"), key=lambda f: (0, int(f.stem[1:]), f.stem) if hidden.NORMAL_NAME.fullmatch(f.stem) else (1, 0, f.stem))
    if a.only:
        files = [f for f in files if f.stem in a.only]
    if not files:
        sys.exit(f"ERROR: no *.toml recipe found in {folder}{' matching --only' if a.only else ''}. Nothing written.")
    odd = [f.stem for f in files if not hidden.NORMAL_NAME.fullmatch(f.stem)]
    if odd:
        print(f"NOTE: file names that are not S<n>: {', '.join(odd)}. Output keys are the file stems, which is what score.py reads (it also sorts by int(stem[1:]), "
              "so it may stop on such names; the estimates are in the file anyway). The simulator gets a safe alias and a seed of its own for them.", flush=True)
    est, failed, k_odd = {}, [], 0
    for f in files:
        sp = f.stem; m = hidden.NORMAL_NAME.fullmatch(sp)
        if m:
            alias, seed = sp, 5000 + int(m.group(1))                  # as in the public replay
        else:
            k_odd += 1; alias, seed = f"S{900000 + k_odd}", 6000 + k_odd
        try:
            line = hidden.read_first_line(f)                          # line 1 only
            log = hidden.parse_log_line(line)
            others = [r for r in R if not (a.leave_out_same_name and r["name"] == sp)]
            log, mode, warns = hidden.check_log(log, others)
            wd = work / sp; meta = dict(tmax=a.tmax, version=a.version, seed=seed, line=line.strip(), alias=alias, mode=mode, leave_out=a.leave_out_same_name)
            res, mf = wd / f"est_{key}.npy", wd / "meta.json"
            if res.exists() and mf.exists() and json.loads(mf.read_text()) == meta:
                est[sp] = np.load(res); print(sp, "done earlier (same settings)"); continue
            if wd.exists():
                shutil.rmtree(wd)                                     # stale work from other settings or another folder is never reused
            live.image_and_measure(folder, "eval", alias, wd, seed, a.tmax, a.workers, recipe_files={alias: f.name})
            rec = live.record_from_dir(wd, f"eval-{alias}")
            q, info, w2 = hidden.estimate(rec, others, log, mode, a.version, a.tmax)
            for w in warns + w2:
                print(f"WARNING {sp}: {w}", flush=True)
            res.parent.mkdir(parents=True, exist_ok=True); np.save(res, q); mf.write_text(json.dumps(meta)); est[sp] = q
            print(f"{sp}: {info['tubes']} tubes, expected error {info['expected']:.3f} nm" + ("" if mode == "rule" else " (broad prior, no log rule)"), flush=True)
        except Exception as e:                                        # one bad specimen must not hide the others, and must not be silent
            failed.append(sp); print(f"ERROR {sp}: {type(e).__name__}: {e}", flush=True)
    if not est:
        sys.exit(f"ERROR: no specimen could be estimated ({len(failed)} failed: {', '.join(failed)}). No output file written.")
    np.savez(out, **est)
    print(f"wrote {out} ({len(est)} specimens, version {a.version}); now: python score.py {out} {folder}")
    if failed:
        print(f"WARNING: {len(failed)} specimen(s) are MISSING from {out}: {', '.join(failed)} (score.py would count them as zeros)", flush=True)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
