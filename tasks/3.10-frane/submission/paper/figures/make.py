"""Draw every paper figure and table fragment from the saved results of the package (solutions/frane/results).

    uv run --with matplotlib --with numpy --with scipy python3 figures/make.py

Figures use the package's drawing code (solutions/frane/figures.py) so the paper and `reproduce.py` show the same thing.
Writes fig1.pdf/png, fig2.pdf/png, table1.tex, table2.tex next to this file. No scan, no network.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO / "shared/submission-kit"))
sys.path.insert(0, str(REPO / "tasks/3.10-frane/solutions/frane"))

import mic3style  # noqa: E402

mic3style.use("paper")

import figures  # noqa: E402
import report  # noqa: E402


def pct(x):
    return f"{100 * x:.0f}\\,\\%" if x >= .1 else f"{100 * x:.1f}\\,\\%"


def table1(N):
    o, s, b = N["official"]["val"], N["strict"]["val"], N["baseline"]
    E = report.PUBLIC_ENTRIES
    rows = [
        ("Organisers' baseline", f"{b['valid']} / {b['early']} / {b['missed']}", f"{b['mean']:.1f}", f"{b['median']:.0f}", f"{b['clean_alarms']}"),
        ("uegn\\textsuperscript{*}", "33 / 1 / 6", f"{E['uegn/hackathon-project']['mean']}", "2.5", "--"),
        ("AIxiaolong275 v6\\textsuperscript{*}", "26 / 2 / 12", f"{E['AIxiaolong275, detector v6']['mean']:.1f}", "168.5", "--"),
        ("\\textcolor{ours}{\\textbf{Ours, official rule}}", f"\\textbf{{{o['valid']} / {o['early']} / {o['missed']}}}", f"\\textbf{{{o['mean']:.1f}}}", f"\\textbf{{{o['median']:.0f}}}", f"{o['clean_alarms']['k']}"),
        ("Ours, strict limit", f"{s['valid']} / {s['early']} / {s['missed']}", f"{s['mean']:.1f}", f"{s['median']:.0f}", f"{s['clean_alarms']['k']}"),
    ]
    body = "\n".join("    " + " & ".join(r) + " \\\\" for r in rows)
    return ("\\begin{tabular}{@{}lrrrr@{}}\n    \\toprule\n    Method & Caught / early / missed & Mean & Median & Clean alarms \\\\\n    \\midrule\n"
            + body + "\n    \\bottomrule\n  \\end{tabular}\n")


def table2(N):
    R = N["robustness"]
    rows = []
    for cell, lab in (("A0", "1 line"), ("A10", "10 lines"), ("A50", "50 lines")):
        d = R["damaged"]["official"][cell]["abrupt"]
        med = f"{d['median']:.0f}" if d["median"] == int(d["median"]) else f"{d['median']:.1f}"
        rows.append(f"    Onset over {lab} & {d['valid']} / {d['n']} & {d['mean']:.0f} / {med} \\\\")
    clean = []
    for cell, lab in (("C0", "none (control)"), ("C1_0.5nm", "one glitch line, 0.5\\,nm"), ("C1_1nm", "one glitch line, 1\\,nm"), ("C1_2nm", "one glitch line, 2\\,nm"),
                      ("C1_5nm", "one glitch line, 5\\,nm"), ("C2_zramp", "slow height drift"), ("C2_latdrift", "slow sideways drift"), ("D_rough", "rough textures"), ("B_clean", "flat surface")):
        a, c = R["clean"]["official"][cell], R["clean"]["strict"][cell]
        f = (lambda t: f"\\textcolor{{negative}}{{{t}}}") if cell.startswith("C1") else (lambda t: t)
        clean.append(f"    {lab} & {f(str(a['k']) + ' (' + pct(a['rate']) + ')')} & {f(str(c['k']) + ' (' + pct(c['rate']) + ')')} \\\\")
    return ("\\begin{tabular}{@{}lrr@{}}\n    \\toprule\n    \\multicolumn{3}{@{}l}{\\emph{120 abrupt-type damaged scans, official threshold}} \\\\\n    & Caught & Mean / median delay \\\\\n    \\midrule\n"
            + "\n".join(rows) + "\n    \\midrule\n    \\multicolumn{3}{@{}l}{\\emph{120 new clean scans each, scans with an alarm}} \\\\\n    Change & Official & Strict \\\\\n    \\midrule\n"
            + "\n".join(clean) + "\n    \\bottomrule\n  \\end{tabular}\n")


if __name__ == "__main__":
    N = report.numbers()
    print(figures.save_all(N, HERE))
    (HERE / "table1.tex").write_text(table1(N))
    (HERE / "table2.tex").write_text(table2(N))
