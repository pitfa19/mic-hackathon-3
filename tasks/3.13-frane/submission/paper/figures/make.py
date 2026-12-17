"""Draw every paper figure and table fragment for task 3.13 from the saved results of the package.

    uv run --with matplotlib --with numpy python3 figures/make.py

Reads only tasks/3.13-frane/solutions/frane/results/*.jsonl and factory/logs/*.jsonl. No simulator, no network.
Writes fig1.pdf/png (factory diagram), fig2.pdf/png (scores), table1.tex next to this file.

Where a later factory-only rerun could change the story, the code is marked RERUN: draw_outside_band() in fig1 and
the 'agent' columns of table1. Nothing here claims anything about that rerun.
"""
import collections
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
PKG = REPO / "tasks/3.13-frane/solutions/frane"
sys.path.insert(0, str(REPO / "shared/submission-kit"))

import mic3style  # noqa: E402

mic3style.use("paper")

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

C = mic3style.PALETTE
SKILLS = ["tem_autofocus", "eucentric_height", "center_c2_aperture", "find_particles", "raster_count"]


def rows(name):
    return [json.loads(line) for line in (PKG / "results" / name).read_text().splitlines() if line.strip()]


def score(runs):
    ok = sum(r["ok"] for r in runs) / len(runs)
    return ok / (1 + sum(r["seconds"] for r in runs) / len(runs) / 300)


def numbers():
    acc = rows("acceptance_701_714.jsonl")
    sub = {t: [r for r in acc if r["set"] == "B" and r["task"] == t and 701 <= r["seed"] <= 705] for t in SKILLS}
    fin = rows("final_401_428.jsonl")

    def pick(task, cases, seeds_set):
        return [r for r in fin if r["task"] == task and r["case"] in cases and r["set"] == seeds_set]

    out = {"submitted": {t: (sum(r["ok"] for r in v), len(v), score(v)) for t, v in sub.items()}}
    out["submitted"]["total"] = sum(score(v) for v in sub.values()) / 5
    groups = {
        "find_particles\npowder 401-420": ("find_particles", {"std"}),
        "raster_count\ngold 401-420": ("raster_count", {"Au"}),
        "raster_count\nother, 421-428": ("raster_count", {"Au20", "FeOx", "powder"}),
        "find_particles\nlacey 421-426": ("find_particles", {"MgO_lacey"}),
    }
    out["changed"] = {}
    for label, (task, cases) in groups.items():
        old, new = pick(task, cases, "old"), pick(task, cases, "new")
        out["changed"][label] = {"old": (sum(r["ok"] for r in old), len(old), score(old)),
                                 "new": (sum(r["ok"] for r in new), len(new), score(new))}
    calls = collections.Counter()
    tin, tout = {}, {}
    for t in SKILLS:
        log = [json.loads(line) for line in (PKG / "factory/logs" / f"{t}.jsonl").read_text().splitlines()]
        llm = [x for x in log if x["kind"] == "llm"]
        calls[t] = len(llm)
        tin[t], tout[t] = sum(x["input_tokens"] for x in llm), sum(x["output_tokens"] for x in llm)
    out["calls"], out["tin"], out["tout"] = calls, tin, tout
    return out


# ---------------------------------------------------------------- figure 1: the factory
def box(ax, x, y, w, h, text, edge, face="#ffffff", size=6.2, weight="normal", ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.25,rounding_size=0.9", fc=face, ec=edge, lw=1.0, ls=ls))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size, color=C["ink"], fontweight=weight, linespacing=1.25)


def arrow(ax, a, b, color=None, rad=0.0, ls="-", lw=1.0):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=7, lw=lw, color=color or C["ink"],
                                 connectionstyle=f"arc3,rad={rad}", ls=ls, shrinkA=0, shrinkB=0))


def draw_outside_band(ax, N):
    """RERUN: this band (the agent work outside the factory) is what a factory-only rerun of the two hard skills could change."""
    ax.add_patch(FancyBboxPatch((0.4, 0.8), 79.6, 11.0, boxstyle="round,pad=0.2,rounding_size=1.0", fc="#fff8ec", ec=C["highlight"], lw=1.0, ls=(0, (4, 2))))
    ax.text(2.0, 10.2, "OUTSIDE the factory loop (counted only in part)", fontsize=6.2, color=C["ink"], fontweight="bold", va="center")
    box(ax, 2, 1.9, 34, 6.6, "AI coding agent (Claude). On development seeds\n301-324 it sees the true particle positions; it\nfits two size factors and one contrast limit", C["highlight"], size=5.4)
    box(ax, 41, 1.9, 38, 6.6, "find_particles: about 60 lines changed. raster_count:\nrewritten, then camera axes measured in every run.\nLog: 73 calls, ~15.8 M tokens in, 78 k out", C["highlight"], size=5.4)
    arrow(ax, (36.5, 5.2), (40.6, 5.2), C["highlight"])


