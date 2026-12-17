"""The autonomous loop. Imports the safe wrapper only; no truth anywhere.   python agent.py SPLITNAME SEED TMAX OUTDIR [empty]

At each stage position: 2 x 2 um survey (4 tiles), find lines, one close-up per line by image shift, next position.
Everything is stored with the microscope clock; measuring happens afterwards (measure_all.py) and costs no microscope time."""
import json, math, pathlib, sys, time
import numpy as np
import linefind
from safe_scope import SafeScope

SURVEY = dict(mag=1e4, focus=-12e-6, exposure=.25)
CLOSE = dict(mag=1e5, focus=-4e-7, exposure=.5)
SPACING, REACH = 7000., 985.        # nm between stage positions (whole multiple of the 1400 nm hole pitch is avoided by the jitter)


def stops(n=200):
    """One fixed list of stage positions (nm), the same for every specimen: a spiral with fixed jitter."""
    rng = np.random.default_rng(36); P = [(i, j) for i in range(-8, 9) for j in range(-8, 9)]
    P.sort(key=lambda p: (max(abs(p[0]), abs(p[1])), math.atan2(p[1], p[0])))
    return [(SPACING * i + rng.uniform(-700, 700), SPACING * j + rng.uniform(-700, 700)) for i, j in P[:n]]


def target(l, others):
    """Where on a line to look: away from its ends, bends, blobs and other lines."""
    p, z = l["xy"], l["z"]; k = len(p)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; end = np.minimum(s, s[-1] - s)
    bad = np.abs(z / np.median(z) - 1) + np.clip(1 - end / 70, 0, 1) * 2
    if len(others):
        d = np.sqrt(((p[:, None] - others[None]) ** 2).sum(-1)).min(1); bad = bad + np.clip(1 - d / 50, 0, 1) * 4
    for q in (3,):                                   # local bend over +-25 nm
        a, b = p[np.maximum(np.arange(k) - q, 0)], p[np.minimum(np.arange(k) + q, k - 1)]; bad = bad + np.hypot(*(.5 * (a + b) - p).T) / 6
    bad = bad + 99 * (np.abs(p).max(1) > REACH)
    i = int(bad.argmin()); 
    if bad[i] >= 99: return None
    a, b = p[max(i - 3, 0)], p[min(i + 3, k - 1)]
    return p[i], math.atan2(*(b - a)[::-1]) if k > 1 else float(l["th"][i]), float(bad[i])


def survey(s):
    px = None; G = None
    for j in (0, 1):
        for i in (0, 1):
            s.set({"mag": SURVEY["mag"], "obj.focus": SURVEY["focus"], "image.shift_x": (i - .5) * 1024e-9, "image.shift_y": (j - .5) * 1024e-9})
            f = s.acquire(SURVEY["exposure"]); n = f.data.shape[0]; G = np.zeros((2 * n, 2 * n), np.float32) if G is None else G
            G[j * n:j * n + n, i * n:i * n + n] = f.data / np.median(f.data); px = f.dx * 1e9
    return G, px


def run(name, seed, tmax, out, positions=None, keep_survey=False):
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True); w0 = time.time()
    log, ims = [], []; rng = np.random.default_rng(1)
    with SafeScope(name, seed=seed) as s:
        s.set({"c2": 21.0, "view.fft": 0, "exposure": SURVEY["exposure"]}); t0 = s.t
        for k, (x, y) in enumerate(positions or stops()):
            if s.t - t0 >= tmax: break
            s.set({"beam.blank": 1, "image.shift_x": 0, "image.shift_y": 0}); s.move_to(x * 1e-9, y * 1e-9); s.set("beam.blank", 0)
            G, px = survey(s); L, rim, Z = linefind.find(G, px, SURVEY["focus"] * 1e9)
            if keep_survey: np.save(out / f"{name}_survey{k:02d}.npy", G.astype(np.float16))
            log.append(dict(kind="survey", stop=k, stage=[x, y], t=s.t - t0, lines=[dict(xy=np.round(l["xy"], 1).tolist(), z=np.round(l["z"], 1).tolist(), templ=float(np.median(l["t"])), length=l["length"], peak=l["peak"]) for l in L]))
            for i in rng.permutation(len(L)):
                if s.t - t0 >= tmax: break
                o = [l["xy"] for j, l in enumerate(L) if j != i]
                q = target(L[i], np.concatenate(o) if o else np.zeros((0, 2)))
                if q is None: continue
                p, th, bad = q
                s.set({"mag": CLOSE["mag"], "obj.focus": CLOSE["focus"], "image.shift_x": float(np.clip(p[0], -1000, 1000)) * 1e-9, "image.shift_y": float(np.clip(p[1], -1000, 1000)) * 1e-9})
                f = s.acquire(CLOSE["exposure"]); ims.append(np.clip(f.data * 16, 0, 65535).astype(np.uint16))
                log.append(dict(kind="close", stop=k, line=int(i), at=[float(p[0]), float(p[1])], th=th, bad=bad, t=s.t - t0, px=f.dx * 1e9, im=len(ims) - 1))
    np.savez_compressed(out / f"{name}.npz", ims=np.array(ims, np.uint16) if ims else np.zeros((0, 512, 512), np.uint16))
    (out / f"{name}.json").write_text(json.dumps(dict(name=name, seed=seed, tmax=tmax, log=log)))
    print(name, f"stops {sum(r['kind'] == 'survey' for r in log)} lines {sum(len(r.get('lines', [])) for r in log)} close-ups {len(ims)} microscope {log[-1]['t']:.0f} s wall {time.time() - w0:.0f} s", flush=True)


if __name__ == "__main__":
    run(sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4], keep_survey="keep" in sys.argv)
