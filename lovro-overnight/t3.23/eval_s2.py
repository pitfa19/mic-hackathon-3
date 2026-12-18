import sys, time, json, numpy as np
from envsem import *
from mlm3.sem import open_session, grab
from mlm3.sem.score import score_s2, S2_TASKS
from s2_tool import S2Tool
def dof_um(twin, ap, target_nm, zmax=1e-3):   # column model, as in the example notebook (a property of the column, not of the specimen)
    total = 0.0
    for sgn in (1, -1):
        lo, hi = 0.0, zmax
        d = lambda z: twin.TwinColumn({"aperture": ap, "defocus_nm": sgn * z * 1e9})["d50_nm"]
        if d(hi) <= target_nm: total += hi; continue
        for _ in range(18):
            mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if d(mid) <= target_nm else (lo, mid)
        total += lo
    return total * 1e6
def run(task, seed, verbose=False, paper="focus", paper_kw={}, **kw):
    s = open_session(task, seed, prefer="harness"); tw = s.twin; T = S2_TASKS[task]
    dof = dof_um(tw, 0, T["target_nm"])
    tool = S2Tool(tw, T, dof, log=(print if verbose else (lambda *a: None)), **kw)
    WD0 = tw.Get("AP_WD", 0)[1]
    if T["specimen"] == "tin_balls":
        r = tool.run_tin(WD0)
    else:                                      # paper: "focus" (the first method) or "stereo" (tilt stereo + U-Net)
        r = tool.run_paper(WD0) if paper == "focus" else tool.run_paper_stereo(WD0, task, **paper_kw)
    sc = score_s2(s, r["height_um"], r["focus_wd_m"] * 1e3); sc["frames"] = r["n_frames"]; sc["dof_um"] = dof
    for n, fw in r.get("focus_alt", {}).items():          # diagnostics: in-focus with the other offset estimates
        if verbose: print("   offset %s: in-focus %.3f" % (n, score_s2(s, r["height_um"], fw * 1e3)["in_focus_fraction"]))
    return sc
if __name__ == "__main__":
    tasks = sys.argv[1].split(","); seeds = [int(x) for x in sys.argv[2].split(",")]
    out = []
    for t in tasks:
        for sd in seeds:
            pk = dict(a[2:].split("=", 1) for a in sys.argv if a.startswith("--") and "=" in a)   # e.g. --offset=sharp
            pk = {k: (float(v) if k == "step_dof" else (v != "0") if k == "refine" else v) for k, v in pk.items()}
            t0 = time.time(); r = run(t, sd, verbose="-v" in sys.argv, paper="stereo" if "--stereo" in sys.argv else "focus", paper_kw=pk); out.append(r)
            print(t, sd, "score %.3f  in-focus %.3f  rms %.0f nm  t %.1f s  frames %d  (wall %.0f s)" % (r["score"], r["in_focus_fraction"], r["height_rms_nm"], r["time_s"], r["frames"], time.time() - t0), flush=True)
    print("MEAN", np.mean([r["score"] for r in out]))
