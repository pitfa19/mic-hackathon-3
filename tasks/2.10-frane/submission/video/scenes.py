"""Render one clip per storyboard shot into clips/ for task 2.10 (SIMULATION ONLY).
    uv run --with matplotlib --with numpy --with scipy python3 scenes.py
    uv run --with matplotlib --with numpy --with scipy python3 scenes.py bending --still
"""
import json, os, pathlib, subprocess, sys
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(v, "2")

HERE = pathlib.Path(__file__).resolve().parent
TASK = HERE.parents[1]
ROOT = TASK.parents[1]
SOL = TASK / "solutions/frane"

sys.path.insert(0, str(ROOT / "shared/submission-kit"))
sys.path.insert(0, str(SOL))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np

import mic3style as S
S.use("video")
C = S.PALETTE
FPS = S.VIDEO["fps"]
W, H = S.VIDEO["width"], S.VIDEO["height"]
OUT = HERE / "clips"

from twin import TwinParams, Programme, simulate, scan, surface, raster, level_lines, unwarp, FOV, STAGE, HOLDER, HEAD, FRAME
from estimators import CFG, Linear, f_bank
from worlds import make_world, calibration, remount, tests, interp

J = json.loads((SOL / "programmes.json").read_text())
SUMMARY = json.loads((SOL / "results/final_summary.json").read_text())
DIAG = json.loads((SOL / "results/diagnose.json").read_text())

ease = lambda t, a, b: float(np.clip((t - a) / max(b - a, 1e-6), 0, 1)) ** 2 * (3 - 2 * float(np.clip((t - a) / max(b - a, 1e-6), 0, 1)))
NOTE = "Simulation only · 6-part AFM thermal twin (twin.py)"

def prog(d):
    return Programme.ramp_hold_cool(d["mode"], d["value"], d["t_heat"], d["t_hold"], d["t_cool"], d["t_after"])

# Precompute Run 1 and one test world once
PR1 = prog(J["run_1"])
SIM1 = simulate(TwinParams(), PR1, seed=1)
H0 = PR1.phases["hold"][0]
REF = surface(*raster()[1:])
RAW1, DRIFT1 = scan(SIM1, H0)
LV1 = level_lines(RAW1)

rng_w = np.random.default_rng([3000, 1])
_pw, _ = make_world(rng_w); _cal = calibration(_pw, rng_w); _qw = remount(_pw, rng_w)
_T = tests(_qw, rng_w)[0]; _m = Linear(f_bank, _cal["V3"], CFG); _t0 = _T["prog"].starts["hold early"]
_tt = _t0 + raster()[0]; IMG_W, _ = scan(dict(t=_T["t"], drift=_T["truth"]), _t0)
_pred = _m.predict(_T["sensors"])
_e1 = (interp(_T["t"], _pred, _tt.ravel()) - interp(_T["t"], _pred, np.array([_t0]))).reshape(_tt.shape + (3,))
CORR_W = unwarp(IMG_W, _e1)
CORR_W = CORR_W - np.nanmedian(CORR_W - REF)
ERR_RAW_W = float(np.sqrt(np.nanmean((level_lines(IMG_W) - level_lines(REF)) ** 2)))
ERR_CORR_W = float(np.sqrt(np.nanmean((CORR_W - REF) ** 2)))


def page(title, sub="", note=NOTE):
    f = plt.figure()
    f.text(0.06, 0.915, title, fontsize=44, fontweight="bold", va="center", color=C["ink"])
    s = f.text(0.06, 0.845, sub, fontsize=27, color=C["muted"], va="center")
    f.text(0.94, 0.032, note, fontsize=19, color=C["muted"], ha="right")
    return f, s


def draw_circles(ax):
    th = np.linspace(0, 2 * np.pi, 40)
    for cx in (220, 500, 780):
        for cy in (220, 500, 780):
            ax.plot(cx + 55 * np.cos(th), cy + 55 * np.sin(th), color="w", lw=1.2, ls=":")


