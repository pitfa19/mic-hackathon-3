"""3.25 extension: visit_stop.py on volumes of any lattice size, with the search box read from the volume.

`sem_search.py` hard-codes the 7^3 lattice: GP-UCB scores only the relative box [-3, 3]^3 and its safety gate
`allowed` refuses |r| > 3. On a 9^3 volume (half-width 4) a start at +-4 on any axis then has its optimum outside
the searchable box. Run unchanged, GP-UCB and coordinate scan are capped by construction there, so this script
also runs them with the box set to the volume's own half-width h (from the recorded lattice, not from results):
  GRID     = every point of [-h, h]^3
  allowed  : |r| <= 2 always; |r| = k in 3..h only when the running best already sits at >= k-1 on that side.
For h = 3 this is exactly sem_search.allowed and GRID, so on 7^3 volumes the output must equal visit_stop.py's.
Nothing else changes: ell 1.5, kappa 2, budget 45, same scorer protocol, hill climb untouched.

Run: python visit_stop_lattice.py 128 vol_20,vol_21,vol_22,vol_34  -> visit_stop_lattice_<vols>.json
"""
import sys, json, time, functools
from collections import Counter, defaultdict
import numpy as np
import visit_stop as vs
import sem_search as ss

_ORIG_GRID, _ORIG_ALLOWED = ss.GRID, ss.allowed


def make_allowed(h):
    def allowed(p, best):
        for a in range(3):
            k = abs(p[a])
            if k > h:
                return False
            if k >= 3 and not (np.sign(best[a]) == np.sign(p[a]) and abs(best[a]) >= k - 1):
                return False
        return True
    return allowed


def make_grid(h):
    r = range(-h, h + 1)
    return np.array([(z, x, y) for z in r for x in r for y in r], float)


def lattice_sized(fn):
    """Point sem_search's GRID/allowed at this episode's volume half-width, run fn, restore."""
    def run(sim):
        h = max(sim._grid_images.half)
        ss.GRID, ss.allowed = make_grid(h), make_allowed(h)
        try:
            fn(sim)
        finally:
            ss.GRID, ss.allowed = _ORIG_GRID, _ORIG_ALLOWED
    return run


if __name__ == "__main__":
    # sanity: the h=3 rule is sem_search.allowed on every relevant pair
    a3 = make_allowed(3)
    for p in [(z, x, y) for z in range(-5, 6) for x in (-4, -3, 0, 3) for y in (0,)]:
        for b in [(i, j, 0) for i in range(-3, 4) for j in range(-3, 4)]:
            assert a3(p, b) == _ORIG_ALLOWED(p, b), (p, b)
    assert (make_grid(3) == _ORIG_GRID).all()

    N = None if sys.argv[1] == "all" else int(sys.argv[1])
    VOLS = sys.argv[2].split(","); TAG = "_" + "-".join(VOLS)
    ctrls = {"hill_climb": vs.hill_climb,
             "coord_scan[lattice]": lattice_sized(ss.coord_scan),
             "gp_ucb(ell1.5,k2)[lattice]": lattice_sized(functools.partial(ss.gp_bo, ell=1.5, kappa=2.0))}
    M = vs.lattice_maps(VOLS)
    for v in VOLS:
        print(v, "metric argmax", M[v]["argmax"], "local maxima", len(M[v]["lmax"]),
              sorted(M[v]["lmax"], key=lambda o: -M[v]["S"][o])[:6], flush=True)
    out = {"_lattice": {v: dict(argmax=M[v]["argmax"], n_points=len(M[v]["S"]), n_local_max=len(M[v]["lmax"]),
                                local_max=sorted(M[v]["lmax"])) for v in VOLS}}
    for name, fn in ctrls.items():
        t = time.time(); log = []
        s = vs.evaluate_controller(vs.logged(fn, log), vs.ROOT, volumes=VOLS, max_steps=50, open_world_margin=2,
                                   max_starts_per_volume=N, seed=0)
        eps = s["episodes"]; assert len(eps) == len(log)
        cls = [vs.classify(e, r, M) for e, r in zip(eps, log)]
        C = Counter(cls); per = defaultdict(Counter); dist = defaultdict(list)
        for e, c in zip(eps, cls):
            per[e["volume_id"]][c] += 1; dist[c].append(e["final_distance"])
        out[name] = dict(n=len(eps), classes=dict(C), per_volume={v: dict(c) for v, c in per.items()},
                         mean_final_distance={c: float(np.mean(d)) for c, d in dist.items()},
                         mean_steps=s["mean_steps"], outcomes=dict(Counter(e["outcome"] for e in eps)),
                         per_volume_outcomes={v: dict(Counter(e["outcome"] for e in eps if e["volume_id"] == v)) for v in VOLS},
                         mean_points_acquired=float(np.mean([len(r) for r in log])))
        print("%-28s n %d  %s  mean steps %.1f  points %.1f  outcomes %s  (%.0f s)" % (
            name, len(eps), "  ".join("%s %d" % kv for kv in sorted(C.items())), s["mean_steps"],
            out[name]["mean_points_acquired"], out[name]["outcomes"], time.time() - t), flush=True)
        print("   final distance by class:", {k: round(v, 2) for k, v in out[name]["mean_final_distance"].items()})
        print("   per volume:", {v: dict(c) for v, c in sorted(per.items())}, flush=True)
    json.dump(out, open(vs.HERE / ("visit_stop_lattice%s.json" % TAG), "w"), indent=1)
