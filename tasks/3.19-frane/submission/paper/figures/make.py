"""Generate vector PDF (and PNG preview) paper figures for task 3.19.
Uses stored predictions (full_test/results/per_image.json, summary.json) and 6 real
150x150 HCCI SEM preview thumbnails (Zenodo 21931379, CC BY 4.0).
Run:
    uv run --with matplotlib --with numpy --with pillow python3 tasks/3.19-frane/submission/paper/figures/make.py
"""
import base64, collections, io, json, os, sys
from pathlib import Path
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(v, "2")

FIG_DIR = Path(__file__).resolve().parent
TASK_DIR = FIG_DIR.parents[2]
ROOT = TASK_DIR.parents[1]
SOL = TASK_DIR / "solutions/frane"
RES = SOL / "full_test/results"

sys.path.insert(0, str(ROOT / "shared/submission-kit"))
import mic3style as S
S.use("paper")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
from PIL import Image

P = S.PALETTE
summary = json.loads((RES / "summary.json").read_text())
per_img = json.loads((RES / "per_image.json").read_text())
thumbs = json.loads((RES / "examples_thumbs.json").read_text())["items"]

def decode_thumb(tag):
    raw = base64.b64decode(thumbs[tag]["png_b64"])
    return np.asarray(Image.open(io.BytesIO(raw)).convert("L")), thumbs[tag]["meta"]

# ==================== FIG 1: Real HCCI SEM Quick vs Slow Examples & Rule Outcomes ====================
cases = [
    ("accept_quick", "(a) Accept quick (Helios G4, 10 kV)",
     "accept_quick_lo", "accept_quick_hi", P["good"], "Decision: ACCEPT QUICK"),
    ("rescue", "(b) Upgrade rescue (Zeiss, 5 kV)",
     "rescue_lo", "rescue_hi", P["ours"], "Decision: UPGRADE -> ACCEPT SLOW"),
    ("wrong_acc", "(c) Safety failure (Zeiss, 5 kV)",
     "wrong_acc_lo", "wrong_acc_hi", P["negative"], "Decision: WRONG ACCEPT (>5 pp)"),
]

fig = plt.figure(figsize=(S.PAPER_WIDTH_IN["page"], 2.45))
col_xs = [0.045, 0.365, 0.685]
w_img = 0.132
gap = 0.016
y_img = 0.28
h_img = 0.56

for c_idx, (_, header, lo_tag, hi_tag, col, verdict) in enumerate(cases):
    x0 = col_xs[c_idx]
    im_lo, m_lo = decode_thumb(lo_tag)
    im_hi, m_hi = decode_thumb(hi_tag)

    # Group header above pair
    fig.text(x0 + w_img + gap / 2, 0.94, header, ha="center", va="top",
             fontsize=7.8, fontweight="bold", color=P["ink"])

    # Quick BSE panel
    ax_l = fig.add_axes([x0, y_img, w_img, h_img])
    ax_l.imshow(im_lo, cmap="gray", vmin=0, vmax=255)
    ax_l.set_xticks([]); ax_l.set_yticks([]); ax_l.grid(False)
    for sp in ax_l.spines.values():
        sp.set_edgecolor(col if c_idx in (0, 2) else P["muted"])
        sp.set_linewidth(1.5 if c_idx in (0, 2) else 0.7)
    ax_l.set_title("Quick BSE", fontsize=7.0, pad=2.5, color=P["ink"])
    ax_l.set_xlabel(f"pred {m_lo['f']:.1f}% (ref {m_lo['t']:.1f}%)\nerr {m_lo['err']:.1f} | risk {m_lo['risk0']:.1f} pp",
                    fontsize=6.2, labelpad=3, color=P["ink"])

    # Slow BSE panel
    ax_h = fig.add_axes([x0 + w_img + gap, y_img, w_img, h_img])
    ax_h.imshow(im_hi, cmap="gray", vmin=0, vmax=255)
    ax_h.set_xticks([]); ax_h.set_yticks([]); ax_h.grid(False)
    for sp in ax_h.spines.values():
        sp.set_edgecolor(col if c_idx == 1 else P["muted"])
        sp.set_linewidth(1.5 if c_idx == 1 else 0.7)
    ax_h.set_title("Slow BSE", fontsize=7.0, pad=2.5, color=P["ink"])
    ax_h.set_xlabel(f"pred {m_hi['f']:.1f}% (ref {m_hi['t']:.1f}%)\nerr {m_hi['err']:.1f} | risk {m_hi['risk0']:.1f} pp",
                    fontsize=6.2, labelpad=3, color=P["ink"])

    # Verdict pill below pair (zero overlap with images or labels)
    fig.text(x0 + w_img + gap / 2, 0.03, verdict, ha="center", va="bottom",
             fontsize=6.6, fontweight="bold", color=col,
             bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=col, lw=0.8))

