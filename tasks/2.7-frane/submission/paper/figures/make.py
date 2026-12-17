"""Paper figures for task 2.7 (SIMULATION ONLY), drawn from solutions/frane/results/*.json and two fresh deterministic scans.
    uv run --with matplotlib --with numpy --with scipy python3 tasks/2.7-frane/submission/paper/figures/make.py
(needs a C compiler for the tapping scan; see solutions/frane/README.md)"""
import json, os, sys
from pathlib import Path
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"): os.environ.setdefault(v, "2")
FIG = Path(__file__).resolve().parent; TASK = FIG.parents[2]; ROOT = TASK.parents[1]; SOL = TASK/"solutions/frane"
sys.path.insert(0, str(ROOT/"shared/submission-kit")); sys.path.insert(0, str(SOL)); sys.path.insert(0, str(SOL/"page"))
import mic3style as S; S.use("paper")
import matplotlib, matplotlib.ticker; matplotlib.use("Agg"); import matplotlib.pyplot as plt, numpy as np
from afm_twin import Tip, Material, Contact, Tapping, Instrument, scan
from build_html import page_sample
P = S.PALETTE; R = SOL/"results"; ld = lambda n: json.loads((R/n).read_text())
tc, tt, ck = ld("trends_contact.json"), ld("trends_tapping.json"), ld("checks_tapping.json")
smp = page_sample(); q = Instrument(noise=0.0, z_noise=0.0); L = smp.L
rc = scan(smp, Tip(10.0), Material(1.0), Contact(2.0, 2000.0, 3000.0, nx=64, ny=64), q)
rt = scan(smp, Tip(10.0), Material(1.0), Tapping(0.8, 4000.0, 1500.0, nx=48, ny=48), q)
# ---------------- Fig 1: both modes on one sample
fig, ax = plt.subplots(1, 4, figsize=(S.PAPER_WIDTH_IN["page"], 2.05))
def im(a, d, t, cb):
    h = a.imshow(d, extent=[0, L, L, 0], cmap="viridis", aspect="equal"); a.set_title(t, fontsize=7.2, pad=3); a.set_xticks([0, 250, 500]); a.set_yticks([0, 250, 500]); a.grid(False)
    for sp in a.spines.values(): sp.set_visible(False)
    c = plt.colorbar(h, ax=a, fraction=0.046, pad=0.02); c.ax.tick_params(labelsize=6); c.set_label(cb, fontsize=6.5)
im(ax[0], rc.height_trace-rc.height_trace.min(), "(a) contact: height", "nm"); im(ax[1], rc.force_peak_trace, "(b) contact: peak force", "nN")
im(ax[2], rt.height_trace-rt.height_trace.min(), "(c) tapping: height", "nm"); im(ax[3], np.degrees(rt.phase_trace), "(d) tapping: phase", "deg")
fig.tight_layout(pad=0.4); fig.savefig(FIG/"fig1.pdf"); fig.savefig(FIG/"fig1.png", dpi=200); plt.close(fig)
# ---------------- Fig 2: predicted vs measured, and the failed tapping predictions
fig, ax = plt.subplots(1, 3, figsize=(S.PAPER_WIDTH_IN["page"], 2.2))
a = ax[0]; x = [r["e_pred"] for r in tc["C1"]["rows"]]; y = [r["e_sim"] for r in tc["C1"]["rows"]]; x2 = [r["e_pred"] for r in tt["A1"]["rows"]]; y2 = [r["e_sim"] for r in tt["A1"]["rows"]]
a.loglog(x, y, "o", color=P["ours"], ms=3.5, label="contact"); a.loglog(x2, y2, "s", color=P["highlight"], ms=3.5, label="tapping"); m = [min(x+x2)*0.8, max(x+x2)*1.2]; a.plot(m, m, color=P["ink"], lw=0.7, ls="--")
a.set_xlabel("predicted s v / gain (nm)"); a.set_ylabel("simulated (nm)"); a.set_title("(a) lag error: formula holds", fontsize=7.5); a.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); a.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); a.legend(fontsize=6, frameon=False)
a = ax[1]; rows = tc["C2_limit"]["rows"]+tc["C3"]["rows"]+tc["C2_limit_soft_extension"]["rows"]; p = [r["Ki_limit_pred"] for r in rows]; s = [r["Ki_limit_sim"] for r in rows]
a.loglog(p, s, "o", color=P["ours"], ms=3.5); m = [min(p)*0.8, max(p)*1.2]; a.plot(m, m, color=P["ink"], lw=0.7, ls="--"); a.set_xlabel("Nyquist limit (1/s)"); a.set_ylabel("simulated (1/s)"); a.set_title("(b) loop stability limit", fontsize=7.5)
a.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); a.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
a = ax[2]; r5 = tt["A5"]["rows"]; a.semilogx([r["E"] for r in r5], [r["phase_deg"] for r in r5], "s-", color=P["negative"], ms=3.5, label="phase (deg)"); a.set_ylim(30, 75)
a.set_xlabel("sample stiffness E* (GPa)"); a.set_ylabel("phase (deg), red", color=P["negative"]); a2 = a.twinx(); a2.semilogx([r["E"] for r in r5], [r["F_peak"] for r in r5], "o-", color=P["ours"], ms=3.5); a2.set_ylabel("peak force (nN), blue", color=P["ours"]); a2.spines["right"].set_visible(True); a2.grid(False)
a.set_title("(c) predicted phase fall: wrong", fontsize=7.5); fig.tight_layout(pad=0.5); fig.savefig(FIG/"fig2.pdf"); fig.savefig(FIG/"fig2.png", dpi=200); plt.close(fig); print("ok")
