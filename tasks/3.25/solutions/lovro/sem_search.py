"""3.25 SEM-FASTGym: training-free search controllers on the baseline's own sharpness metric.

Same scorer and split as scripts_local/sem_bench.py: evaluate_controller on vol_01/02/05/09 (fold-0 held-out),
max_steps=50, open_world_margin=2, seed=0, N random starts per volume (N=None -> every recorded start).
Metric = variance of Laplacian after Gaussian blur sigma=2, exactly the hill-climb baseline's metric (not re-selected).
These controllers have no trained parameters, so every volume is held-out for them.

Usage (from gyms-data/): .venv/bin/python scripts_local/sem_search.py 128 [coord|gp|both]
"""
import sys, time
import numpy as np, cv2
REPO = str(__import__("pathlib").Path(__file__).resolve().parent.parent / "ext" / "SEM-FASTGym")
sys.path.insert(0, REPO)
from sem_fastgym import evaluate_controller
ROOT = REPO + "/data/sem_fastgym_v1"; VOLS = ["vol_01", "vol_02", "vol_05", "vol_09"]


def sharp(img):
    return float(cv2.Laplacian(cv2.GaussianBlur(img, (0, 0), 2.0), cv2.CV_64F).var())


class Probe:
    """Caches sharpness by episode-relative lattice point; each new point costs one acquisition."""
    def __init__(self, sim):
        self.sim, self.f = sim, {(0, 0, 0): sharp(sim.image)}

    def __call__(self, p):
        p = tuple(int(v) for v in p)
        if p not in self.f:
            img, done, _ = self.sim.move_to(*p)
            if done:
                return None
            self.f[p] = sharp(img)
        return self.f[p]

    def best(self):
        return max(self.f, key=self.f.get)

    def finish(self):
        b = self.best()
        if not self.sim.done:
            if self.sim.rel_pos != b:
                self.sim.move_to(*b)
            if not self.sim.done:
                self.sim.stop()


def allowed(p, best):
    """Safety gate. The optimum is within rel [-3,3]; rel [-2,2] can never leave the open area (abs <= 5).
    Allow |r|=3 on an axis only when the current best already sits at >=2 on that side."""
    for a in range(3):
        if abs(p[a]) > 3:
            return False
        if abs(p[a]) == 3 and not (np.sign(best[a]) == np.sign(p[a]) and abs(best[a]) >= 2):
            return False
    return True


def coord_scan(sim, rounds=2):
    """Coordinate-wise exhaustive line scans (z, x, y), centred on the running best, then jump to best and stop."""
    pr = Probe(sim)
    for _ in range(rounds):
        for a in (0, 1, 2):
            c = list(pr.best())
            changed = True
            while changed:   # extend scan while the best sits on the scan edge
                changed = False
                c = list(pr.best())
                for d in range(-2, 3):
                    q = list(c); q[a] = c[a] + d
                    if allowed(q, pr.best()) and tuple(q) not in pr.f:
                        if sim.steps >= sim.max_steps - 1 or pr(q) is None:
                            return pr.finish()
                        changed = True
                if pr.best()[a] == c[a]:
                    break
    pr.finish()


GRID = np.array([(z, x, y) for z in range(-3, 4) for x in range(-3, 4) for y in range(-3, 4)], float)


def gp_bo(sim, ell=1.5, kappa=2.0, noise=1e-3, budget=45, verify=False):
    """GP-UCB over the 7^3 relative lattice on standardised log-sharpness (RBF, fixed a-priori hyperparameters).
    Initial design: start + 6 axis points at +-2. Stop when no unsampled allowed point has UCB above the best."""
    pr = Probe(sim)
    for a in range(3):
        for s in (-2, 2):
            q = [0, 0, 0]; q[a] = s
            if pr(q) is None:
                return pr.finish()
    while sim.steps < min(budget, sim.max_steps - 1):
        P = np.array(list(pr.f), float); y = np.log(np.array(list(pr.f.values())))
        mu0, sd0 = y.mean(), y.std() + 1e-9; yn = (y - mu0) / sd0
        K = np.exp(-((P[:, None] - P[None]) ** 2).sum(-1) / (2 * ell ** 2)) + noise * np.eye(len(P))
        L = np.linalg.cholesky(K); alpha = np.linalg.solve(L.T, np.linalg.solve(L, yn))
        Ks = np.exp(-((GRID[:, None] - P[None]) ** 2).sum(-1) / (2 * ell ** 2))
        mu = Ks @ alpha; v = np.linalg.solve(L, Ks.T); sd = np.sqrt(np.maximum(1 - (v ** 2).sum(0), 1e-12))
        ucb = mu + kappa * sd
        best = pr.best(); ybest = yn.max()
        order = np.argsort(-ucb)
        nxt = None
        for i in order:
            p = tuple(int(t) for t in GRID[i])
            if p in pr.f or not allowed(p, best):
                continue
            nxt = (p, ucb[i]); break
        if nxt is None or nxt[1] < ybest:
            if verify:   # local-max check: probe unsampled allowed lattice neighbours of the best point
                nb = [tuple(best[k] + (d if k == a else 0) for k in range(3)) for a in range(3) for d in (-1, 1)]
                nb = [q for q in nb if q not in pr.f and allowed(q, best)]
                if nb and sim.steps < min(budget, sim.max_steps - 1):
                    if pr(nb[0]) is None:
                        return pr.finish()
                    continue
            break
        if pr(nxt[0]) is None:
            return pr.finish()
    pr.finish()


if __name__ == "__main__":
    import argparse, functools
    ap = argparse.ArgumentParser()
    ap.add_argument("n"); ap.add_argument("which", nargs="?", default="both")
    ap.add_argument("--vols", default=",".join(VOLS), help="dev = vol_03,vol_06,vol_08,vol_10 (fold-0 train)")
    ap.add_argument("--ell", type=float, default=1.5); ap.add_argument("--kappa", type=float, default=2.0)
    ap.add_argument("--verify", action="store_true")
    a = ap.parse_args()
    N = None if a.n == "all" else int(a.n)
    vols = a.vols.split(",")
    ctrls = {"coord_scan": coord_scan,
             f"gp_ucb_bo(ell={a.ell},kappa={a.kappa},verify={a.verify})": functools.partial(gp_bo, ell=a.ell, kappa=a.kappa, verify=a.verify)}
    if a.which == "coord": ctrls = dict(list(ctrls.items())[:1])
    if a.which == "gp": ctrls = dict(list(ctrls.items())[1:])
    for name, fn in ctrls.items():
        t = time.time()
        s = evaluate_controller(fn, ROOT, volumes=vols, max_steps=50, open_world_margin=2, max_starts_per_volume=N, seed=0)
        dt = time.time() - t
        fd = [e["final_distance"] for e in s["episodes"]]
        print(f"{name} vols={vols}: episodes={s['n_episodes']} exact_success={s['exact_success']:.3f} mean_steps={s['mean_steps']:.2f} "
              f"mean_final_distance={np.mean(fd):.2f} wrong_stop={s['wrong_stop']:.3f} truncated={s['truncated']:.3f} "
              f"left_area={s['left_area']:.3f} wall={dt:.1f}s ({1000*dt/s['n_episodes']:.0f} ms/episode)", flush=True)
        print("   per-volume success:", {k: round(v["exact_success"], 3) for k, v in s["per_volume"].items()}, flush=True)