# 1. PROBLEM: Stage steady, hidden parts still warming
def problem(T):
    f, _ = page("A steady stage does not stop drift (simulation)",
                "Run 1: heated at 5 K/min to +15 K, then held for 40 min")
    ax = f.add_axes([0.09, 0.16, 0.56, 0.58])
    t_m = SIM1["t"] / 60.0
    h_m = [x / 60.0 for x in PR1.phases["hold"]]
    ax.axvspan(*h_m, color="#edf2f7", zorder=0)
    ax.text(24, 16.3, "True temperature hold (stage within 0.02 K)", fontsize=22, color=C["muted"], ha="center")
    specs = [(STAGE, "Stage", C["negative"]), (HOLDER, "Holder", C["highlight"]),
             (HEAD, "Head", C["ours"]), (FRAME, "Frame", C["muted"])]
    lines = [ax.plot([], [], color=col, lw=4.5, label=nm)[0] for _, nm, col in specs]
    ax.set_xlim(0, 58); ax.set_ylim(-0.5, 17.8)
    ax.set_xlabel("Time (min)"); ax.set_ylabel("Temp. rise (K)")
    ax.legend(loc="center right", frameon=False, fontsize=23, bbox_to_anchor=(0.98, 0.36))

    # Right callout box (never overlaps plot!)
    box = f.add_axes([0.69, 0.18, 0.25, 0.56]); box.axis("off")
    box.add_patch(FancyBboxPatch((0.02, 0.05), 0.96, 0.90, boxstyle="round,pad=0.04",
                                 fc="#f7f9fc", ec=C["grid"], lw=2, transform=box.transAxes))
    h_txt = box.text(0.50, 0.80, "First 10 min\nof the hold", ha="center", va="center", fontsize=28, fontweight="bold", color=C["ink"], alpha=0)
    vals = [
        box.text(0.50, 0.58, "X: +87 nm", ha="center", va="center", fontsize=38, fontweight="bold", color=C["ours"], alpha=0),
        box.text(0.50, 0.40, "Y: +50 nm", ha="center", va="center", fontsize=38, fontweight="bold", color=C["highlight"], alpha=0),
        box.text(0.50, 0.22, "Z: +182 nm", ha="center", va="center", fontsize=38, fontweight="bold", color=C["negative"], alpha=0),
    ]

    def up(t):
        k = max(2, int(ease(t, 0.4, 8.0) * len(t_m)))
        for ln, (idx, _, _) in zip(lines, specs):
            ln.set_data(t_m[:k], SIM1["T"][:k, idx])
        h_txt.set_alpha(ease(t, 3.0, 4.0))
        vals[0].set_alpha(ease(t, 4.2, 5.2))
        vals[1].set_alpha(ease(t, 5.2, 6.2))
        vals[2].set_alpha(ease(t, 6.2, 7.2))
    return f, up, 8.5


