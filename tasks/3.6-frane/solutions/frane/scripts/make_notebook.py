"""Build notebooks/01_rebuild_and_read.ipynb by running every cell in this process and storing the real outputs (text and figures).
SIMULATION ONLY. Needs nbformat:  uv run --with nbformat --with numpy --with scipy --with matplotlib python3 scripts/make_notebook.py   (about 30 s)"""
import base64, contextlib, io, os, sys, traceback
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(H); sys.path.insert(0, ROOT)
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, nbformat
from nbformat.v4 import new_notebook, new_markdown_cell, new_code_cell, new_output
CELLS = []
def md(t): CELLS.append(("md", t))
def code(t): CELLS.append(("code", t.strip("\n")))
md("""# Task 3.6: an autonomous TEM agent for nanotube diameters (simulation only)

**Everything here is simulated. The agent depends on the reactor-log rule "main diameter = 0.85 x catalyst size"; thin single tubes under 1 nm are mostly missed; one specimen varies by about 0.2 nm between runs; length does not work well enough; the imaging settings were fixed by hand; the limit for version 2 was doubled after a failed first choice. The public replay is not blind.**

This notebook reads only the small files in `saved/` (no simulator, no organiser data) and rebuilds the headline tables and the four figures. Error is the 1-Wasserstein distance between the estimated and the true diameter distribution, in nm.""")
code("""
import numpy as np, matplotlib.pyplot as plt
from tem36 import figs, tables, saved, recipes, dose, verify_frozen
figs.use_style(False)
print("frozen files identical to their hashes:", sum(ok for _, ok in verify_frozen()), "of", len(verify_frozen()))
""")
md("""## 1. Headline, with its conditions
Public replay: the 25 public evaluation specimens, run once with the frozen agent. **Not blind**: the recipes are public, and an earlier agent had opened S15 and S24 in full.""")
code("""
R, M = tables.replay(), tables.main_comparison()
print(f"public replay, 25 specimens (score.py): agent {R['mean']['v1']:.3f} nm against the log rule {R['mean']['log']:.3f} nm; better on {R['v1_over_log']['better']}, worse on {R['v1_over_log']['worse']}")
w = R['without_S15_S24']; print(f"  without S15 and S24: agent {w['v1']:.3f} against {w['log']:.3f}")
print(f"27 test recipes (training recipes not used for tuning), 60 s: agent {M['own']['mean']:.3f} against {M['rule']['mean']:.3f} nm")
print("The 0.85 rule is what makes the log rule good; if it is 10 % off, see section 4.")
""")
md("## 2. How the agent works, on real simulated images (a development specimen, S12)")
code("""
fig, axs = plt.subplots(1, 4, figsize=(12, 3.2), gridspec_kw=dict(width_ratios=[1, 1, 1, 1.15])); figs.panels_how(axs); plt.tight_layout()
""")
md("## 3. Error against microscope time, with the log rule and the controls")
code("""
fig, (a, b) = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw=dict(width_ratios=[1.25, 1])); figs.panel_time(a); figs.panel_each(b); plt.tight_layout()
T = tables.time_curve(); print("microscope time (s):", T["times"]); print("own images + log (nm):", np.round(T["own"], 3)); print("nearest-catalyst images + log (nm):", np.round(T["nearest"], 3))
""")
md("## 4. Public replay per specimen, and what happens if the 0.85 rule is wrong")
code("""
fig, (a, b) = plt.subplots(1, 2, figsize=(12, 4.8), gridspec_kw=dict(width_ratios=[1, 1.1])); figs.panel_replay(a, 7); figs.panel_rule(b, "test"); plt.tight_layout()
X = tables.stress()["test"]; print("constant multiplied by:", X["off"]); print("log rule:", np.round(X["rule"], 3)); print("version 1:", np.round(X["v1"], 3)); print("version 2:", np.round(X["v2"], 3))
""")
md("""## 5. One estimate from saved measurements (public-replay specimen S12)
The frozen posterior runs again on the saved close-up measurements and the first log line only. It gives exactly the saved estimate.""")
code("""
logs = saved.load_json("replay_logs.json"); runs = saved.run_records("eval"); train = recipes.load_training()
q, info = saved.estimates(runs["S12"], train, logs["S12"])
E = np.load(saved.DATA / "replay_estimates.npz")
print("reactor log line:", logs["S12"]); print("accepted tubes in 60 s:", info["tubes"], "| expected error (version 1):", round(info["expected"]["v1"], 3), "nm")
print("largest difference to the saved estimate (nm), log / v1 / v2:", [float(np.abs(q[k] - E[f"{k}_S12"]).max()) for k in ("log", "v1", "v2")])
print("saved organiser score.py errors for S12: log rule", R["log"][11], "| version 1", R["v1"][11], "| version 2", R["v2"][11])
fig, ax = plt.subplots(figsize=(5, 3)); p = (np.arange(1000) + .5) / 1000; ax.plot(q["log"], p, color=figs.PAL["baseline"], label="log rule"); ax.plot(q["v1"], p, color=figs.PAL["ours"], label="version 1"); ax.set_xlabel("diameter (nm)"); ax.set_ylabel("cumulative share"); ax.legend(frameon=False); ax.set_title("estimated diameter distribution, S12")
""")
md("## 6. Electron dose (computed from the saved logs and the simulator's recorded dose rate)")
code("""
c = dose.calibration(); print(f"beam current {c['current_A'] * 1e9:.3f} nA, dose rate {c['dose_rate_e_per_A2_s']:.2f} electrons/A^2/s at the centre of the spot, same for every image")
rows = dose.table(); s = dose.summary(rows)
for k in ("train", "eval"):
    x = s[k]; print(k, "| stops", round(x["stops"]["mean"]), "| close-ups", round(x["closeups"]["mean"]), "| beam on (s)", round(x["beam_on_s"]["mean"], 1), "| largest dose at one position (e/A^2) mean", round(x["max_dose"]["mean"]), "range", round(x["max_dose"]["min"]), "-", round(x["max_dose"]["max"]))
""")
md("""## What this notebook does not show
Live imaging needs the organiser's simulator: `python run_live.py --data .../tem_cnt_data --spec S12` (see README). Length is not shown because it does not work well enough (README, table 7).""")
g = {"__name__": "nb"}; nb = new_notebook(); nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}; ec = 0
for kind, text in CELLS:
    if kind == "md": nb.cells.append(new_markdown_cell(text)); continue
    ec += 1; cell = new_code_cell(text); cell.execution_count = ec; buf = io.StringIO(); err = None
    with contextlib.redirect_stdout(buf):
        try: exec(compile(text, "<cell %d>" % ec, "exec"), g)
        except Exception: err = traceback.format_exc()
    if buf.getvalue(): cell.outputs.append(new_output("stream", name="stdout", text=buf.getvalue()))
    for n in plt.get_fignums():
        b = io.BytesIO(); plt.figure(n).savefig(b, format="png", dpi=70); cell.outputs.append(new_output("display_data", data={"image/png": base64.b64encode(b.getvalue()).decode(), "text/plain": "<Figure>"}, metadata={})); plt.close(n)
    if err: print(err); cell.outputs.append(new_output("error", ename="Error", evalue="see traceback", traceback=err.splitlines()))
    nb.cells.append(cell)
os.makedirs(os.path.join(ROOT, "notebooks"), exist_ok=True); path = os.path.join(ROOT, "notebooks", "01_rebuild_and_read.ipynb"); nbformat.write(nb, path); print("wrote", path, round(os.path.getsize(path) / 1e6, 2), "MB")
