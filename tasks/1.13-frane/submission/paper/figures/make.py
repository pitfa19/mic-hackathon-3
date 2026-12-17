"""Draw every paper figure from the saved result files of the task package (no raw data, no Zenodo pixels).
    uv run --with matplotlib --with numpy python3 figures/make.py"""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; TASK = HERE.parents[2]
sys.path.insert(0, str(TASK.parents[1] / "shared/submission-kit")); sys.path.insert(0, str(TASK / "solutions/frane/v2"))
import matplotlib; matplotlib.use("Agg")
import mic3style; mic3style.use("paper")
import figs
W = mic3style.PAPER_WIDTH_IN["page"]
figs.fig_sbs(HERE / "fig1.pdf", size=(W, 1.95), fs=7)
figs.fig_sbs(HERE / "fig1.png", size=(W, 1.95), fs=7)
figs.fig_outcomes(HERE / "fig2.pdf", size=(W, 3.0), fs=7)
figs.fig_outcomes(HERE / "fig2.png", size=(W, 3.0), fs=7)
print("figures written to", HERE)