# 2. BENDING IMAGE ANIMATION (built on scan_bending.mp4, 1080p zero overlap)
def bending(T):
    f, _ = page("The stage is steady. The image still bends. (simulation)",
                "512 s raster scan starting when the stage hits +15 K · dotted circles: true pillar positions")
    L0 = (-3, 24)
    ax0 = f.add_axes([0.05, 0.16, 0.26, 0.56])
    ax1 = f.add_axes([0.35, 0.16, 0.26, 0.56])
    ax2 = f.add_axes([0.67, 0.18, 0.27, 0.52])

    for a, ttl in [(ax0, "True surface"), (ax1, "What the AFM records")]:
        a.set_title(ttl, fontsize=28, pad=12, fontweight="bold")
        a.set_xticks([0, 500, 1000]); a.set_yticks([0, 500, 1000])
        a.set_xlabel("x (nm)", fontsize=22); a.grid(False)
        for sp in a.spines.values(): sp.set_visible(False)
    ax0.set_ylabel("y (nm), scanned top to bottom", fontsize=22)
    ax1.set_yticklabels([])

    ax0.imshow(REF, extent=[0, FOV, FOV, 0], cmap="viridis", vmin=L0[0], vmax=L0[1])
    draw_circles(ax0)
    buf = np.full_like(LV1, np.nan)
    im1 = ax1.imshow(buf, extent=[0, FOV, FOV, 0], cmap="viridis", vmin=L0[0], vmax=L0[1])
    draw_circles(ax1)
    scan_line = ax0.axhline(0, color="white", lw=2.2)
    tip_path, = ax0.plot([], [], color=C["negative"], lw=3.0)

    tl = raster()[0][:, 0] / 60.0
    cols = [C["ours"], C["highlight"], C["good"]]
    for j in range(3):
        ax2.plot(tl, DRIFT1[:, 0, j], color=cols[j], alpha=0.22, lw=3)
    d_lines = [ax2.plot([], [], color=cols[j], lw=4.5, label=f"{'XYZ'[j]} drift")[0] for j in range(3)]
    ax2.set_xlim(0, 8.8); ax2.set_ylim(-5, 200)
    ax2.set_xlabel("Minutes into hold", fontsize=22); ax2.set_ylabel("Drift (nm)", fontsize=22)
    ax2.legend(loc="upper left", frameon=False, fontsize=22)
    stage_t = SIM1["T"][int(H0):int(H0) + 513, STAGE]
    ti = ax2.set_title("Stage: 15.0 K above room", fontsize=26, color=C["negative"], fontweight="bold", pad=12)
    shift_txt = f.text(0.48, 0.085, "Bottom pillar shifted +86 nm in X", fontsize=25, fontweight="bold",
                       color=C["negative"], ha="center", alpha=0)

    def up(t):
        frac = ease(t, 0.3, 12.2)
        idx = min(127, int(frac * 127))
        cur = np.full_like(LV1, np.nan)
        cur[:idx + 1] = LV1[:idx + 1]
        im1.set_data(cur)
        y_pos = idx * FOV / 128.0
        scan_line.set_ydata([y_pos, y_pos])
        xs = np.arange(128) * FOV / 128.0
        tip_path.set_data(xs - DRIFT1[idx, :, 0], y_pos - DRIFT1[idx, :, 1])
        for j in range(3):
            d_lines[j].set_data(tl[:idx + 1], DRIFT1[:idx + 1, 0, j])
        ti.set_text(f"Stage: {stage_t[int(tl[idx] * 60)]:.1f} K above room")
        shift_txt.set_alpha(ease(t, 11.2, 12.4))
    return f, up, 12.6


