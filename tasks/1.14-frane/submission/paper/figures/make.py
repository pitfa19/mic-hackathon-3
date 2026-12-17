"""Draw every paper figure from the frozen result files.
    uv run --with matplotlib --with numpy python3 figures/make.py"""
import json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; TASK = HERE.parents[2]; RES = TASK / "solutions/frane/results"
sys.path.insert(0, str(TASK.parents[1] / "shared/submission-kit"))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np, mic3style as S
C = S.PALETTE; load = lambda n: json.loads((RES / f"{n}.json").read_text())
EX, FINAL, NEW, SECOND = load("examples"), load("final_rows"), load("new_material"), load("second_dataset")
X = np.arange(150); W = S.PAPER_WIDTH_IN["page"]
MAPS = [("S0", "surface 0 %"), ("S2", "surface 2 %"), ("S5", "surface 5 %"), ("S10", "surface 10 %"), ("X0", "section 0 %"), ("X1", "section 1 %"), ("X2", "section 2 %"),
        ("X5", "section 5 %"), ("X10", "section 10 %"), ("S15", "surface 15 %"), ("X15", "section 15 %"), ("X1b", "section 1 %, other additive")]
GAP = {"new curves": (0, 10, 50, 200)}
new_material = lambda k="simple_even": [NEW["cluster 0->1" + (f" +{n} full" if n else "")][k]["rmse"] for n in GAP["new curves"]]


def fig1():
    f, ax = plt.subplots(1, 3, figsize=(W, 1.95), sharey=True, gridspec_kw=dict(wspace=.08)); q = EX["curves"]["less sticky"]
    for y in EX["sample_curves"]: ax[0].plot(X, y, color=C["baseline"], lw=.45, alpha=.65)
    for i in q["ours_points"]: ax[1].axvline(i, color=C["ours"], lw=.6, alpha=.45)
    ax[1].plot(X, q["full"], color=C["grid"], lw=1.2); ax[1].plot(q["ours_points"], np.array(q["full"])[q["ours_points"]], "o", ms=3.6, color=C["ours"], mec="white", mew=.5)
    ax[2].plot(X, q["full"], color=C["highlight"], lw=2.6, alpha=.45, label="measured, 150 points")
    ax[2].plot(X, q["linear"], color=C["muted"], lw=1, ls=(0, (3, 1.2)), label=f"15 even points, straight lines ({q['error_linear']:.1f} %)")
    ax[2].plot(X, q["ours"], color=C["ours"], lw=1.1, label=f"15 chosen points, ours ({q['error_ours']:.1f} %)")
    for a, t in zip(ax, ("a  Learn from full curves", "b  Measure 15 chosen points", "c  Rebuild the other 135")): a.set_title(t, loc="left", fontweight="bold"); a.set_xlabel("sample number"); a.grid(axis="x", visible=False); a.tick_params(length=0)
    ax[0].set_ylabel("force, nN"); ax[2].set_ylim(-27, 29); ax[2].legend(frameon=False, fontsize=6, loc="upper left", handlelength=1.6, borderpad=0, labelspacing=.25)
    f.savefig(HERE / "fig1.pdf"); f.savefig(HERE / "fig1.png", dpi=200); plt.close(f)


def fig2():
    f, ax = plt.subplots(1, 3, figsize=(W, 2.35), gridspec_kw=dict(width_ratios=(1, 1, 1.1), wspace=.42)); a, b, c = ax
    P = (8, 15, 38); L, O = ([FINAL[f"Forward|{m}"][k]["rmse"][0] for m in P] for k in ("linear", "ours"))
    for x, l, o in zip(range(3), L, O):
        a.plot([x, x], [o, l], color=C["grid"], lw=2, zorder=1); a.text(x + .12, l, f"{l:.2f}", va="center"); a.text(x + .12, o, f"{o:.2f}", va="center", fontweight="bold")
    a.plot(range(3), L, "s", ms=5, color=C["baseline"], label="straight lines"); a.plot(range(3), O, "o", ms=5.5, color=C["ours"], label="ours")
    a.set_yscale("log"); a.set_yticks([.5, 1, 2, 5, 10, 20], ["0.5", "1", "2", "5", "10", "20"]); a.minorticks_off(); a.set_ylim(.4, 45); a.set_xlim(-.4, 2.65); a.set_xticks(range(3), P)
    a.set_xlabel("points kept of 150"); a.set_ylabel("curve error, % of range"); a.set_title("a  Final rows", loc="left", fontweight="bold"); a.legend(frameon=False, fontsize=7, loc="upper right", handletextpad=.1, borderpad=0)
    n = new_material(); lin = NEW["cluster 0->1"]["linear"]["rmse"]
    b.axhline(lin, color=C["baseline"], lw=1.6); b.text(3.5, lin + .3, f"straight lines {lin:.2f}", ha="right", color=C["ink"], fontsize=7)
    b.plot(range(4), n, color=C["ours"], lw=1, ls=":", zorder=1)
    for x, v in enumerate(n): b.plot(x, v, "D", ms=5, color=C["negative"] if v > lin else C["ours"]); b.text(x + (.2, 0, 0, 0)[x], v + (0, .85, -.85, -.85)[x], f"{v:.2f}", va="center", ha="left" if x == 0 else "center", fontweight="bold" if x == 0 else "normal")
    b.text(.17, n[0] - 1.1, "  loses", color=C["negative"], fontsize=7, va="center")
    b.set_ylim(0, 12.5); b.set_xlim(-.35, 3.6); b.set_xticks(range(4), GAP["new curves"]); b.set_xlabel("full curves of the new material"); b.set_ylabel("curve error, % of range"); b.text(3.5, 11.6, "simpler version", ha="right", fontsize=7, color=C["muted"]); b.set_title("b  New material", loc="left", fontweight="bold")
    M = SECOND["maps"]
    for k, (m, _) in enumerate(MAPS):
        y = -k - (.6 if k > 8 else 0); d = M[f"{m}|26"]; v = [d[s]["rmse"] for s in ("linear", "old_maps_only", "learned_50")]
        c.plot([min(v), max(v)], [y, y], color=C["grid"], lw=1.5, zorder=1)
        for e, col, mk, lab in zip(v, ("baseline", "negative", "ours"), "sDo", ("straight lines", "old maps", "50 new curves")): c.plot(e, y, mk, ms=4, color=C[col], mec="white", mew=.4, label=lab if k == 0 else None)
    c.axhline(-8.8, color=C["muted"], lw=.5, ls=(0, (4, 3))); c.set_yticks([-k - (.6 if k > 8 else 0) for k in range(12)], [t.replace("section 1 %, other additive", "other additive") for _, t in MAPS], fontsize=6)
    c.set_xscale("log"); c.set_xticks([.1, 1, 10], ["0.1", "1", "10"]); c.set_xlabel("curve error, nN (26 of 255 points)"); c.grid(axis="y", visible=False); c.tick_params(axis="y", length=0)
    c.set_title("c  Second dataset, 12 maps", loc="left", fontweight="bold", pad=15, x=-.3); c.legend(frameon=False, fontsize=6, ncol=3, loc="lower center", bbox_to_anchor=(.33, .985), handletextpad=0, columnspacing=.6, borderpad=0)
    f.savefig(HERE / "fig2.pdf"); f.savefig(HERE / "fig2.png", dpi=200); plt.close(f)


if __name__ == "__main__":
    S.use("paper"); fig1(); fig2(); print("wrote fig1 and fig2 in", HERE.name)
