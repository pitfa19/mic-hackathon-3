"""SEM-FASTGym quick benchmark on the 4 downloaded fold-0 held-out 7^3 volumes (vol_01, 02, 05, 09)."""
import sys, time, importlib.util, json
import numpy as np, cv2
REPO = str(__import__("pathlib").Path(__file__).resolve().parent.parent / "ext" / "SEM-FASTGym")
sys.path.insert(0, REPO)
from sem_fastgym import evaluate_controller
spec = importlib.util.spec_from_file_location("afas", REPO + "/scripts/afas_rl_v2.py"); afas = importlib.util.module_from_spec(spec); spec.loader.exec_module(afas)
ROOT = REPO + "/data/sem_fastgym_v1"; VOLS = ["vol_01", "vol_02", "vol_05", "vol_09"]
N = int(sys.argv[1]) if len(sys.argv) > 1 else 64

def stop_at_start(sim): sim.stop()

def sharp(img): return float(cv2.Laplacian(cv2.GaussianBlur(img, (0, 0), 2.0), cv2.CV_64F).var())

def hill_climb(sim):
    """Greedy coordinate ascent on variance-of-Laplacian sharpness, step 1, stop when no neighbour improves."""
    best = sharp(sim.image)
    while not sim.done:
        improved = False
        for mv in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
            img, done, info = sim.step(*mv)
            if done: return
            s = sharp(img)
            if s > best: best = s; improved = True; break
            img, done, info = sim.step(*(-m for m in mv))   # step back costs a move
            if done: return
        if not improved: sim.stop(); return

policy = afas.RLPolicy()
afas.CONFIG.update(VERBOSE=False, SETTLE_T_MIN=0.0, SETTLE_ALPHA=0.0)
def pretrained_rl(sim):
    dz, dx, dy = sim._dac_steps
    afas.CONFIG["Z_STEP_DAC"], afas.CONFIG["STIG_STEP_DAC"] = dz, dx   # one policy step = one lattice step
    afas.run_rl_pipeline(sim, grab_image_fn=sim.grab_image, policy=policy, stats={})

for name, fn in (("stop_at_start", stop_at_start), ("hill_climb_laplacian", hill_climb), ("pretrained_onnx_rl(all40-trained, NOT held out)", pretrained_rl)):
    for margin in (2,):
        t = time.time()
        s = evaluate_controller(fn, ROOT, volumes=VOLS, max_steps=50, open_world_margin=margin, max_starts_per_volume=N, seed=0)
        dt = time.time() - t
        fd = [e["final_distance"] for e in s["episodes"]]
        print(f"{name}: episodes={s['n_episodes']} exact_success={s['exact_success']:.3f} macro_success={s['macro_success']:.3f} "
              f"mean_steps={s['mean_steps']:.2f} failure_distance={s['failure_distance']:.2f} mean_final_distance={np.mean(fd):.2f} "
              f"wrong_stop={s['wrong_stop']:.3f} truncated={s['truncated']:.3f} left_area={s['left_area']:.3f} wall={dt:.1f}s ({1000*dt/s['n_episodes']:.0f} ms/episode)", flush=True)
        print("   per-volume success:", {k: round(v["exact_success"], 3) for k, v in s["per_volume"].items()}, flush=True)