# 3. DIAGNOSIS: Why old two-lag failed on holds
def diagnosis(T):
    f, _ = page("Why the old two-lag method failed on holds (simulation)",
                "Old simulator: rescan height error (nm) on true temperature holds C1 and C2",
                "Source: results/diagnose.json (old simulator, development data)")
    ax = f.add_axes([0.11, 0.19, 0.80, 0.54])
    labels = ["1 power run\n(old recipe)", "2 power runs\n(more of the same)", "1 power +\n1 temp. run"]
    c1 = [DIAG["A only (old recipe) | two-lag (0.5, 4)"]["C1"][0],
          DIAG["A + second power run | two-lag (0.5, 4)"]["C1"][0],
          DIAG["A + one temperature run | two-lag (0.5, 2)"]["C1"][0]]
    c2 = [DIAG["A only (old recipe) | two-lag (0.5, 4)"]["C2"][0],
          DIAG["A + second power run | two-lag (0.5, 4)"]["C2"][0],
          DIAG["A + one temperature run | two-lag (0.5, 2)"]["C2"][0]]
    x = np.arange(3); w = 0.32
    cols1 = [C["negative"], C["negative"], C["good"]]
    cols2 = ["#e68390", "#e68390", "#68cca7"]
    b1 = ax.bar(x - w / 2, [0] * 3, w, color=cols1, label="Hold C1")
    b2 = ax.bar(x + w / 2, [0] * 3, w, color=cols2, label="Hold C2")
    t1 = [ax.text(xi - w / 2, 0.1, "", ha="center", va="bottom", fontsize=28, fontweight="bold") for xi in x]
    t2 = [ax.text(xi + w / 2, 0.1, "", ha="center", va="bottom", fontsize=28, fontweight="bold") for xi in x]
    ax.set_xticks(x, labels, fontsize=27, color=C["ink"])
    ax.set_ylim(0, 5.5); ax.set_ylabel("Rescan error (nm)")
    ax.axhline(2.42, color=C["muted"], ls="--", lw=2.5)
    ax.text(2.45, 2.52, "Instant map baseline (2.4 nm)", fontsize=22, color=C["muted"], ha="right")
    ax.legend(frameon=False, fontsize=25, loc="upper right")
    msg = f.text(0.51, 0.085, "One power run learns a power-only shortcut; one temperature run breaks it.",
                 fontsize=26, fontweight="bold", color=C["ink"], ha="center", alpha=0)

    def up(t):
        starts = [0.6, 3.2, 6.0]
        for i in range(3):
            k = ease(t, starts[i], starts[i] + 1.4)
            h1, h2 = c1[i] * k, c2[i] * k
            b1[i].set_height(h1); b2[i].set_height(h2)
            t1[i].set_y(h1 + 0.12); t1[i].set_text(f"{h1:.2f}" if k > 0.05 else "")
            t2[i].set_y(h2 + 0.12); t2[i].set_text(f"{h2:.2f}" if k > 0.05 else "")
        msg.set_alpha(ease(t, 7.6, 8.6))
    return f, up, 8.8


# 4. APPROACH: 6-part twin -> slow-lag bank -> calibration + re-visits
def approach(T):
    f, _ = page("Approach: slow-lag sensor bank (simulation)",
                "Predict 3D drift without knowing the instrument's hidden parameters",
                "Sources: twin.py, estimators.py, PLAN.md")
    ax = f.add_axes([0.04, 0.14, 0.92, 0.64]); ax.set_xlim(0, 100); ax.set_ylim(0, 60); ax.axis("off")

    boxes = [
        (3, 33, 21, 20, "#f2f6fb", C["baseline"], "1. 6-part AFM twin", "Heater, stage, holder,\nsample, head, frame\n(7 physics checks pass)"),
        (28, 33, 21, 20, "#eef5fe", C["ours"], "2. 4 holder sensors", "Read every 1 s\n+ 6 slow causal echoes\n(10 s to 2 h) of mean"),
        (53, 33, 21, 20, "#fef7ec", C["highlight"], "3. Calibration", "3 one-hour runs\non that instrument\n(ridge linear weights)"),
        (78, 33, 20, 20, "#edf9f4", C["good"], "4. Optional fusion", "Reference feature\nre-visited every 64 s\nupdates weights live"),
    ]
    artists = []
    for (x0, y0, bw, bh, fc, ec, head, body) in boxes:
        p = FancyBboxPatch((x0, y0), bw, bh, boxstyle="round,pad=0.8", fc=fc, ec=ec, lw=3.5, alpha=0)
        ax.add_patch(p)
        th = ax.text(x0 + bw / 2, y0 + bh - 4.2, head, ha="center", va="center", fontsize=25, fontweight="bold", color=C["ink"], alpha=0)
        tb = ax.text(x0 + bw / 2, y0 + 7.2, body, ha="center", va="center", fontsize=21, color=C["ink"], alpha=0, linespacing=1.35)
        artists.append((p, th, tb))

    arrows = [ax.annotate("", xy=(x2, 43), xytext=(x1, 43),
                          arrowprops=dict(arrowstyle="->,head_width=0.5,head_length=0.7", color=C["muted"], lw=4), alpha=0)
              for x1, x2 in [(24.5, 27.5), (49.5, 52.5), (74.5, 77.5)]]

    bot = FancyBboxPatch((8, 6), 84, 17, boxstyle="round,pad=0.8", fc="#f8f9fb", ec=C["ink"], lw=2.5, alpha=0)
    ax.add_patch(bot)
    bot_t = ax.text(50, 14.5,
                    "Frozen test (run once, SHA-256 seed): 40 random simulated instruments (±30% params,\n"
                    "random sensor positions/offsets, room swings, extra unknown part in 24/40, sample re-mounted)",
                    ha="center", va="center", fontsize=22, color=C["ink"], alpha=0, linespacing=1.4)

    def up(t):
        for i, (p, th, tb) in enumerate(artists):
            a = ease(t, 0.5 + 2.0 * i, 1.7 + 2.0 * i)
            p.set_alpha(a); th.set_alpha(a); tb.set_alpha(a)
            if i > 0:
                arrows[i - 1].set_alpha(a)
        a_b = ease(t, 8.8, 10.0)
        bot.set_alpha(a_b); bot_t.set_alpha(a_b)
    return f, up, 10.4


