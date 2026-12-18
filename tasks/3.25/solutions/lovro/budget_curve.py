"""3.25 test 2 + delivery item "error versus step counts": the same controllers under equal acquisition caps.
Protocol as sem_bench.py (fold-0 held-out vol_01/02/05/09, 128 starts per volume, seed 0, open-world margin 2), with
max_steps in CAPS. Lattice errors are converted to physical DAC units with each volume's own steps from volumes.csv
(focus dz; stigmator dsx, dsy), because vol_09's focus step is 40 DAC against 20 for the others.
Run: python budget_curve.py 128   -> budget_curve.json"""
import sys, csv, json, time, functools
import numpy as np
from visit_stop import ROOT, VOLS, evaluate_controller, hill_climb, coord_scan, gp_bo

CAPS = (10, 15, 20, 30, 50)
STEP = {r["volume_id"]: (float(r["step_dz_dac"]), float(r["step_dsx_dac"]), float(r["step_dsy_dac"]))
        for r in csv.DictReader(open(ROOT / "volumes.csv"))}

if __name__ == "__main__":
    N = None if sys.argv[1] == "all" else int(sys.argv[1])
    TAG = ""
    if len(sys.argv) > 2:                                   # other volumes, e.g. the unseen validation set
        VOLS = sys.argv[2].split(","); TAG = "_" + "-".join(VOLS)
    ctrls = {"hill_climb": hill_climb, "coord_scan": coord_scan, "gp_ucb": functools.partial(gp_bo, ell=1.5, kappa=2.0)}
    out = {}
    print("volume steps (dz, dsx, dsy DAC):", {v: STEP[v] for v in VOLS})
    for name, fn in ctrls.items():
        for cap in CAPS:
            t = time.time()
            s = evaluate_controller(fn, ROOT, volumes=VOLS, max_steps=cap, open_world_margin=2, max_starts_per_volume=N, seed=0)
            eps = s["episodes"]
            fz = [abs(e["final_offset"][0]) * STEP[e["volume_id"]][0] for e in eps]
            fs = [np.hypot(e["final_offset"][1] * STEP[e["volume_id"]][1], e["final_offset"][2] * STEP[e["volume_id"]][2]) for e in eps]
            r = dict(exact=int(sum(e["success"] for e in eps)), n=len(eps), mean_steps=s["mean_steps"],
                     mean_l1=float(np.mean([e["final_distance"] for e in eps])),
                     focus_err_dac=float(np.mean(fz)), stig_err_dac=float(np.mean(fs)),
                     per_volume={v: int(sum(e["success"] for e in eps if e["volume_id"] == v)) for v in VOLS},
                     per_volume_focus_dac={v: float(np.mean([z for z, e in zip(fz, eps) if e["volume_id"] == v])) for v in VOLS})
            out["%s@%d" % (name, cap)] = r
            print("%-11s cap %2d  exact %3d/%d  steps %.1f  L1 %.2f  |dfocus| %.1f DAC  |dstig| %.1f DAC  per vol %s  (%.0f s)" % (
                name, cap, r["exact"], r["n"], r["mean_steps"], r["mean_l1"], r["focus_err_dac"], r["stig_err_dac"], r["per_volume"], time.time() - t), flush=True)
    json.dump(out, open("budget_curve%s.json" % TAG, "w"), indent=1)