def fig1(N):
    fig = plt.figure(figsize=(mic3style.PAPER_WIDTH_IN["page"], 2.3))
    ax = fig.add_axes([0.004, 0.035, 0.992, 0.96])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 44)
    ax.axis("off")
    ax.grid(False)
    ours = C["ours"]
    # inputs (top)
    box(ax, 2, 37.6, 30, 5.2, "start skills: autofocus (an older AI skill),\naperture (a teammate's skill)", C["baseline"], size=5.4)
    box(ax, 38, 37.6, 32, 5.2, "a colleague's working recipe, in the work\norder of eucentric_height only", C["baseline"], size=5.4)
    # factory loop
    ax.add_patch(FancyBboxPatch((0.4, 14.6), 79.6, 19.8, boxstyle="round,pad=0.2,rounding_size=1.0", fc="#f3f8ff", ec=ours, lw=1.0))
    ax.text(2.0, 32.8, "THE FACTORY: a fixed loop, one skill at a time, 1 to 14 AI calls per skill", fontsize=6.2, fontweight="bold", va="center", color=C["ink"])
    y0, h = 19.6, 9.4
    box(ax, 2, y0, 14, h, "work order\n+ API notes\n+ own earlier\nresults", ours, size=5.6)
    box(ax, 21, y0, 14, h, "Claude Opus 5.5\nno tools\n(via `claude -p`)", ours, size=5.6)
    box(ax, 40, y0, 14, h, "a measurement\nscript, or a\nskill draft", ours, size=5.6)
    box(ax, 59, y0, 19.5, h, "simulator, seeds 101-104\nforbidden calls refused\nno hidden truth for skills", ours, size=5.6)
    ym = y0 + h / 2
    for a, b in ((16.4, 20.6), (35.4, 39.6), (54.4, 58.6)):
        arrow(ax, (a, ym), (b, ym))
    ax.plot([68.7, 68.7, 9], [y0 - 0.3, 17.4, 17.4], color=ours, lw=1.0, solid_capstyle="butt")
    arrow(ax, (9, 17.4), (9, y0 - 0.3), ours)
    ax.text(38.5, 15.7, "what happened (pass/fail, score, measurements) goes into the next prompt", fontsize=5.3, ha="center", va="center", color=C["muted"])
    # output of the loop
    box(ax, 84, y0, 15.6, h, "five skills\nplain Python\nno LLM at run time", C["good"], size=5.6, weight="bold")
    arrow(ax, (78.9, ym), (83.6, ym))
    ax.text(81.2, ym + 2.0, "best\nkept", fontsize=4.8, ha="center", color=C["muted"])
    arrow(ax, (14, 37.3), (10, y0 + h + 0.4), C["baseline"])
    arrow(ax, (50, 37.3), (28, y0 + h + 0.4), C["baseline"], rad=-0.08)
    # outside band and result
    draw_outside_band(ax, N)
    box(ax, 84, 2.2, 15.6, 9.0, "submitted\n0.942, seeds 701-705\n25 of 25 runs", C["good"], size=5.6, weight="bold")
    arrow(ax, (91.8, y0 - 0.4), (91.8, 11.9), C["good"])
    ax.text(93.0, 15.3, "3 skills\nunchanged", fontsize=4.8, va="center", color=C["muted"])
    arrow(ax, (87.5, y0 - 0.4), (80.6, 8.0), C["highlight"], rad=0.25, ls=(0, (3, 2)))
    ax.text(79.4, 13.0, "first versions of find_particles, raster_count", fontsize=4.8, ha="right", va="center", color=C["muted"])
    arrow(ax, (80.6, 5.0), (83.6, 5.0), C["highlight"])
    ax.text(91.8, 0.5, "3 label lines were added by hand", fontsize=4.8, ha="center", va="center", color=C["muted"])
    fig.text(0.006, 0.006, "Factory total: 34 AI calls, 648,960 tokens in, 354,200 out, 61 min AI time, 85 min simulator time.", fontsize=5.4, color=C["muted"], va="bottom")
    fig.savefig(HERE / "fig1.pdf")
    fig.savefig(HERE / "fig1.png", dpi=170)
    plt.close(fig)


