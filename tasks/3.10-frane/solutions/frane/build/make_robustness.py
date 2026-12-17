"""Robustness table runs (after the final result). Plan: ROBUSTNESS_PLAN.md, written before this ran.

Uses only NEW simulated scans (seeds 970000 and up) and public training scans. The frozen alarm network is used as it is.
Needs the organisers' package (simulator) and our scan-generation helpers, so it is NOT part of `reproduce.py`;
its saved output, results/robustness_records.json, is.

    python3 build/make_robustness.py --swarm DIR --workers 4 [--check]

DIR is the working folder that holds dl/pkg/code (organisers' simulator), work/v2/simfast.py and work/v2/sets/pub_x.npy.
"""
import argparse
import json
import math
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
TAU = {"official": 0.5036087936832458, "strict": 0.4376822103164105}
GLITCH_NM = (0.5, 1.0, 2.0, 5.0)
SEED0 = 970000
N_DMG, N_FLAT, N_CLEAN, N_ROUGH, N_PUB = 160, 120, 120, 120, 30
_G = {}


def setup(swarm):
    """Import the simulator and the alarm network once per process."""
    swarm = Path(swarm)
    sys.path[:0] = [str(HERE / "src"), str(swarm / "src"), str(swarm / "work/v2"), str(swarm / "dl/pkg/code")]
    import torch
    torch.set_num_threads(1)
    from detector import WARMUP, _models
    from linenet import Stream, channels
    import simfast
    from sim_dataset import CLASSES, EXTRA_SURFACE_KINDS, SURFACE_KINDS, generate_any_surface
    from simulator.tips import sample_tip_schedule, tip_schedule
    from simulator.twin import _background, _parachute, _pink, sample_confounders, sample_line_rate_hz
    net = _models(str(HERE / "models/phystream_v2.npz"))[0].eval()
    _G.update(locals())
    _G["swarm"] = swarm


def alarm_scores(tr, rt, pitch):
    """p_deg per line, the whole scan at once. Equals the streaming form (checked in --check)."""
    torch, channels, net, WARMUP = _G["torch"], _G["channels"], _G["net"], _G["WARMUP"]
    with torch.no_grad():
        c, _ = channels(tr, rt, None, pitch)
        s = net(torch.from_numpy(c)[None])[0, :, 0].numpy().astype(np.float64)
    p = 1 / (1 + np.exp(-np.clip(s, -60.0, 60.0) / 2.0))
    p[:WARMUP] = 0.0
    return p


def alarm_scores_stream(tr, rt, pitch):
    """Same scores, fed line by line through the streaming network (the form the organisers' harness uses).
    Used for the public training scans: the official threshold sits one float above the second-highest clean peak
    there, so a 1e-7 difference between the two forms would flip a borderline scan."""
    g = _G
    st = g["Stream"](g["net"], pitch)
    logit = np.array([float(st.step(tr[y], rt[y])[0]) for y in range(tr.shape[0])])
    p = 1 / (1 + np.exp(-np.clip(logit, -60.0, 60.0) / 2.0))
    p[:g["WARMUP"]] = 0.0
    return p


def first_alarm(p, tau):
    hit = np.flatnonzero(p >= tau)
    return int(hit[0]) if hit.size else -1


def record(cell, i, p, **meta):
    return dict(cell=cell, i=i, maxp=float(p.max()),
                trig_official=first_alarm(p, TAU["official"]), trig_strict=first_alarm(p, TAU["strict"]), **meta)


