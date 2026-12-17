"""The four figures, drawn from saved/ (no simulator). Panel functions take an axis so the paper can compose them.

(a) how the agent works, on real simulated images: survey, found lines, close-up, fit
(b) error against microscope time, with the log rule and the controls
(c) public replay, per specimen: log rule against the agent
(d) what happens when the 0.85 rule is wrong, versions 1 and 2

Simulation only. Colours are the shared MIC3 roles (same values as shared/submission-kit/mic3style.py).
"""
import json

import numpy as np

from . import DATA
from . import tables

PAL = {"ink": "#1b1f24", "muted": "#6b7785", "grid": "#e3e7ec", "paper": "#ffffff", "baseline": "#91a4ba", "ours": "#3286f6", "highlight": "#e9a23b", "negative": "#d1495b", "good": "#16af79"}
W_PAGE, W_COL = 7.0, 3.4


def use_style(small=True):
    import matplotlib as mpl
    mpl.use("Agg")
    mpl.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"], "font.size": 8 if small else 10, "axes.titlesize": 8.5 if small else 10.5,
                         "axes.labelsize": 8 if small else 10, "axes.edgecolor": PAL["ink"], "axes.labelcolor": PAL["ink"], "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                         "grid.color": PAL["grid"], "xtick.color": PAL["muted"], "ytick.color": PAL["muted"], "text.color": PAL["ink"], "figure.facecolor": "white", "axes.facecolor": "white",
                         "lines.linewidth": 1.3, "savefig.dpi": 200, "savefig.bbox": "tight", "pdf.fonttype": 42})


def _tag(ax, s):
    ax.set_title(s, loc="left", fontsize=8.5, color=PAL["ink"], pad=3)


# ---------------------------------------------------------------------------------------------------------- (a) how it works
def example():
    E = np.load(DATA / "example_S12.npz", allow_pickle=False)
    off = E["lines_off"]; lines = [E["lines_xy"][off[i]:off[i + 1]] for i in range(len(off) - 1)]
    return dict(survey=E["survey"], px=float(E["survey_px_nm"]), lines=lines, close=E["close"], cpx=float(E["close_px_nm"]), th=float(E["close_theta"]), at=E["close_at"], fit=json.loads(str(E["fit"])),
                line=int(E["close_line"]), stop=int(E["stop"]))


def refit(ex):
    """Re-measure the example close-up with the frozen fit (no simulator): returns the straightened profile and the fitted model."""
    import tubefit
    return tubefit.measure(ex["close"].astype(np.float32) / 16, ex["cpx"], -400., 5.2e-5, 30., 16., ex["th"], .25)


def panels_how(axs, ex=None, fit=None):
    ex = ex or example(); fit = fit or refit(ex); n = ex["survey"].shape[0]; h = n * ex["px"] / 2
    a, b, c, d = axs
    from scipy import ndimage
    sv = ndimage.gaussian_filter(ex["survey"].astype(float), 2.5); lo, hi = np.quantile(sv, [.005, .995]); sv = np.clip((sv - lo) / (hi - lo), 0, 1)    # smoothed for display only
    for x in (a, b):
        x.imshow(sv, cmap="gray", extent=[-h, h, h, -h], interpolation="bilinear"); x.grid(False); x.set_xticks([-1000, 0, 1000]); x.set_yticks([-1000, 0, 1000]); x.tick_params(labelsize=6.5)
    a.set_xlabel("nm"); a.set_ylabel("nm"); _tag(a, "1. survey 2 × 2 µm, 1 s")
    for i, L in enumerate(ex["lines"]):
        pick = i == ex["line"]; b.plot(L[:, 0], L[:, 1], "-", color=PAL["highlight"] if pick else PAL["good"], lw=1.6 if pick else 0.9)
    b.plot(*ex["at"], "o", mfc="none", mec=PAL["negative"], ms=7, mew=1.3); b.set_xlabel("nm"); b.set_ylabel("nm"); _tag(b, "2. lines (orange: target)")
    k = ex["close"].astype(float); k = k / np.median(k); lo, hi = np.quantile(k, [.01, .99]); r = k.shape[0] * ex["cpx"] / 2
    c.imshow(np.clip((k - lo) / (hi - lo), 0, 1), cmap="gray", extent=[-r, r, r, -r]); c.grid(False); c.set_xticks([-40, 0, 40]); c.set_yticks([-40, 0, 40]); c.tick_params(labelsize=6.5); c.set_xlabel("nm"); c.set_ylabel("nm"); _tag(c, "3. close-up, 0.5 s")
    u, p, m = fit["u"], fit["prof"], fit["model"]; d.plot(u, p, color=PAL["baseline"], lw=1.0, label="straightened image"); d.plot(u, m, color=PAL["ours"], lw=1.4, label="fitted walls")
    d.set_xlabel("across the tube (nm)"); d.set_ylabel("intensity (grey: image, blue: fit)", fontsize=6.5); d.set_yticks([]); _tag(d, f"4. fit: {fit['d']:.2f} nm, {fit['walls']} walls")
    d.grid(False)


