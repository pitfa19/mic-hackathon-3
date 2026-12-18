"""3.25 reference: the dataset authors' pretrained RL policy (pretrained/plain47_64_64_32, ONNX) under our protocol.
evaluate_controller, 128 starts per volume, seed 0, cap 50, open-world margin 2 -- same starts as visit_stop.py when run
on the same volume group. The policy is driven by scripts/afas_rl_v2.py::run_rl_pipeline through the simulator's own
SEMInterface adapter (as in the repo's tests), with each volume's DAC steps from volumes.csv so one policy index = one
lattice step; settle delays off. CAVEAT: the bundle was trained on ALL 40 volumes ('plain47_64_64_32_all40'), so this
is an in-sample reference, not a held-out result.
Run: python rl_eval.py 128 vol_01,vol_02,vol_05,vol_09  -> rl_eval_<vols>.json"""
import sys, json, time, importlib.util
from collections import Counter, defaultdict
import numpy as np
import visit_stop as vs

spec = importlib.util.spec_from_file_location("afas_rl_v2", vs.REPO / "scripts" / "afas_rl_v2.py")
afas = importlib.util.module_from_spec(spec); spec.loader.exec_module(afas)
afas.CONFIG.update({"SETTLE_T_MIN": 0.0, "SETTLE_ALPHA": 0.0, "VERBOSE": False, "MAX_STEPS_TO_TAKE": 50,
                    "MAX_TIME_SEC": 1e9})
POLICY = afas.RLPolicy(afas.CONFIG["BUNDLE_DIR"])


def rl(sim):
    dz, dsx, _ = sim._dac_steps
    afas.CONFIG["Z_STEP_DAC"], afas.CONFIG["STIG_STEP_DAC"] = float(dz), float(dsx)
    afas.run_rl_pipeline(sim, grab_image_fn=sim.grab_image, policy=POLICY, stats={})


if __name__ == "__main__":
    N = None if sys.argv[1] == "all" else int(sys.argv[1])
    VOLS = sys.argv[2].split(","); TAG = "_" + "-".join(VOLS)
    M = vs.lattice_maps(VOLS)
    t = time.time(); log = []
    s = vs.evaluate_controller(vs.logged(rl, log), vs.ROOT, volumes=VOLS, max_steps=50, open_world_margin=2,
                               max_starts_per_volume=N, seed=0)
    eps = s["episodes"]; assert len(eps) == len(log)
    cls = [vs.classify(e, r, M) for e, r in zip(eps, log)]
    C = Counter(cls); per = defaultdict(Counter)
    for e, c in zip(eps, cls):
        per[e["volume_id"]][c] += 1
    out = dict(n=len(eps), exact=int(sum(e["success"] for e in eps)), classes=dict(C),
               per_volume={v: dict(c) for v, c in per.items()},
               per_volume_exact={v: int(sum(e["success"] for e in eps if e["volume_id"] == v)) for v in VOLS},
               mean_steps=s["mean_steps"], outcomes=dict(Counter(e["outcome"] for e in eps)),
               mean_final_distance=float(np.mean([e["final_distance"] for e in eps])))
    print("rl_pretrained_all40  n %d  exact %d  %s  mean steps %.1f  L1 %.2f  outcomes %s  (%.0f s)" % (
        out["n"], out["exact"], "  ".join("%s %d" % kv for kv in sorted(C.items())), out["mean_steps"],
        out["mean_final_distance"], out["outcomes"], time.time() - t), flush=True)
    print("   per volume exact:", out["per_volume_exact"], flush=True)
    json.dump(out, open(vs.HERE / ("rl_eval%s.json" % TAG), "w"), indent=1)