# 5. UNWARP: Correcting one recorded simulated image
def unwarp_shot(T):
    f, _ = page("Unwarping a bent scan with four sensors (simulation)",
                "One simulated test instrument after sample re-mounting · dotted circles: true pillar positions",
                "Source: paper/figures/make.py (seed 3000, world 1)")
    L0 = (-3, 24)
    panels = [
        ("Reference surface", REF),
        (f"Recorded (levelled)\nRMSE {ERR_RAW_W:.1f} nm", level_lines(IMG_W)),
        (f"Corrected: 4 sensors only\nRMSE {ERR_CORR_W:.1f} nm", CORR_W),
    ]
    ims, titles = [], []
    for k, (ttl, z) in enumerate(panels):
        ax = f.add_axes([0.07 + 0.295 * k, 0.16, 0.26, 0.56])
        im = ax.imshow(z, extent=[0, FOV, FOV, 0], cmap="viridis", vmin=L0[0], vmax=L0[1], alpha=0)
        draw_circles(ax)
        ti = ax.set_title(ttl, fontsize=27, fontweight="bold", pad=12, alpha=0,
                          color=C["ours"] if k == 2 else (C["negative"] if k == 1 else C["ink"]))
        ax.set_xticks([0, 500, 1000]); ax.set_yticks([0, 500, 1000])
        ax.set_xlabel("x (nm)", fontsize=21); ax.grid(False)
        if k == 0: ax.set_ylabel("y (nm)", fontsize=21)
        else: ax.set_yticklabels([])
        for sp in ax.spines.values(): sp.set_visible(False)
        ims.append(im); titles.append(ti)

    def up(t):
        for k in range(3):
            a = ease(t, 0.4 + 2.4 * k, 1.8 + 2.4 * k)
            ims[k].set_alpha(a); titles[k].set_alpha(a)
    return f, up, 7.6


