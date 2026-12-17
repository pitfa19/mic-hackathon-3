"""Paper figures for task 3.6 (SIMULATION ONLY), drawn from tasks/3.6-frane/solutions/frane/data (no simulator needed).
    uv run --offline --with matplotlib --with numpy --with scipy python3 tasks/3.6-frane/submission/paper/figures/make.py
Fig. 1: how the agent works on real simulated images (survey, lines, close-up, fit; development specimen S12).
Fig. 2: (a) error against microscope time with the log rule and controls, (b) public replay per specimen, (c) the 0.85 rule made wrong."""
import os, sys
from pathlib import Path
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"): os.environ.setdefault(v, "2")
FIG = Path(__file__).resolve().parent; TASK = FIG.parents[2]; ROOT = TASK.parents[1]; SOL = TASK / "solutions/frane"
sys.path.insert(0, str(ROOT / "shared/submission-kit")); sys.path.insert(0, str(SOL)); sys.dont_write_bytecode = True
import mic3style as S; S.use("paper")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from tem36 import figs
assert figs.PAL == {k: S.PALETTE[k] for k in figs.PAL}, "palette differs from the shared MIC3 palette"
W = S.PAPER_WIDTH_IN["page"]
# ---------------- Fig. 1
ex = figs.example(); fit = figs.refit(ex)
fig, axs = plt.subplots(1, 4, figsize=(W, 1.95), gridspec_kw=dict(width_ratios=[1, 1, 1, 1.15])); figs.panels_how(axs, ex, fit); fig.tight_layout(pad=0.4)
fig.savefig(FIG / "fig1.pdf"); fig.savefig(FIG / "fig1.png", dpi=200); plt.close(fig)
# ---------------- Fig. 2
fig, ax = plt.subplots(1, 3, figsize=(W, 3.0), gridspec_kw=dict(width_ratios=[1.15, 1, 1.0]))
figs.panel_time(ax[0], title="(a) error against microscope time\n27 test recipes, band $\\pm$1 s.e.")
figs.panel_replay(ax[1], row_font=5.2, title="(b) public replay, 25 specimens\nnot blind; * opened earlier")
figs.panel_rule(ax[2], "test", title="(c) the 0.85 rule made wrong\n27 test recipes")
for a in (ax[0], ax[2]): a.legend(frameon=False, fontsize=5.6, loc="upper left")
fig.tight_layout(pad=0.4); fig.savefig(FIG / "fig2.pdf"); fig.savefig(FIG / "fig2.png", dpi=200); plt.close(fig); print("ok")
