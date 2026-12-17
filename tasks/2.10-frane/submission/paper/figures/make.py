"""Generate vector PDF (and PNG preview) paper figures for task 2.10 (SIMULATION ONLY).
Run from paper/ or repo root:
    uv run --with matplotlib --with numpy --with scipy python3 tasks/2.10-frane/submission/paper/figures/make.py
"""
import json, os, sys
from pathlib import Path
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(v, "2")

FIG_DIR = Path(__file__).resolve().parent
TASK_DIR = FIG_DIR.parents[2]
ROOT = TASK_DIR.parents[1]
SOL = TASK_DIR / "solutions/frane"

sys.path.insert(0, str(ROOT / "shared/submission-kit"))
sys.path.insert(0, str(SOL))
import mic3style as S
S.use("paper")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from twin import TwinParams, Programme, simulate, scan, surface, raster, level_lines, unwarp, FOV, STAGE, HOLDER, HEAD, FRAME
from estimators import CFG, Linear, f_bank
from worlds import make_world, calibration, remount, tests, interp

P = S.PALETTE
J = json.loads((SOL / "programmes.json").read_text())
summary = json.loads((SOL / "results/final_summary.json").read_text())
explore = json.loads((SOL / "results/explore.json").read_text())

def prog(d):
    return Programme.ramp_hold_cool(d["mode"], d["value"], d["t_heat"], d["t_hold"], d["t_cool"], d["t_after"])

def draw_scan(ax, z, title, clim=(-3, 24)):
    im = ax.imshow(z, extent=[0, FOV, FOV, 0], cmap="viridis", vmin=clim[0], vmax=clim[1])
    th = np.linspace(0, 2 * np.pi, 40)
    for cx in (220, 500, 780):
        for cy in (220, 500, 780):
            ax.plot(cx + 55 * np.cos(th), cy + 55 * np.sin(th), color="w", lw=0.6, ls=":")
    ax.set_title(title, fontsize=7.8, pad=4)
    ax.set_xticks([0, 500, 1000], ["0", "500", "1k"]); ax.set_yticks([0, 500, 1000], ["0", "500", "1k"]); ax.tick_params(labelsize=6.2)
    ax.set_xlim(0, FOV); ax.set_ylim(FOV, 0)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.grid(False)
    return im

# ==================== FIG 1: Physics + Distorted Scan + Corrected Scan (Simulation) ====================
pr1 = prog(J["run_1"])
sim1 = simulate(TwinParams(), pr1, seed=1)
h0 = pr1.phases["hold"][0]
REF = surface(*raster()[1:])
raw1, _ = scan(sim1, h0)

# One simulated test world illustration (same deterministic seed as run_all.py fig 5)
rng = np.random.default_rng([3000, 1])
pw, _ = make_world(rng); cal = calibration(pw, rng); qw = remount(pw, rng)
T = tests(qw, rng)[0]; m = Linear(f_bank, cal["V3"], CFG); t0 = T["prog"].starts["hold early"]
tt = t0 + raster()[0]; img_w, _ = scan(dict(t=T["t"], drift=T["truth"]), t0)
pred = m.predict(T["sensors"])
e1 = (interp(T["t"], pred, tt.ravel()) - interp(T["t"], pred, np.array([t0]))).reshape(tt.shape + (3,))
corr_w = unwarp(img_w, e1)
corr_w = corr_w - np.nanmedian(corr_w - REF)
err_raw_w = np.sqrt(np.nanmean((level_lines(img_w) - level_lines(REF)) ** 2))
err_corr_w = np.sqrt(np.nanmean((corr_w - REF) ** 2))

fig = plt.figure(figsize=(S.PAPER_WIDTH_IN["page"], 2.35))
ax0 = fig.add_axes([0.055, 0.19, 0.255, 0.69])
axr = fig.add_axes([0.375, 0.19, 0.150, 0.69])
cax_r = fig.add_axes([0.532, 0.22, 0.009, 0.63])
ax1 = fig.add_axes([0.625, 0.19, 0.150, 0.69])
ax2 = fig.add_axes([0.805, 0.19, 0.150, 0.69])
cax = fig.add_axes([0.962, 0.22, 0.009, 0.63])