def noisy_scan(ideal, pitch, seed):
    """The twin's confounders and noise on a noise-free image. Same arithmetic as simulator.twin.simulate_scan."""
    g = _G
    conf = g["sample_confounders"](seed + 200000)
    rate = g["sample_line_rate_hz"](seed + 300000, pitch)
    drop = conf.parachute_nm_per_px * (2.0 / rate)
    ideal = ideal.astype(np.float64)
    ny, nx = ideal.shape
    rng = np.random.Generator(np.random.PCG64([int(seed + 400000), 5]))
    offsets = g["_pink"](rng, 2 * ny, conf.line_noise_nm).reshape(ny, 2)
    out = []
    for retrace in (0, 1):
        h = (g["_parachute"](ideal, drop, retrace) + g["_background"](conf, ny, nx, retrace)
             + offsets[:, retrace, None] + conf.sensor_noise_nm * rng.standard_normal((ny, nx)))
        out.append(h.astype(np.float32))
    return out[0], out[1]


def surface(kind, seed, pitch):
    return _G["generate_any_surface"](kind, seed=seed, shape=(1024, 1024), pixel_size_nm=pitch).astype(np.float32)


def damaged_images(S, cls, pitch, seed):
    """(noise-free clean image, noise-free damaged image incl. line offsets, onset line)."""
    g = _G
    sch, meta = g["sample_tip_schedule"](g["CLASSES"][cls], seed=seed + 100000, pixel_size_nm=pitch, n_lines=1024)
    zoff = np.array([s.z_offset_nm for s in sch])[:, None]
    dam = g["simfast"].dilate(S, sch, pitch).astype(np.float64) + zoff
    cln = g["simfast"].dilate(S, g["tip_schedule"]("clean", -1), pitch).astype(np.float64)
    return cln, dam, int(meta["onset_line"])