# 6. RESULT: 40 random simulated instruments, early temperature hold
def result(T):
    f, _ = page("40 random simulated instruments, 160 early holds (simulation)",
                "Mean 3D drift RMSE during a 512 s scan (nm, log scale) · frozen test scored once",
                "Source: results/final_summary.json (FREEZE.txt SHA-256 12e27b09)")
    ax = f.add_axes([0.30, 0.17, 0.58, 0.58])
    L = SUMMARY["levels_D3_nm"]["temperature|hold early"]
    rows = [
        ("none", "No correction", C["baseline"]),
        ("instant V3", "Instant sensor map", C["baseline"]),
        ("revisits live", "Re-visits only, live", C["baseline"]),
        ("old two-lag P1", "Old two-lag (1 power run)", C["baseline"]),
        ("bank V3", "Ours: sensors only", C["highlight"]),
        ("fused bank V3 live", "Ours: sensors + re-visits", C["ours"]),
    ]
    bars, txts = [], []
    for i, (k, lbl, col) in enumerate(rows):
        v = L[k]["mean"]
        b = ax.barh(i, 1.0, height=0.58, color=col)[0]
        big = k in ("bank V3", "fused bank V3 live")
        tx = ax.text(1.0, i, "", va="center", fontsize=42 if big else 30,
                     fontweight="bold" if big else "normal", color=col if big else C["ink"])
        bars.append((b, tx, v, k))
    ax.set_xscale("log"); ax.set_xlim(1.0, 260)
    ax.set_yticks(range(len(rows)), [r[1] for r in rows], fontsize=28, color=C["ink"])
    ax.invert_yaxis(); ax.set_xlabel("3D drift RMSE (nm, log scale, lower is better)", fontsize=25)
    ax.grid(axis="y", visible=False)
    badge = f.text(0.89, 0.30, "Better in\n160 / 160\ncases vs none", ha="center", va="center",
                   fontsize=28, fontweight="bold", color=C["good"], alpha=0,
                   bbox=dict(boxstyle="round,pad=0.4", fc="#edf9f4", ec=C["good"], lw=2.5))

    def up(t):
        for i, (b, tx, v, k) in enumerate(bars):
            frac = ease(t, 0.5 + 1.4 * i, 1.9 + 1.4 * i)
            val = float(np.exp(np.log(1.0) + (np.log(v) - np.log(1.0)) * frac))
            b.set_width(max(val, 1.0))
            tx.set_x(val * 1.12)
            if frac > 0.05:
                tx.set_text(f"{val:.0f} nm" if v >= 40 else f"{val:.1f} nm")
            else:
                tx.set_text("")
        badge.set_alpha(ease(t, 9.2, 10.4))
    return f, up, 11.0


# 7. LOSSES: Uncalibrated twin (207 nm) & Late hold (+15 min, 10/160 worse)
def losses(T):
    f, _ = page("Where it loses (simulation)",
                "Uncalibrated twin fails completely · 15 min into a hold, a 2-point line beats sensors",
                "Source: results/final_summary.json (40 random simulated instruments)")
    L_e = SUMMARY["levels_D3_nm"]["temperature|hold early"]
    L_l = SUMMARY["levels_D3_nm"]["temperature|hold late"]

    ax1 = f.add_axes([0.08, 0.21, 0.38, 0.50])
    v1 = [L_e["kalman nominal"]["mean"], L_e["none"]["mean"], L_e["kalman refit V3"]["mean"], L_e["bank V3"]["mean"]]
    c1 = [C["negative"], C["baseline"], C["muted"], C["ours"]]
    b1 = ax1.bar(range(4), [0] * 4, 0.6, color=c1)
    t1 = [ax1.text(i, 4, "", ha="center", va="bottom", fontsize=28, fontweight="bold",
                   color=C["negative"] if i == 0 else C["ink"]) for i in range(4)]
    ax1.set_xticks(range(4), ["Uncal.\ntwin", "No\ncorr.", "Calib.\nKalman", "Ours\n(bank)"], fontsize=23)
    ax1.set_ylim(0, 250); ax1.set_ylabel("3D error (nm)"); ax1.set_title("Early hold: guessed twin loses", fontsize=27, fontweight="bold", pad=12)

    ax2 = f.add_axes([0.55, 0.21, 0.39, 0.50])
    v2 = [L_l["none"]["mean"], L_l["bank V3"]["mean"], L_l["rate ends"]["mean"]]
    c2 = [C["baseline"], C["negative"], C["good"]]
    b2 = ax2.bar(range(3), [0] * 3, 0.56, color=c2)
    t2 = [ax2.text(i, 0.4, "", ha="center", va="bottom", fontsize=28, fontweight="bold",
                   color=c2[i] if i > 0 else C["ink"]) for i in range(3)]
    ax2.set_xticks(range(3), ["No\ncorr.", "Ours:\nsensors", "End-to-end\nline"], fontsize=23)
    ax2.set_ylim(0, 19); ax2.set_ylabel("3D error (nm)"); ax2.set_title("+15 min hold: little drift left", fontsize=27, fontweight="bold", pad=12)
    warn = ax2.text(1.5, 13.5, "10 of 160 cases\nworse than none\n(14.7% median left)", ha="center", va="center",
                    fontsize=23, fontweight="bold", color=C["negative"], alpha=0,
                    bbox=dict(boxstyle="round,pad=0.35", fc="#fff0f2", ec=C["negative"], lw=2))

    def up(t):
        for i in range(4):
            h = v1[i] * ease(t, 0.5 + 1.0 * i, 1.7 + 1.0 * i)
            b1[i].set_height(h); t1[i].set_y(h + 5); t1[i].set_text(f"{h:.0f}" if h > 10 else (f"{h:.1f}" if h > 0.3 else ""))
        for i in range(3):
            h = v2[i] * ease(t, 5.2 + 1.2 * i, 6.4 + 1.2 * i)
            b2[i].set_height(h); t2[i].set_y(h + 0.4); t2[i].set_text(f"{h:.1f}" if h > 0.1 else "")
        warn.set_alpha(ease(t, 9.0, 10.2))
    return f, up, 10.6