def fig_how(path, ex=None, fit=None):
    import matplotlib.pyplot as plt
    use_style(); fig, axs = plt.subplots(1, 4, figsize=(W_PAGE, 2.0), gridspec_kw=dict(width_ratios=[1, 1, 1, 1.15])); panels_how(axs, ex, fit); fig.tight_layout(pad=.4)
    _save(fig, path)


# ---------------------------------------------------------------------------------------------------------- (b) error against time
def panel_time(ax, labels=True, title=None):
    T = tables.time_curve(); t = T["times"]; own = np.array(T["own"]); se = np.array(T["own_se"])
    ax.fill_between(t, own - se, own + se, color=PAL["ours"], alpha=.15, lw=0)
    ax.plot(t, T["nearest"], "-o", color=PAL["highlight"], ms=3, label="images of another specimen")
    ax.plot(t, T["shared"], "-o", color=PAL["negative"], ms=3, label="pooled shared images")
    ax.axhline(T["rule"], color=PAL["baseline"], lw=1.4, label=f"reactor log only ({T['rule']:.2f})")
    ax.plot(t, own, "-o", color=PAL["ours"], ms=3.5, lw=1.7, label="images of this specimen")
    ax.annotate(f"{own[5]:.2f} nm at 60 s", (60, own[5]), (66, .02 + own[5] + .5), color=PAL["ink"], fontsize=7.5, arrowprops=dict(arrowstyle="-", color=PAL["muted"], lw=.6))
    ax.set(ylim=(0, 3.2), xlim=(-2, 122), xlabel="simulated microscope time per specimen (s)", ylabel="mean error (nm, 1-Wasserstein)")
    ax.legend(frameon=False, fontsize=6.0, loc="center right", bbox_to_anchor=(1.0, .50), title="all + the reactor log", title_fontsize=6.0) if labels else None
    _tag(ax, title or "(a) error against microscope time, 27 test recipes (band ±1 s.e.)")


def panel_each(ax, title=None):
    A, _ = tables.step6(); k = tables.K60
    S = sorted(A, key=lambda x: (x["second"], x["rule"])); y = np.arange(len(S)) + np.array([.8 * x["second"] for x in S]); r = np.array([x["rule"] for x in S]); o = np.array([x["curve"]["own"][k] for x in S])
    ax.hlines(y, np.minimum(r, o), np.maximum(r, o), color=PAL["grid"], lw=1.6, zorder=1)
    ax.plot(r, y, "o", color=PAL["baseline"], ms=3.8, label="log only"); ax.plot(o, y, "o", color=PAL["ours"], ms=3.8, label="with 60 s of images")
    ax.set_yticks(y); ax.set_yticklabels([x["name"] for x in S], fontsize=5.5); ax.grid(axis="y", visible=False); ax.set(xlabel="error (nm)", ylim=(-.8, y.max() + 1)); ns = sum(x["second"] for x in S)
    ax.axhline(y[-ns] - .6, color=PAL["muted"], lw=.5, ls=(0, (3, 3))); ax.text(ax.get_xlim()[1], y[-ns] - .3, "hidden second group (above)", ha="right", va="top", fontsize=6, color=PAL["muted"])
    ax.legend(frameon=False, fontsize=6.3, loc="lower right"); _tag(ax, title or "(b) each test recipe at 60 s")


def fig_time(path):
    import matplotlib.pyplot as plt
    use_style(); fig, (a, b) = plt.subplots(1, 2, figsize=(W_PAGE, 3.3), gridspec_kw=dict(width_ratios=[1.25, 1])); panel_time(a); panel_each(b); fig.tight_layout(pad=.5); _save(fig, path)