def design(i, n_kinds=6):
    """Surface kind index and pixel pitch for scan i: kinds rotate fastest, pitch alternates every cycle of kinds."""
    return i % n_kinds, 1.0 if (i // n_kinds) % 2 == 0 else 5.0


def task_dmg(i):
    g = _G
    cls, j = 1 + i % 4, i // 4
    k, pitch = design(j)
    kind, seed = g["SURFACE_KINDS"][k], SEED0 + i
    S = surface(kind, seed, pitch)
    cln, dam, onset = damaged_images(S, cls, pitch, seed)
    meta = dict(cls=cls, onset=onset, kind=kind, pitch=pitch)
    recs = []
    for w in (0, 10, 50):
        if w == 0 or cls == 1:                  # gradual blunting is gradual already
            ideal = dam
        else:
            a = np.zeros(1024)
            end = min(1024, onset + w)
            a[onset:end] = np.linspace(1 / (w + 1), w / (w + 1), end - onset)
            a[end:] = 1.0
            ideal = (1 - a[:, None]) * cln + a[:, None] * dam
        tr, rt = noisy_scan(ideal, pitch, seed)
        recs.append(record(f"A{w}", i, alarm_scores(tr, rt, pitch), **meta))
    return recs


def task_flat(i):
    g = _G
    cls, pitch = 1 + i % 4, 1.0 if (i // 4) % 2 == 0 else 5.0
    seed = SEED0 + 1000 + i
    S = np.zeros((1024, 1024), np.float32)
    _, dam, onset = damaged_images(S, cls, pitch, seed)
    tr, rt = noisy_scan(dam, pitch, seed)
    recs = [record("B_damaged", i, alarm_scores(tr, rt, pitch), cls=cls, onset=onset, kind="flat", pitch=pitch)]
    clean = g["simfast"].dilate(S, g["tip_schedule"]("clean", -1), pitch)
    tr, rt = noisy_scan(clean, pitch, seed + 7)
    recs.append(record("B_clean", i, alarm_scores(tr, rt, pitch), cls=0, onset=-1, kind="flat", pitch=pitch))
    return recs


def perturb(tr, rt, mode, rng, amp=2.0):
    tr, rt = tr.copy(), rt.copy()
    y = int(rng.integers(200, 750))
    if mode == "glitch":
        x0 = int(rng.integers(0, 700))
        tr[y, x0:x0 + 300] += amp
        rt[y, x0:x0 + 300] += amp
    elif mode == "zramp":                       # 0.02 nm per line from line y on
        ramp = (0.02 * np.arange(1024 - y, dtype=np.float32))[:, None]
        tr[y:] += ramp
        rt[y:] += ramp
    elif mode == "latdrift":                    # line k moves 0.15 * k pixels sideways
        from scipy.ndimage import shift
        for k in range(1024):
            tr[k] = shift(tr[k], 0.15 * k, order=1, mode="nearest")
            rt[k] = shift(rt[k], 0.15 * k, order=1, mode="nearest")
    return tr, rt


CLEAN_MODES = [("C0", None, 0.0)] + [(f"C1_{a:g}nm", "glitch", a) for a in GLITCH_NM] + [("C2_zramp", "zramp", 0.0), ("C2_latdrift", "latdrift", 0.0)]


def task_clean(i):
    g = _G
    k, pitch = design(i)
    kind, seed = g["SURFACE_KINDS"][k], SEED0 + 3000 + i
    S = surface(kind, seed, pitch)
    tr0, rt0 = noisy_scan(g["simfast"].dilate(S, g["tip_schedule"]("clean", -1), pitch), pitch, seed)
    recs = []
    for cell, mode, amp in CLEAN_MODES:
        tr, rt = (tr0, rt0) if mode is None else perturb(tr0, rt0, mode, np.random.default_rng([seed, 12345]), amp)
        recs.append(record(cell, i, alarm_scores(tr, rt, pitch), cls=0, onset=-1, kind=kind, pitch=pitch))
    return recs


def task_rough(i):
    g = _G
    kind, pitch = g["EXTRA_SURFACE_KINDS"][i % 4], 1.0 if (i // 4) % 2 == 0 else 5.0
    seed = SEED0 + 4000 + i
    S = surface(kind, seed, pitch)
    tr, rt = noisy_scan(g["simfast"].dilate(S, g["tip_schedule"]("clean", -1), pitch), pitch, seed)
    return [record("D_rough", i, alarm_scores(tr, rt, pitch), cls=0, onset=-1, kind=kind, pitch=pitch)]


def task_pub(i):
    """Public training scans without damage (cached copy of the training package)."""
    g = _G
    meta = json.loads((g["swarm"] / "work/v2/sets/pub_meta.json").read_text())
    x = np.load(g["swarm"] / "work/v2/sets/pub_x.npy", mmap_mode="r")
    clean = [j for j, m in enumerate(meta) if m["cls"] == 0]
    j = clean[i]
    pitch = meta[j]["pitch"]
    tr0, rt0 = np.array(x[j, 0], np.float32), np.array(x[j, 1], np.float32)
    recs = [record("E_none", i, alarm_scores_stream(tr0, rt0, pitch), cls=0, onset=-1, kind=meta[j].get("source", "public"), pitch=pitch)]
    tr, rt = perturb(tr0, rt0, "glitch", np.random.default_rng([SEED0 + 5000 + i, 12345]), 2.0)
    recs.append(record("E_glitch2nm", i, alarm_scores_stream(tr, rt, pitch), cls=0, onset=-1, kind=meta[j].get("source", "public"), pitch=pitch))
    return recs


TASKS = {"dmg": (task_dmg, N_DMG), "flat": (task_flat, N_FLAT), "clean": (task_clean, N_CLEAN),
         "rough": (task_rough, N_ROUGH), "pub": (task_pub, N_PUB)}


def work(job):
    swarm, family, i = job
    if "net" not in _G:
        setup(swarm)
    return TASKS[family][0](i)


def check(swarm):
    """Fast form equals the streaming network; our generator equals the organisers' simulate_scan."""
    setup(swarm)
    g = _G
    from linenet import Stream
    report = {}
    # 1. generator against the organisers' pipeline: same seed, same arrays
    from sim_dataset import simulate_one_scan
    diffs = []
    for n, (kind, name, pitch) in enumerate([("beads", "clean", 1.0), ("bacteria", "debris_pickup", 5.0), ("pores", "double_tip", 1.0), ("grating", "abrupt_fracture", 5.0)]):
        seed = SEED0 + 9000 + n
        scan, meta = simulate_one_scan(kind, name, pitch, seed=seed)
        cls = g["CLASSES"].index(name) if name in g["CLASSES"] else 0
        S = surface(kind, seed, pitch)
        if cls:
            _, dam, _ = damaged_images(S, cls, pitch, seed)
        else:
            dam = g["simfast"].dilate(S, g["tip_schedule"]("clean", -1), pitch)
        tr, rt = noisy_scan(dam, pitch, seed)
        diffs.append(float(max(np.abs(tr - scan["height_trace"]).max(), np.abs(rt - scan["height_retrace"]).max())))
    report["generator_max_abs_diff_nm"] = diffs
    # 2. whole-scan network against the line by line stream, one scan of each family (rough, flat, glitch included)
    gaps = []
    for fam, i in (("dmg", 1), ("dmg", 2), ("clean", 3), ("clean_glitch", 4), ("rough", 5), ("flat", 6)):
        base = {"dmg": 0, "clean": 3000, "clean_glitch": 3000, "rough": 4000, "flat": 1000}[fam]
        seed = SEED0 + base + i
        k, pitch = design(i // 4 if fam == "dmg" else i)
        if fam == "rough":
            S = surface(g["EXTRA_SURFACE_KINDS"][i % 4], seed, pitch)
        elif fam == "flat":
            S = np.zeros((1024, 1024), np.float32)
        else:
            S = surface(g["SURFACE_KINDS"][k], seed, pitch)
        if fam == "dmg" or fam == "flat":
            _, dam, _ = damaged_images(S, 1 + i % 4, pitch, seed)
        else:
            dam = g["simfast"].dilate(S, g["tip_schedule"]("clean", -1), pitch)
        tr, rt = noisy_scan(dam, pitch, seed)
        if fam == "clean_glitch":
            tr, rt = perturb(tr, rt, "glitch", np.random.default_rng([seed, 12345]), 2.0)
        p = alarm_scores(tr, rt, pitch)
        st = Stream(g["net"], pitch)
        logit = np.array([float(st.step(tr[y], rt[y])[0]) for y in range(1024)])   # every line must be fed, also the warm-up ones
        q = 1 / (1 + np.exp(-np.clip(logit, -60.0, 60.0) / 2))
        q[:g["WARMUP"]] = 0.0
        gaps.append(float(np.abs(p - q).max()))
    report["stream_vs_whole_scan_max_abs_diff"] = gaps
    print(json.dumps(report, indent=1))
    ok = max(report["generator_max_abs_diff_nm"]) < 1e-3 and max(gaps) < 1e-4
    print("CHECK", "PASSED" if ok else "FAILED")
    return report, ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--swarm", required=True)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--only", default="")
    ap.add_argument("--n", type=int, default=0, help="smoke test: scans per family")
    ap.add_argument("--out", default=str(HERE / "results/robustness_records.json"))
    a = ap.parse_args()
    if a.check:
        report, ok = check(a.swarm)
        Path(HERE / "results/robustness_checks.json").write_text(json.dumps(dict(report, passed=bool(ok)), indent=1) + "\n")
        sys.exit(0 if ok else 1)
    fams = [f for f in TASKS if not a.only or f in a.only.split(",")]
    jobs = [(a.swarm, f, i) for f in fams for i in range(a.n or TASKS[f][1])]
    t0, recs = time.time(), []
    with ProcessPoolExecutor(a.workers) as ex:
        for n, r in enumerate(ex.map(work, jobs, chunksize=1)):
            recs += r
            if n % 20 == 0:
                print(f"{n}/{len(jobs)} scans, {time.time() - t0:.0f} s", flush=True)
    out = dict(plan="ROBUSTNESS_PLAN.md", tau=TAU, seed0=SEED0, records=recs)
    Path(a.out).write_text(json.dumps(out) + "\n")
    print("saved", a.out, len(recs), "records,", f"{time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
