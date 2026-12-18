"""3.25 SEM-FASTGym headroom: (1) oracle controller (knows optimum) under the same evaluate_controller scorer,
(2) metric ceiling: on how many local volumes does the argmax of a training-free sharpness metric over the full
recorded 7x7x7 grid sit exactly at the expert optimum (0,0,0)? A training-free search cannot beat that ceiling."""
import sys, time
import numpy as np, cv2
REPO = str(__import__("pathlib").Path(__file__).resolve().parent.parent / "ext" / "SEM-FASTGym")
sys.path.insert(0, REPO)
from sem_fastgym import evaluate_controller, SEMSimulator
ROOT = REPO + "/data/sem_fastgym_v1"; VOLS = ["vol_01", "vol_02", "vol_05", "vol_09"]
N = int(sys.argv[1]) if len(sys.argv) > 1 else 128

def oracle(sim):
    rz, rx, ry = sim._start_offset          # privileged: offset from the expert optimum
    sim.step(-rz, 0, 0) if rz else None
    if not sim.done and rx: sim.step(0, -rx, 0)
    if not sim.done and ry: sim.step(0, 0, -ry)
    sim.stop()

def oracle_unit(sim):   # same but one lattice step per acquisition (step size the RL agent uses)
    while not sim.done and sim._pos_offset != (0, 0, 0):
        p = sim._pos_offset; a = int(np.argmax(np.abs(p))); mv = [0, 0, 0]; mv[a] = -int(np.sign(p[a])); sim.step(*mv)
    sim.stop()

t = time.time()
for name, fn in (("oracle_jump", oracle), ("oracle_unit_steps", oracle_unit)):
    s = evaluate_controller(fn, ROOT, volumes=VOLS, max_steps=50, open_world_margin=2, max_starts_per_volume=N, seed=0)
    print(f"{name}: episodes={s['n_episodes']} exact_success={s['exact_success']:.3f} mean_steps={s['mean_steps']:.2f}", flush=True)

def m_lapvar(im, s): return cv2.Laplacian(cv2.GaussianBlur(im, (0, 0), s), cv2.CV_64F).var()
def m_tenengrad(im, s):
    g = cv2.GaussianBlur(im, (0, 0), s); gx = cv2.Sobel(g, cv2.CV_64F, 1, 0); gy = cv2.Sobel(g, cv2.CV_64F, 0, 1); return (gx**2 + gy**2).mean()
def m_hf_fft(im, s):
    F = np.abs(np.fft.fftshift(np.fft.fft2(im.astype(float) - im.mean()))); h, w = F.shape; yy, xx = np.mgrid[:h, :w]
    r = np.hypot(yy - h/2, xx - w/2); return F[(r > h * 0.05 * s) & (r < h * 0.4)].sum() / F.sum()
def m_normvar(im, s): g = cv2.GaussianBlur(im, (0, 0), s).astype(float); return g.var() / max(g.mean(), 1e-9)
METRICS = {f"{n}_s{s}": (f, s) for n, f in (("lapvar", m_lapvar), ("tenengrad", m_tenengrad), ("fft_hf", m_hf_fft), ("normvar", m_normvar)) for s in (1.0, 2.0, 3.0)}
hits = {k: [] for k in METRICS}; d1 = {k: [] for k in METRICS}
for v in VOLS:
    sim = SEMSimulator(ROOT, volume_ids=[v]) if 'volume_ids' in SEMSimulator.__init__.__code__.co_varnames else SEMSimulator(ROOT, volume_id=v)
    sim.reset(volume_id=v, start=(0, 0, 0))
    gi = sim._grid_images; offs = gi.offsets(); imgs = [gi.image(o) for o in offs]
    for k, (f, s) in METRICS.items():
        vals = np.array([f(im, s) for im in imgs]); o = offs[int(vals.argmax())]
        hits[k].append(o == (0, 0, 0)); d1[k].append(sum(map(abs, o)))
print("metric ceiling: argmax over the full recorded grid == expert optimum, per volume", VOLS)
for k in METRICS: print(f"  {k:16s} hits={sum(hits[k])}/{len(VOLS)} L1 of argmax={d1[k]}")
print(f"wall {time.time()-t:.1f}s")