# Panel (a): Temperatures in Run 1
t_min = sim1["t"] / 60.0
h_min = [x / 60.0 for x in pr1.phases["hold"]]
ax0.axvspan(*h_min, color="#eef2f7", zorder=0)
ax0.plot(t_min, sim1["T"][:, STAGE], color=P["negative"], lw=1.4, label="Stage")
ax0.plot(t_min, sim1["T"][:, HOLDER], color=P["highlight"], lw=1.3, label="Holder")
ax0.plot(t_min, sim1["T"][:, HEAD], color=P["ours"], lw=1.2, label="Head")
ax0.plot(t_min, sim1["T"][:, FRAME], color=P["muted"], lw=1.2, label="Frame")
ax0.set_xlabel("Time (min)"); ax0.set_ylabel("Temp. rise (K)")
ax0.set_xlim(0, 58); ax0.set_ylim(-0.5, 19.5)
ax0.set_title("(a) Run 1 hold: stage flat,\ndrift continues (sim.)", fontsize=7.6, pad=4)
ax0.legend(loc="upper center", fontsize=6.0, frameon=False, ncol=4, handlelength=0.9, columnspacing=0.5, bbox_to_anchor=(0.5, 0.995))
ax0.text(29, 7.0, "First 10 min of hold:\n+87 / +50 / +182 nm\n(X / Y / Z)", fontsize=6.3, color=P["ink"],
         ha="center", va="center", bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=P["grid"], alpha=0.92))

# Panel (b): raw height of the hold-start scan, no levelling (saved simulation, not final.py)
imr = draw_scan(axr, raw1, "(b) Raw height (nm),\nhold start (sim.)", clim=(0, 210))
axr.set_xlabel("x (nm)"); axr.set_ylabel("y (nm)")
cbr = fig.colorbar(imr, cax=cax_r)
cbr.ax.tick_params(labelsize=6.0)

# Panel (c): the same scan with every line levelled
draw_scan(ax1, level_lines(raw1), "(c) Same scan, lines\nlevelled (sim.)")
ax1.set_xlabel("x (nm)"); ax1.set_yticklabels([])
ax1.annotate("86 nm", xy=(586, 828), xytext=(390, 945), fontsize=6.3, color="white",
             arrowprops=dict(arrowstyle="->", color="white", lw=0.8), ha="center")

# Panel (d): Sensor-bank corrected scan (one test world)
im2 = draw_scan(ax2, corr_w, "(d) Sensors-only\ncorr. (sim.)")
ax2.set_xlabel("x (nm)"); ax2.set_yticklabels([])
ax2.text(500, 945, f"RMSE {err_raw_w:.1f} -> {err_corr_w:.1f} nm", fontsize=5.8, color="white", ha="center",
         bbox=dict(boxstyle="round,pad=0.2", fc="#1b1f24", ec="none", alpha=0.78))

cbar = fig.colorbar(im2, cax=cax)
cbar.set_label("Height, c and d (nm)", fontsize=6.4)
cbar.ax.tick_params(labelsize=6.0)

fig.savefig(FIG_DIR / "fig1.pdf", bbox_inches="tight")
fig.savefig(FIG_DIR / "fig1.png", dpi=200, bbox_inches="tight")
plt.close(fig)

# ==================== FIG 2: 40-world Estimator Comparison, Late-hold Loss, Sensor Placement ====================
fig, ax = plt.subplots(1, 3, figsize=(S.PAPER_WIDTH_IN["page"], 2.3),
                       gridspec_kw=dict(width_ratios=[1.45, 1.0, 1.0], wspace=0.45))

# Panel (a): Early temperature hold (log scale, mean + 95% CI)
L_early = summary["levels_D3_nm"]["temperature|hold early"]
arms_a = [
    ("kalman nominal", "Uncalibrated twin", P["negative"]),
    ("none", "No correction", P["baseline"]),
    ("instant V3", "Instant map", P["baseline"]),
    ("revisits live", "Re-visits live", P["baseline"]),
    ("old two-lag P1", "Old two-lag", P["baseline"]),
    ("bank V3", "Ours: sensors", P["highlight"]),
    ("fused bank V3 live", "+re-visits (0 s cost)", P["ours"]),
]
for i, (k, lbl, col) in enumerate(arms_a):
    v = L_early[k]
    ax[0].plot([v["lo"], v["hi"]], [i, i], color=col, lw=2.2, solid_capstyle="round")
    ax[0].plot(v["mean"], i, "o", color=col, ms=4.5)
    txt = f"{v['mean']:.0f}" if v["mean"] >= 40 else f"{v['mean']:.1f}"
    ax[0].text(v["hi"] * 1.18, i, txt, va="center", fontsize=6.8,
               fontweight="bold" if k in ("bank V3", "fused bank V3 live", "kalman nominal") else "normal",
               color=col if k in ("kalman nominal", "fused bank V3 live") else P["ink"])
