"""3.25 test 1: separate failure to VISIT the expert optimum from failure to STOP there.
Same protocol as the team's sem_bench.py: evaluate_controller on vol_01/02/05/09 (fold-0 held-out), max_steps 50,
open_world_margin 2, seed 0, N random starts per volume. Every acquisition is logged (lattice point, sharpness), so
each episode that does not stop exactly at the optimum falls in one class:
  never_visited      the optimum was never acquired (exploration failure)
  visited_ranked_top the optimum was acquired AND was the sharpest point acquired, yet the episode ended elsewhere
                     (stopping-rule / budget failure)
  visited_outranked  the optimum was acquired but another acquired point had higher sharpness (metric failure:
                     no stopping rule that trusts this metric could have picked it)
Sharpness = variance of Laplacian after Gaussian blur sigma 2 (the baseline's own metric, not re-selected).
Controllers: hill climb (sem_bench.py), coordinate scan and GP-UCB (sem_search.py); all training-free.
Run: python visit_stop.py 128   -> visit_stop.json"""
import sys, json, time, functools
from pathlib import Path
from collections import Counter, defaultdict
import numpy as np
HERE = Path(__file__).resolve().parent
REPO = HERE.parent / "ext" / "SEM-FASTGym"
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(HERE))
from sem_fastgym import evaluate_controller
from sem_search import coord_scan, gp_bo, sharp
ROOT = REPO / "data" / "sem_fastgym_v1"; VOLS = ["vol_01", "vol_02", "vol_05", "vol_09"]


def hill_climb(sim):
    """sem_bench.py's baseline, verbatim logic."""
    best = sharp(sim.image)
    while not sim.done:
        improved = False
        for mv in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            img, done, info = sim.step(*mv)
            if done: return
            s = sharp(img)
            if s > best: best = s; improved = True; break
            img, done, info = sim.step(*(-m for m in mv))
            if done: return
        if not improved: sim.stop(); return


def logged(fn, log):
    """Wrap a controller so every acquired lattice point (absolute offset from the optimum) and its sharpness is kept."""
    def run(sim):
        rec = {}
        def note(img):
            rec.setdefault(tuple(sim.rel_pos), sharp(img))
        note(sim.image)
        orig_step, orig_move = sim.step, sim.move_to
        def step(*a, **k):
            out = orig_step(*a, **k)
            if not sim.done: note(out[0])
            return out
        def move_to(*a, **k):
            out = orig_move(*a, **k)
            if not sim.done: note(out[0])
            return out
        sim.step, sim.move_to = step, move_to
        try:
            fn(sim)
        finally:
            del sim.step, sim.move_to
            log.append(rec)
    return run


def lattice_maps(vols):
    """Sharpness on every recorded lattice point of each volume, and its 6-neighbour local maxima."""
    from sem_fastgym.simulator import SEMSimulator
    M = {}
    for v in vols:
        sim = SEMSimulator(ROOT, volume_ids=[v], max_steps=50, open_world_margin=2, seed=0); sim.reset(volume_id=v, start=(0, 0, 0))
        S = {o: sharp(sim._grid_images.image(o)) for o in sim.start_offsets(v)}
        nb = lambda o: [tuple(o[k] + (d if k == a else 0) for k in range(3)) for a in range(3) for d in (-1, 1)]
        lmax = {o for o in S if all(S[o] > S[q] for q in nb(o) if q in S)}
        M[v] = dict(S=S, lmax=lmax, argmax=max(S, key=S.get))
    return M


def classify(ep, rec, M):
    s = tuple(ep["start_offset"])                          # start, relative to the optimum
    absr = {tuple(p[i] + s[i] for i in range(3)): v for p, v in rec.items()}
    if ep["success"]:
        return "exact"
    if (0, 0, 0) not in absr:
        f = tuple(ep["final_offset"])
        return "never_visited:false_local_max" if f in M[ep["volume_id"]]["lmax"] else "never_visited:not_at_a_max"
    top = max(absr, key=absr.get)
    return "visited_ranked_top" if top == (0, 0, 0) else "visited_outranked"


if __name__ == "__main__":
    N = None if sys.argv[1] == "all" else int(sys.argv[1])
    TAG = ""
    if len(sys.argv) > 2:                                   # other volumes, e.g. the unseen validation set
        VOLS = sys.argv[2].split(","); TAG = "_" + "-".join(VOLS)
    ctrls = {"hill_climb": hill_climb, "coord_scan": coord_scan,
             "gp_ucb(ell1.5,k2)": functools.partial(gp_bo, ell=1.5, kappa=2.0)}
    M = lattice_maps(VOLS)
    for v in VOLS:
        print(v, "metric argmax", M[v]["argmax"], "local maxima", len(M[v]["lmax"]), sorted(M[v]["lmax"], key=lambda o: -M[v]["S"][o])[:6], flush=True)
    out = {"_lattice": {v: dict(argmax=M[v]["argmax"], n_local_max=len(M[v]["lmax"]), local_max=sorted(M[v]["lmax"])) for v in VOLS}}
    for name, fn in ctrls.items():
        t = time.time(); log = []
        s = evaluate_controller(logged(fn, log), ROOT, volumes=VOLS, max_steps=50, open_world_margin=2,
                                max_starts_per_volume=N, seed=0)
        eps = s["episodes"]; assert len(eps) == len(log)
        cls = [classify(e, r, M) for e, r in zip(eps, log)]
        C = Counter(cls); per = defaultdict(Counter); dist = defaultdict(list)
        for e, c in zip(eps, cls):
            per[e["volume_id"]][c] += 1; dist[c].append(e["final_distance"])
        out[name] = dict(n=len(eps), classes=dict(C), per_volume={v: dict(c) for v, c in per.items()},
                         mean_final_distance={c: float(np.mean(d)) for c, d in dist.items()},
                         mean_steps=s["mean_steps"], outcomes=dict(Counter(e["outcome"] for e in eps)),
                         mean_points_acquired=float(np.mean([len(r) for r in log])))
        print("%-18s n %d  %s  mean steps %.1f  points %.1f  outcomes %s  (%.0f s)" % (
            name, len(eps), "  ".join("%s %d" % kv for kv in sorted(C.items())), s["mean_steps"],
            out[name]["mean_points_acquired"], out[name]["outcomes"], time.time() - t), flush=True)
        print("   final distance by class:", {k: round(v, 2) for k, v in out[name]["mean_final_distance"].items()})
        print("   per volume:", {v: dict(c) for v, c in sorted(per.items())}, flush=True)
    json.dump(out, open(HERE / ("visit_stop%s.json" % TAG), "w"), indent=1)