# ---------------------------------------------------------------------------------------------------------- (c) public replay
def panel_replay(ax, row_font=6, title=None, legend_fs=6.3):
    R = tables.replay(); names = np.array(R["names"]); log = np.array(R["log"]); v1 = np.array(R["v1"]); order = np.argsort(log - v1)         # biggest gain at the top
    y = np.arange(len(names)); lo, hi = log[order], v1[order]; worse = hi > lo
    ax.hlines(y, np.minimum(lo, hi), np.maximum(lo, hi), color=np.where(worse, PAL["negative"], PAL["grid"]), lw=2.2, zorder=3 if False else 1)
    ax.plot(lo, y, "o", color=PAL["baseline"], ms=3.4, label=f"log rule (mean {R['mean']['log']:.2f})"); ax.plot(hi[~worse], y[~worse], "o", color=PAL["ours"], ms=3.4, label=f"agent (mean {R['mean']['v1']:.2f})")
    ax.plot(hi[worse], y[worse], "o", color=PAL["negative"], ms=4.2, mec="white", mew=.4, zorder=4, label="agent, worse than log")
    lab = [n + (" *" if n in ("S15", "S24") else "") for n in names[order]]; ax.set_yticks(y); ax.set_yticklabels(lab, fontsize=row_font); ax.grid(axis="y", visible=False)
    ax.set(xlabel="error (nm, 1-Wasserstein)", ylim=(-.8, len(y) - .2)); ax.legend(frameon=False, fontsize=legend_fs, loc="lower right", bbox_to_anchor=(1.0, .09))
    ax.text(.99, .47, f"{R['v1_over_log']['better']} better, {R['v1_over_log']['worse']} worse (red)\n* opened by an earlier agent", transform=ax.transAxes, ha="right", fontsize=6.3, color=PAL["muted"])
    _tag(ax, title or "(c) public replay, 25 specimens (not blind)")


def fig_replay(path):
    import matplotlib.pyplot as plt
    use_style(); fig, ax = plt.subplots(figsize=(W_COL * 1.35, 4.1)); panel_replay(ax, 7); fig.tight_layout(pad=.5); _save(fig, path)


# ---------------------------------------------------------------------------------------------------------- (d) rule wrong
def panel_rule(ax, tag="test", title=None):
    X = tables.stress()[tag]; f = np.array(X["off"]); o = np.argsort(f)
    ax.plot(f[o], np.array(X["rule"])[o], "-o", color=PAL["baseline"], ms=3, label="log rule")
    ax.plot(f[o], np.array(X["v1"])[o], "-o", color=PAL["ours"], ms=3, label="version 1 (trusts the rule)")
    ax.plot(f[o], np.array(X["v2"])[o], "-s", color=PAL["highlight"], ms=3, label="version 2 (rule may be wrong)")
    ax.axvline(1, ymax=.6, color=PAL["muted"], lw=.6, ls=(0, (3, 3))); ax.set(xlabel="the 0.85 constant multiplied by", ylabel="mean error (nm)", ylim=(0, 2.05)); ax.legend(frameon=False, fontsize=6.3, loc="upper left")
    _tag(ax, title or f"(d) 0.85 rule made wrong, {X['n']} {'test' if tag == 'test' else 'development'} recipes")


def fig_rule(path):
    import matplotlib.pyplot as plt
    use_style(); fig, (a, b) = plt.subplots(1, 2, figsize=(W_PAGE, 2.7), sharey=True); panel_rule(a, "test"); panel_rule(b, "dev"); b.set_ylabel(""); fig.tight_layout(pad=.5); _save(fig, path)


def _save(fig, path):
    import matplotlib.pyplot as plt
    path = str(path); fig.savefig(path + ".png", dpi=160); fig.savefig(path + ".pdf"); plt.close(fig)


def make_all(outdir):
    import pathlib
    out = pathlib.Path(outdir); out.mkdir(parents=True, exist_ok=True)
    ex = example(); fit = refit(ex)
    fig_how(out / "fig_a_how_it_works", ex, fit); fig_time(out / "fig_b_error_vs_time"); fig_replay(out / "fig_c_public_replay"); fig_rule(out / "fig_d_rule_wrong")
    return [p.name for p in sorted(out.glob("fig_*.png"))]