fig.savefig(FIG_DIR / "fig1.pdf", bbox_inches="tight")
fig.savefig(FIG_DIR / "fig1.png", dpi=200, bbox_inches="tight")
plt.close(fig)

# ==================== FIG 2: Policy Comparison (124 unused BSE pairs) + 5 kV Failure Heatmap ====================
S_prim = summary["primary"]

# Rebuild per-unit decisions for the heatmap from per_image.json
g = collections.defaultdict(dict)
for r in per_img:
    if r["det"] == "BSE" and not r["known"]:
        g[(r["roi"], r["sem"], r["kv"])][r["dwell_cat"]] = r
units = [(k, v) for k, v in sorted(g.items()) if len(v) == 2]
con = [k[1:] for k, _ in units]
e_lo = np.array([v["low"]["err"] for _, v in units])
e_hi = np.array([v["high"]["err"] for _, v in units])
r_lo = np.array([v["low"]["risk0"] for _, v in units])
r_hi = np.array([v["high"]["risk0"] for _, v in units])
u = r_lo > 5.0
a = np.where(u, r_hi, r_lo) <= 5.0
bad = a & (np.where(u, e_hi, e_lo) > 5.0)

fig = plt.figure(figsize=(S.PAPER_WIDTH_IN["page"], 2.55))
A = fig.add_axes([0.21, 0.19, 0.40, 0.67])
B = fig.add_axes([0.70, 0.19, 0.28, 0.67])

import csv
pooled = {r["policy"]: r for r in csv.DictReader((RES / "per_specimen_macro.csv").open()) if r["specimen"] == "POOLED_124"}
rows = [
    ("Always quick", "quick"),
    ("Random, same slow count", "random_same_slow_count"),
    ("Slow at 5 kV (post-hoc)", "slow_at_5kV_posthoc"),
    ("Current rule", "rule"),
    ("Rule + fam. (C)", "C"),
    ("Always slow", "slow"),
]
for j, (name, key) in enumerate(rows):
    y = len(rows) - 1 - j
    lo = hi = None
    if key == "C":
        rr = S_prim["C"]
        w, mae, cov, cost = rr["point"]["wshare"], rr["point"]["mae"], rr["point"]["cov"], rr["point"]["cost"]
        lo, hi = rr["ci"]["wshare"]
    else:
        r = pooled[key]
        w, mae, cov, cost = float(r["wrong_of_accepted_pct"]) / 100, float(r["mae_pp"]), float(r["coverage_pct"]) / 100, float(r["cost_M_us"])
        if key in ("quick", "rule", "slow"):
            lo, hi = S_prim[{"quick": "low", "rule": "rule", "slow": "high"}[key]]["ci"]["wshare"]
    bar_col = P["ours"] if key == "rule" else (P["highlight"] if key == "slow_at_5kV_posthoc" else P["baseline"])
    A.barh(y, 100 * w, height=0.52, color=bar_col)
    if lo is not None:
        A.plot([100 * lo, 100 * hi], [y, y], color=P["ink"], lw=1.1)
    A.text(43.5, y, f"{100*w:.0f}%", ha="center", va="center", fontsize=7.0,
           fontweight="bold" if key == "rule" else "normal",
           color=P["negative"] if key == "rule" else P["ink"])
    A.text(53.0, y, f"{mae:.1f}", ha="center", va="center", fontsize=7.0,
           fontweight="bold" if key == "rule" else "normal")
    A.text(62.0, y, f"{100*cov:.0f}%", ha="center", va="center", fontsize=7.0)
    A.text(71.0, y, f"{cost:.2f}", ha="center", va="center", fontsize=7.0)

