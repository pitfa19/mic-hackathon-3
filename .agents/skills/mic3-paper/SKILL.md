---
name: mic3-paper
description: Build the two-page LaTeX mini-paper for a MIC Hackathon 3 submission from the shared template. Use when making, updating, building or shortening a task's write-up, summary or paper figures.
---

# MIC Hackathon 3 mini-paper

For a private LaTeX preprint, follow [mic3-explainer](../mic3-explainer/SKILL.md) instead.

For the submission package, load `mic3-submission` first. Its Evidence rules bind every number here, and `submission.json` must be frozen before this lane starts.

The paper lives in `tasks/<id>-<owner>/submission/paper/`: `main.tex` from the template, `mic3.sty` (the shared look, a copy of `shared/submission-kit/paper/mic3.sty`), `refs.bib`, `figures/`.

## Fixed shape

Two columns, two pages maximum, sections in template order: Summary, Problem, Approach (Fig. 1), Results (one table, optional Fig. 2), Limits and next steps, Disclosure and attribution, links, references. Every task uses this shape so judges compare like with like.

To fit two pages, shrink or drop a figure and cut table rows. The font, margins and spacing stay as `mic3.sty` sets them, identical across tasks. A change to the look goes into `shared/submission-kit/paper/mic3.sty`, then gets copied into every task.

## Steps

1. **Figures.** Write `figures/make.py` that draws every figure from the frozen result files and saves vector PDFs into `figures/`. Start it with `import sys; sys.path.insert(0, "<repo>/shared/submission-kit"); import mic3style; mic3style.use("paper")`, size figures to `mic3style.PAPER_WIDTH_IN` (column 3.4 in, page 7.0 in), and colour by role: `ours`, `baseline`, `highlight` for the one number to see, `negative` for losses. Run it with `uv run --with matplotlib --with numpy python3 figures/make.py`. Real microscopy data appears in Fig. 1 or 2. Done when `make.py` regenerates every figure from scratch.
2. **Fill the factual parts.** Table rows and the conditions caption from `submission.json` `headline`. Disclosure items replace `@@PRIOR@@`, `@@CREDITS@@`, `@@AITOOLS@@` with the lists in `submission.json`. `@@BASELINE@@` names the baseline. `@@REPO@@` and `@@VIDEO@@` get the pinned links once they exist. `refs.bib` gets the challenge, the upstream methods and the datasets, each cited.
3. **Prepare the prose slots.** Above every `\owner{...}` slot, add a `% facts:` comment with the numbers, file paths and one-line points the owner needs to write that paragraph. The owner replaces each `\owner{}` with their own text.
4. **Build.** `latexmk -pdf -cd tasks/<id>-<owner>/submission/paper/main.tex`, then `pdfinfo main.pdf | grep Pages`. Look at both pages as images (`pdftoppm -r 80 -png main.pdf /tmp/<id>-page`) and fix overflow, clipped figures and widows.
5. **Gate.** `python3 tools/submission.py check <id>` lists no paper gaps once the owner pass is in. Commit `main.tex`, `refs.bib`, `figures/make.py`, the figure PDFs and `main.pdf` together.
