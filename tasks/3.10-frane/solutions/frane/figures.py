"""Figures drawn from the saved results only. Colours follow the team's paper style (same hex values as shared/submission-kit).

Fig. 1  what the alarm sees: three damaged scans (onset in 1, 10, 50 lines) and a clean scan without and with one glitch line.
Fig. 2  result and limits: (a) next to the baseline and the public entries, (b) delay against onset speed, (c) false alarms.
All scans in Fig. 1 come from our own runs of the organisers' simulator (surfaces: analytic). No organiser image is shown.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

import report  # noqa: E402

C = dict(ink="#1b1f24", muted="#6b7785", grid="#e3e7ec", baseline="#91a4ba", ours="#3286f6", highlight="#e9a23b", negative="#d1495b", good="#16af79")
COLUMN, PAGE = 3.4, 7.0


def style():
    matplotlib.rcParams.update({
        "font.family": "sans-serif", "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"], "font.size": 7,
        "axes.titlesize": 7.5, "axes.labelsize": 7, "axes.edgecolor": C["ink"], "axes.labelcolor": C["ink"], "axes.spines.top": False,
        "axes.spines.right": False, "axes.grid": False, "xtick.color": C["muted"], "ytick.color": C["muted"], "text.color": C["ink"], "axes.linewidth": 0.6,
        "xtick.major.width": 0.5, "ytick.major.width": 0.5, "xtick.major.size": 2.5, "ytick.major.size": 2.5, "pdf.fonttype": 42,
        "figure.facecolor": "white", "axes.facecolor": "white", "savefig.dpi": 300, "savefig.bbox": "tight",
    })


def example_panels():
    """(title, image key, p key, onset line or None, glitch line or None)"""
    return [("Fracture, 1-line onset", "A0", True, False), ("Same, 10 lines", "A10", True, False),
            ("Same, 50 lines", "A50", True, False), ("Clean scan", "C0", False, False), ("Clean + 1 glitch line", "C1", False, True)]


def fig1(res_dir=report.RES):
    z = np.load(Path(res_dir) / "example_scans.npz")
    tau = float(z["tau_official"])
    fig = plt.figure(figsize=(PAGE, 2.2))
    gs = fig.add_gridspec(1, 10, width_ratios=[1, .5] * 5, wspace=.12, left=.04, right=.995, top=.86, bottom=.08)
    for k, (title, key, damaged, glitch) in enumerate(example_panels()):
        im, p = z[f"{key}_image"].astype(float), z[f"{key}_p"]
        ai, ap = fig.add_subplot(gs[0, 2 * k]), fig.add_subplot(gs[0, 2 * k + 1])
        lo, hi = np.quantile(im, [.01, .995])
        ai.imshow(im, cmap="gray", vmin=lo, vmax=hi, extent=(0, 1024, 1024, 0), aspect="auto", interpolation="nearest")
        ai.set_xticks([])
        ai.set_title(title, fontsize=6.6, loc="left", pad=3)
        a = int(np.flatnonzero(p >= tau)[0]) if (p >= tau).any() else None
        marks = []
        if damaged:
            on = int(z["A_onset"])
            marks.append((on, C["highlight"], "--"))
        if glitch:
            marks.append((int(z["C_glitch_line"]), C["negative"], ":"))
        if a is not None:
            marks.append((a, C["ours"], "-"))
        for y, col, ls in marks:
            ai.axhline(y, color=col, lw=1.1, ls=ls)
            ap.axhline(y, color=col, lw=1.1, ls=ls)
        ap.plot(p, np.arange(1024), color=C["ink"], lw=.7)
        ap.axvline(tau, color=C["muted"], lw=.5)
        ap.set_ylim(1024, 0)
        ap.set_xlim(0, 1.02)
        ap.set_xticks([0, 1])
        ap.set_yticks([])
        ap.spines["left"].set_visible(False)
        ap.tick_params(axis="y", length=0)
        if k == 0:
            ai.set_ylabel("scan line (time runs down)")
        else:
            ai.set_yticks([])
        if damaged:
            ai.text(1010, min(on + 26, 1010), f"alarm {a - on} lines later" if a is not None else "no alarm", color="white", fontsize=6, ha="right", va="top",
                    bbox=dict(fc=C["ink"], ec="none", pad=1.0, alpha=.75))
        elif a is not None:
            ai.text(1010, a + 26, "FALSE ALARM", color="white", fontsize=6, ha="right", va="top", bbox=dict(fc=C["negative"], ec="none", pad=1.0))
        else:
            ai.text(1010, 40, "no alarm", color="white", fontsize=6, ha="right", va="top", bbox=dict(fc=C["ink"], ec="none", pad=1.0, alpha=.75))
        ap.set_xlabel("alarm score", fontsize=6, labelpad=1)
    fig.legend(handles=[plt.Line2D([], [], color=C["highlight"], ls="--", lw=1.1, label="tip changes"), plt.Line2D([], [], color=C["ours"], lw=1.1, label="alarm"),
                        plt.Line2D([], [], color=C["negative"], ls=":", lw=1.1, label="glitch line"), plt.Line2D([], [], color=C["muted"], lw=.6, label="alarm limit")],
               loc="upper right", ncol=4, frameon=False, fontsize=6.4, bbox_to_anchor=(.995, 1.02), handlelength=1.6, columnspacing=1.0)
    return fig


def fig2(N):
    R = N["robustness"]
    fig = plt.figure(figsize=(PAGE, 2.15))
    ax = [fig.add_axes([.125, .17, .20, .64]), fig.add_axes([.435, .17, .15, .64]), fig.add_axes([.765, .17, .225, .64])]
    # (a) caught / early / missed
    a = ax[0]
    o, b = N["official"]["val"], N["baseline"]
    rows = [("This work", o["valid"], o["early"], o["missed"], f"{o['mean']:.0f} | {o['median']:.0f}"),
            ("uegn *", 33, 1, 6, "113 | 2.5"), ("AIxiaolong275 *", 26, 2, 12, "200 | 168"), ("Organisers' baseline", b["valid"], b["early"], b["missed"], f"{b['mean']:.0f} | {b['median']:.0f}")]
    y = np.arange(len(rows))[::-1]
    left = np.zeros(len(rows))
    for j, (col, lab) in enumerate(((C["ours"], "caught"), (C["highlight"], "too early"), (C["baseline"], "missed"))):
        v = np.array([r[1 + j] for r in rows], float)
        a.barh(y, v, left=left, color=col, height=.58, edgecolor="white", lw=.8, label=lab)
        for l, w, yy in zip(left, v, y):
            if w >= 3:
                a.text(l + w / 2, yy, f"{int(w)}", ha="center", va="center", fontsize=6.4, color="white" if j != 1 else C["ink"], fontweight="bold")
        left += v
    for yy, r in zip(y, rows):
        a.text(42, yy, r[4], ha="left", va="center", fontsize=6.2)
    a.text(42, len(rows) - .38, "mean | median\ndelay, lines", fontsize=5.8, color=C["muted"], va="bottom")
    a.set_yticks(y, [r[0] for r in rows], fontsize=6.4)
    a.set_xlim(0, 58)
    a.set_xticks([0, 10, 20, 30, 40])
    a.set_ylim(-.5, len(rows) + .3)
    a.set_xlabel("40 damaged validation scans (simulated damage)", fontsize=6.2)
    a.spines["left"].set_visible(False)
    a.tick_params(axis="y", length=0)
    a.set_title("(a) Final result, scored once", loc="left", fontsize=7, x=-.55, pad=14)
    a.legend(frameon=False, fontsize=5.8, loc="lower left", bbox_to_anchor=(-.02, 1.0), ncol=3, handlelength=1.0, columnspacing=.9, borderaxespad=0)
    # (b) delay against onset speed, 120 abrupt-type damaged scans
    b_ = ax[1]
    xs = np.arange(3)
    d = [R["damaged"]["official"][c]["abrupt"] for c in ("A0", "A10", "A50")]
    for key, col, mk, lab, dx in (("median", C["ours"], "o", "median", -.05), ("mean", C["highlight"], "s", "mean", .05)):
        v = np.array([x[key] for x in d])
        err = np.array([[x[key] - x[f"{key}_ci"][0], x[f"{key}_ci"][1] - x[key]] for x in d]).T
        b_.errorbar(xs + dx, v, yerr=err, color=col, marker=mk, ms=3.5, lw=.9, capsize=1.8, label=lab)
        for xx, vv in zip(xs, v):
            b_.text(xx + dx + .12, vv, f"{vv:.0f}" if vv >= 10 else f"{vv:.1f}", fontsize=5.8, ha="left", va="center", color=col)
    b_.set_xticks(xs, ["1 line", "10", "50"])
    b_.set_xlim(-.45, 2.9)
    b_.set_ylim(-12, 250)
    b_.set_xlabel("onset spread over (lines)\n120 abrupt-type damaged scans", fontsize=6.2)
    b_.set_ylabel("delay, lines (95 % interval)", fontsize=6.4)
    b_.set_title("(b) Slower onset, later alarm", loc="left", fontsize=7, pad=14)
    b_.legend(frameon=False, fontsize=5.8, loc="lower left", bbox_to_anchor=(-.02, 1.0), ncol=2, handlelength=1.0, borderaxespad=0)
    b_.grid(axis="y", color=C["grid"], lw=.5)
    # (c) clean scans with alarm, with intervals
    c = ax[2]
    cells = ["C0", "C2_zramp", "C2_latdrift", "D_rough", "B_clean", "C1_0.5nm", "C1_1nm", "C1_2nm", "C1_5nm"]
    labels = ["clean control", "slow height drift", "slow sideways drift", "rough textures", "flat surface", "glitch 0.5 nm", "glitch 1 nm", "glitch 2 nm", "glitch 5 nm"]
    yy = np.arange(len(cells))[::-1]
    for y_, cell in zip(yy, cells):
        r = R["clean"]["official"][cell]
        col = C["negative"] if cell.startswith("C1") else C["ours"]
        c.errorbar(100 * r["rate"], y_, xerr=[[100 * (r["rate"] - r["ci"][0])], [100 * (r["ci"][1] - r["rate"])]], color=col, marker="o", ms=3.2, lw=.9, capsize=1.6)
        c.text(100 * r["ci"][1] + 2.5, y_, f"{r['k']}/{r['n']}", fontsize=5.8, va="center", color=col)
    c.axvline(5, color=C["muted"], lw=.6, ls="--")
    c.set_yticks(yy, labels, fontsize=6.2)
    c.set_xlim(-2, 95)
    c.set_ylim(-.6, len(cells) - .3)
    c.set_xlabel("clean scans with an alarm, % (95 % interval)", fontsize=6.4)
    c.set_title("(c) False alarms, 120 new clean scans each", loc="left", fontsize=7, x=-.6, pad=14)
    c.text(6.5, -.35, "dashed: 5 %", fontsize=5.6, color=C["muted"], va="center")
    c.grid(axis="x", color=C["grid"], lw=.5)
    c.tick_params(axis="y", length=0)
    return fig


def save_all(N, out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    style()
    for name, fig in (("fig1", fig1()), ("fig2", fig2(N))):
        for ext in ("pdf", "png"):
            fig.savefig(out / f"{name}.{ext}")
        plt.close(fig)
    return sorted(p.name for p in out.iterdir())
