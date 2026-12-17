"""Run the agent live on ONE training specimen, with the organiser's simulator, and score it against that specimen's truth.

    python run_live.py --data /path/to/tem_cnt_data --spec S12 [--seed 2012] [--tmax 60] [--out runs/S12]

Needs `temtwin` (wheel from the organiser's tem_sim repository, see README) and the organiser's `tem_cnt_data` folder (train/*.toml).
The estimate for the specimen is made from its reactor log (line 1) and its images, with the habits learned from the OTHER 32 training
recipes. The score reads the truth afterwards (training specimens only). About 3 minutes of computer time for 60 s of microscope time.
"""
import argparse
import json
import pathlib
import sys

import numpy as np

from tem36 import live, recipes


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", required=True, help="organiser's tem_cnt_data folder (contains train/)")
    ap.add_argument("--spec", default="S12", help="training specimen, S1..S33")
    ap.add_argument("--seed", type=int, default=None, help="simulator seed (default 2000 + number, as in the frozen run)")
    ap.add_argument("--tmax", type=float, default=60., help="microscope seconds")
    ap.add_argument("--out", default=None, help="folder for images and fits (raw simulator output; keep out of git)")
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args()
    data = pathlib.Path(a.data); train = data / "train"; k = int(a.spec[1:]); seed = a.seed if a.seed is not None else 2000 + k
    out = pathlib.Path(a.out or f"runs/{a.spec}_seed{seed}")
    R = recipes.load_training(train); others = [r for r in R if r["name"] != a.spec]; log = recipes.first_line(train / f"{a.spec}.toml")
    name, wall = live.image_and_measure(train, "train", a.spec, out, seed, a.tmax, a.workers)
    q, info, rec = live.estimate_specimen(out, "train", a.spec, log, others, a.tmax)
    T = live.truth_quantiles(train / f"{a.spec}.toml")
    res = {k_: live.w1(v, T) for k_, v in q.items()}
    print(f"{a.spec} seed {seed}: {len(rec['surveys'])} surveys, {len(rec['closeups'])} close-ups, {info['tubes']} accepted tubes in {a.tmax:.0f} s microscope time ({wall:.0f} s wall clock for imaging and fitting)")
    print(f"error (1-Wasserstein, nm): log rule {res['log']:.3f} | version 1 {res['v1']:.3f} | version 2 {res['v2']:.3f}")
    print("A single specimen varies by about 0.2 nm between seeds (see README); only means over many specimens mean much.")
    np.savez(out / "estimates.npz", **{f"{k_}": v for k_, v in q.items()})
    (out / "result.json").write_text(json.dumps(dict(spec=a.spec, seed=seed, tmax=a.tmax, error=res, tubes=info["tubes"]), indent=1))


if __name__ == "__main__":
    sys.exit(main())