ax[0].set_xscale("log"); ax[0].set_xlim(1.0, 800)
ax[0].set_yticks(range(len(arms_a)), [x[1] for x in arms_a], fontsize=6.8)
ax[0].invert_yaxis()
ax[0].set_xlabel("3D drift RMSE (nm, log)")
ax[0].set_title("(a) Early temp. hold (40 worlds, sim.)", fontsize=7.6, pad=4)

# Panel (b): Late hold (+15 min) showing loss vs end-to-end line
L_late = summary["levels_D3_nm"]["temperature|hold late"]
arms_b = [
    ("none", "No corr.", P["baseline"]),
    ("old two-lag P1", "Old 2-lag", P["baseline"]),
    ("rate before", "Pre-rate", P["baseline"]),
    ("bank V3", "Ours: sens.", P["negative"]),
    ("fused bank V3 live", "Ours+rev.", P["ours"]),
    ("rate ends", "End line", P["good"]),
]
for i, (k, lbl, col) in enumerate(arms_b):
    v = L_late[k]
    ax[1].barh(i, v["mean"], xerr=[[v["mean"] - v["lo"]], [v["hi"] - v["mean"]]],
               color=col, height=0.6, capsize=2, error_kw=dict(lw=0.8, ecolor=P["ink"]))
    ax[1].text(v["hi"] + 0.9, i, f"{v['mean']:.1f}", va="center", fontsize=6.6)
ax[1].set_xlim(0, 26.0)
ax[1].set_yticks(range(len(arms_b)), [x[1] for x in arms_b], fontsize=6.8)
ax[1].invert_yaxis()
ax[1].set_xlabel("3D drift RMSE (nm)")
ax[1].set_title("(b) +15 min hold: loss (sim.)", fontsize=7.6, pad=4)
ax[1].text(14.5, 4.7, "10/160 worse\nthan none", fontsize=6.2, color=P["negative"], ha="center",
           bbox=dict(boxstyle="round,pad=0.2", fc="#fff0f2", ec=P["negative"], lw=0.6))

# Panel (c): Exploratory sensor placement (24 worlds)
sens_keys = [("S4", "S4 (foot)", P["baseline"]),
             ("S3", "S3 (sample)", P["baseline"]),
             ("S2", "S2 (mid)", P["baseline"]),
             ("S234", "3 w/o S1", P["negative"]),
             ("S1", "S1 (stage)", P["highlight"]),
             ("S1234", "All 4", P["ours"])]
for i, (k, lbl, col) in enumerate(sens_keys):
    m_val, lo, hi, _ = explore[k]
    ax[2].barh(i, m_val, xerr=[[m_val - lo], [hi - m_val]], color=col, height=0.6,
               capsize=2, error_kw=dict(lw=0.8, ecolor=P["ink"]))
    ax[2].text(hi + 1.8, i, f"{m_val:.1f}", va="center", fontsize=6.6)
ax[2].set_xlim(0, 68)
ax[2].set_yticks(range(len(sens_keys)), [x[1] for x in sens_keys], fontsize=6.8)
ax[2].invert_yaxis()
ax[2].set_xlabel("3D drift RMSE (nm)")
ax[2].set_title("(c) Sensor position (24w, expl.)", fontsize=7.6, pad=4)

fig.savefig(FIG_DIR / "fig2.pdf", bbox_inches="tight")
fig.savefig(FIG_DIR / "fig2.png", dpi=200, bbox_inches="tight")
plt.close(fig)
print("Saved fig1.pdf, fig2.pdf (and .png) in", FIG_DIR)