# 8. LIMITS: Four clear bullets
def limits(T):
    f, _ = page("Limits: everything here is simulation",
                "What still needs a real heated-stage AFM before claiming hardware performance",
                "Sources: solutions/frane/README.md, results/final_verdicts.json")
    items = [
        "100% simulation with assumed capacities, links, lengths, noise (0.02 K) and bending (-15 nm/K).",
        "Needs three ~1 h calibration runs per instrument; another instrument's fit gives 66 nm error.",
        "Omits piezo creep, contact slip, humidity, tip wear and scan feedback error.",
        "Two pre-registered claims failed: H2 (mixed vs power calibration) and H6 (pre-scan tracking).",
    ]
    rows = []
    for k, text in enumerate(items):
        y = 0.68 - 0.145 * k
        d = f.text(0.08, y, "–", fontsize=36, color=C["negative"], fontweight="bold", va="center", alpha=0)
        tx = f.text(0.11, y, text, fontsize=31, color=C["ink"], va="center", alpha=0)
        rows.append((d, tx))

    def up(t):
        for k, (d, tx) in enumerate(rows):
            a = ease(t, 0.4 + 1.8 * k, 1.4 + 1.8 * k)
            d.set_alpha(a); tx.set_alpha(a)
    return f, up, 7.6


SHOTS = [
    ("problem", problem, 13),
    ("bending", bending, 16),
    ("diagnosis", diagnosis, 12),
    ("approach", approach, 14),
    ("unwarp", unwarp_shot, 11),
    ("result", result, 16),
    ("losses", losses, 15),
    ("limits", limits, 11),
]


def render(name, make_fn, dur, still):
    f, up, still_from = make_fn(dur)
    f.canvas.draw()
    if still:
        up(dur); f.savefig(OUT / f"{name}.png"); plt.close(f); return
    p = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba",
         "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-threads", "2", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
         str(OUT / f"{name}.mp4")],
        stdin=subprocess.PIPE
    )
    buf = None
    for k in range(int(dur * FPS)):
        t = k / FPS
        if buf is None or t <= still_from + 0.5:
            up(t); f.canvas.draw(); buf = f.canvas.buffer_rgba().tobytes()
        p.stdin.write(buf)
    p.stdin.close()
    assert p.wait() == 0, f"ffmpeg failed on {name}"
    plt.close(f)
    print(f"rendered {name} ({dur} s)", flush=True)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    pick = [a for a in sys.argv[1:] if not a.startswith("-")]
    for n, m, dur in SHOTS:
        if not pick or n in pick:
            render(n, m, dur, "--still" in sys.argv)