for x_pos, hdr in [(43.5, "Wrong"), (53.0, "MAE\n(pp)"), (62.0, "Ans."), (71.0, "Cost\n(M us)")]:
    A.text(x_pos, 5.65, hdr, ha="center", va="center", fontsize=6.4, color=P["muted"])

A.axvline(5, color=P["negative"], lw=1.1, ls="--", ymax=0.92)
A.text(6.0, -0.52, "5% limit", color=P["negative"], fontsize=6.5, va="center", fontweight="bold")
A.set_yticks(range(len(rows)), [r[0] for r in rows][::-1], fontsize=7.0, color=P["ink"])
A.set_xticks([0, 10, 20, 30])
A.set_xlim(0, 76); A.set_ylim(-0.72, 6.05)
A.set_xlabel("Wrong accepts (>5 pp, %), 95% CI over 12 regions", fontsize=7.0)
A.set_title("(a) 124 unused BSE pairs: 5% safety limit failed", fontsize=7.6, pad=6)
A.grid(False)
for sp in ("top", "right", "left"):
    A.spines[sp].set_visible(False)
A.tick_params(axis="y", length=0)

# Panel (b): Microscope x voltage heatmap
sems = ["Helios G4 PFIB CXe", "Helios NanoLab", "Zeiss Gemini", "VEGA3 XMH"]
short_sems = ["Helios G4", "Helios NL", "Zeiss Gem.", "VEGA3"]
kvs = [20, 10, 5]
cm = LinearSegmentedColormap.from_list("mic3b", ["#eef4fc", "#9ec5f4", P["ours"], "#15498a"])
for i, s in enumerate(sems):
    for j, kv in enumerate(kvs):
        q = np.array([c == (s, kv) for c in con])
        yy = 3 - i
        if not q.any():
            B.add_patch(plt.Rectangle((j + 0.03, yy + 0.03), 0.94, 0.94, fc="#eff1f4", ec="none"))
            B.text(j + 0.5, yy + 0.5, "known /\ntrain", ha="center", va="center", fontsize=6.2, color=P["muted"])
            continue
        n_a, n_b = int(a[q].sum()), int(bad[q].sum())
        frac = n_b / max(n_a, 1)
        B.add_patch(plt.Rectangle((j + 0.03, yy + 0.03), 0.94, 0.94, fc=cm(min(frac / 0.65, 1.0)), ec="none"))
        tc = "white" if frac > 0.35 else P["ink"]
        B.text(j + 0.5, yy + 0.60, f"{n_b}/{n_a}", ha="center", va="center", fontsize=7.8, fontweight="bold", color=tc)
        B.text(j + 0.5, yy + 0.26, f"q:{e_lo[q].mean():.1f}pp", ha="center", va="center", fontsize=5.8, color=tc)

B.set_xlim(0, 3); B.set_ylim(0, 4)
B.set_xticks([0.5, 1.5, 2.5], ["20 kV", "10 kV", "5 kV"], fontsize=7.0)
B.set_yticks([3.5, 2.5, 1.5, 0.5], short_sems, fontsize=7.0)
B.tick_params(length=0); B.grid(False)
for sp in B.spines.values():
    sp.set_visible(False)
B.set_xlabel("Wrong / accepted (below: quick MAE)", fontsize=7.0)
B.set_title("(b) 12 of 17 wrong accepts at 5 kV", fontsize=7.6, pad=6)

fig.savefig(FIG_DIR / "fig2.pdf", bbox_inches="tight")
fig.savefig(FIG_DIR / "fig2.png", dpi=200, bbox_inches="tight")
plt.close(fig)
print("Saved fig1.pdf, fig2.pdf (and .png) in", FIG_DIR)