# ---------------------------------------------------------------- figure 2: scores
def fig2(N):
    fig, (a, b) = plt.subplots(1, 2, figsize=(mic3style.PAPER_WIDTH_IN["page"], 1.75), gridspec_kw={"width_ratios": [1, 1.35]})
    names = ["tem_\nautofocus", "eucentric_\nheight", "center_c2_\naperture", "find_\nparticles", "raster_\ncount"]
    cols = [C["ours"], C["ours"], C["ours"], C["highlight"], C["highlight"]]
    vals = [N["submitted"][t][2] for t in SKILLS]
    a.bar(range(5), vals, color=cols, width=0.62)
    for i, t in enumerate(SKILLS):
        p, n, s = N["submitted"][t]
        a.text(i, s + 0.02, f"{s:.2f}\n{p}/{n}", ha="center", va="bottom", fontsize=5.8)
    a.axhline(N["submitted"]["total"], color=C["ink"], lw=0.7, ls=(0, (4, 2)))
    a.text(-0.42, 1.31, f"dashed line: mean of the five = {N['submitted']['total']:.3f}", ha="left", fontsize=6.0, fontweight="bold")
    a.set_xticks(range(5), names, fontsize=5.6)
    a.set_ylim(0, 1.4)
    a.set_ylabel("score (pass rate / (1 + s/300))")
    a.set_title("(a) submitted skills, seeds 701-705", loc="left")
    a.grid(axis="x", visible=False)
    labels = list(N["changed"])
    w = 0.36
    for i, lab in enumerate(labels):
        old, new = N["changed"][lab]["old"], N["changed"][lab]["new"]
        lose = new[0] == 0
        b.bar(i - w / 2, old[2], w, color=C["baseline"])
        b.bar(i + w / 2, new[2], w, color=C["negative"] if lose else C["highlight"])
        b.text(i - w / 2, old[2] + 0.02, f"{old[2]:.2f}\n{old[0]}/{old[1]}", ha="center", va="bottom", fontsize=5.6)
        b.text(i + w / 2, new[2] + 0.02, f"{new[2]:.2f}\n{new[0]}/{new[1]}", ha="center", va="bottom", fontsize=5.6)
    b.set_xticks(range(len(labels)), labels, fontsize=5.4)
    b.set_ylim(0, 1.4)
    b.set_title("(b) the two changed skills, before and after the agent", loc="left")
    b.grid(axis="x", visible=False)
    from matplotlib.patches import Patch
    b.legend(handles=[Patch(color=C["baseline"], label="factory version"), Patch(color=C["highlight"], label="after the agent's changes"),
                      ], loc="upper right", fontsize=5.6, frameon=False, ncol=2, bbox_to_anchor=(1.0, 1.03))
    fig.tight_layout(pad=0.4, w_pad=1.2)
    fig.savefig(HERE / "fig2.pdf")
    fig.savefig(HERE / "fig2.png", dpi=170)
    plt.close(fig)


# ---------------------------------------------------------------- table 1
def table1(N):
    """RERUN: the 'Made by' and 'Later' columns state the origin; they are the first thing a factory-only rerun could change."""
    made = {
        "tem_autofocus": ("factory (from an older AI skill)", "none"),
        "eucentric_height": ("factory; colleague's recipe in the order", "label line"),
        "center_c2_aperture": ("factory (replaced a teammate's skill)", "none"),
        "find_particles": ("factory, first version", "agent: $\\sim$60 lines"),
        "raster_count": ("factory, first version", "agent: rewritten"),
    }
    lines = []
    for t in SKILLS:
        p, n, s = N["submitted"][t]
        extra = "; 14/14 on 701--714" if t == "raster_count" else ""
        lines.append(f"    \\texttt{{{t.replace('_', chr(92) + '_')}}} & {made[t][0]} & {made[t][1]} & {N['calls'][t]} & {p}/{n}{extra} & {s:.3f} \\\\")
    body = "\n".join(lines)
    tot = f"    \\midrule\n    Organisers' example skills (only tem\\_autofocus present), seeds 1--3 & \\multicolumn{{3}}{{l}}{{no skill for four tasks}} & -- & 0.193 \\\\\n    All five, submitted & \\multicolumn{{3}}{{l}}{{factory: 34 calls, 649k tokens in, 354k out}} & 25/25 & \\textbf{{{N['submitted']['total']:.3f}}} \\\\\n"
    return ("\\begin{tabular}{@{}llllrr@{}}\n    \\toprule\n    Skill & Made by & Later & Calls & Passed & Score \\\\\n    \\midrule\n"
            + body + "\n" + tot + "    \\bottomrule\n  \\end{tabular}\n")


if __name__ == "__main__":
    N = numbers()
    fig1(N)
    fig2(N)
    (HERE / "table1.tex").write_text(table1(N))
    print(json.dumps({k: v for k, v in N.items() if k in ("submitted", "changed")}, indent=1, default=float))
