# What only Frane can do · task 3.13 (AI skill factory)

Form deadline: **Fri 18 Dec, 05:59 Zagreb**. Team target: 04:00. Everything here is local. Nothing has been published, sent or asked. No video was built (not asked).

Already done: the package in `solutions/frane` (submitted skills byte-identical, 17 tests that need no simulator, all 50 checksums), the older first factory version kept and named in `solutions/frane/first_factory_version_16dec`, Lovro's and P2's folders untouched, the task record and board pages (page 645 words), `submission.json`, a 2-page paper PDF with empty text slots, figures drawn from the saved runs, EDMORE licence text and notices, a teammate review sheet ([REVIEW.md](REVIEW.md)) and a ready export copy in `~/mic-agents/export313`.

## 1. Places that would change if the factory-only rerun changes the story

A rerun of the factory alone for the two hard skills (find_particles, raster_count) is running on the Mac mini until at most 17:00. **Nothing in the package says what it will show.** If it gives a factory-made version of either skill that the preset rule accepts, these places change; if not, they stay. Find them with `grep -rn "RERUN" tasks/3.13-frane` (the text files carry a `RERUN` tag; the JSON files cannot, so they are listed below by field name).

| Place | What in it depends on the rerun |
|---|---|
| `solutions/frane/README.md` | paragraph "Not everything is the factory's work"; table "Who made what" (columns "changed later by an agent", "made by the factory"); the line about `PLAN_FACTORY_RERUN.md` |
| `solutions/frane/HISTORY.md` | section "How much came from the automatic factory?" and the "what an agent changed later" column |
| `solutions/frane/REPORT.md` | second paragraph ("They are not purely the factory's output"); section 1 |
| `solutions/frane/PLAN_FACTORY_RERUN.md` | title says "not started"; the whole file is the plan |
| `submission/paper/main.tex` | Summary facts; Approach facts and slot; Fig. 1 caption and facts; Results facts (origin and Fig. 2(b)); Limits facts; Disclosure bullets |
| `submission/paper/figures/make.py` | `draw_outside_band()` (orange band of Fig. 1), `table1()` (columns "Made by", "Later"), Fig. 2(b) |
| `submission/submission.json` | `headline.origin_say_early`, `headline.never_quote_as_submitted`, `prior_work`, `ai_tools`, and your `description` |
| `tasks/3.13-frane/task.json` | `best`, the first lines of `findings`, `next[0]`, `submission`; then `python3 tools/board.py` and keep the task page under 650 words (`python3 -m unittest discover -s tools`) |
| `submission/REVIEW.md` | table row "Origin of the skills" and weak spot 1 |
| `~/mic-agents/export313` | its `README.md` is a copy of `solutions/frane/README.md`; refresh it, `python3 -m unittest discover -s tests` and `shasum -a 256 -c SHA256SUMS` after any change to a checksummed file (re-make the lines of the changed doc files only) |

What does **not** change with the rerun: the submitted skills' own numbers (0.942, 25 of 25 on seeds 701-705, counting 14 of 14 on 701-714), the limits (lacey carbon 0 of 6, no tiling and stitching, fitted factors) and the old-version numbers, which stay labelled as old.

## 2. Your list, in order

1. **Team review first.** Send [REVIEW.md](REVIEW.md) to Fabijan and Lovro. Lovro: please read the paragraph about your skills in `solutions/frane/README.md` ("About the teammate's skills") and the Lovro bullet in the Results facts of `paper/main.tex`.
2. **Fill in the names.** `shared/submission-kit/team.json`: team name, surnames, emails, affiliations, roles. Then replace the `TODO` names at the top of `paper/main.tex`. (`tools/submission.py check 3.13` fails until this is done.)
3. **Write the paper text.** Replace each red `\owner{...}` in `paper/main.tex` (6 slots: summary, problem, approach, Fig. 1 caption, results, limits). The facts are in the `% facts` comments above each slot. **Say early: simulator only; three of five skills are the factory's alone; an AI coding agent outside the factory later changed find_particles and rewrote raster_count; a colleague's working recipe was in one work order; three label lines were added by hand.** Use the wording below.
4. **Write the description** in `submission.json`, field `description`, 500 characters at most.
5. **Confirm four things only you know:**
   - `ai_tools`: the factory called Claude Opus 5.5 through the signed-in `claude` command. Add the tag "Claude API credits" to `modality_tags` only if hackathon API credits were used (it is not set).
   - `prior_work`: the dates of the two factory start skills (an older AI autofocus from the P2 swarm, a teammate's aperture skill) are not recorded in the repo. State them.
   - **Who wrote `factory/start/center_c2_aperture.py`** (the notes only say "a teammate") and who typed the three label lines (the notes only say "by hand"). The licence needs that teammate's agreement.
   - Which of the agent's work orders (seeds, "adopt only if better", the rebuild of raster_count) a person decided. The files do not show it, so the paper says so.
6. **Pick a licence for our own code** with the teammate (none yet; README and paper say so). Until then nobody may reuse it. The EDMORE part (Apache-2.0 text, NOTICE, change note) is already in `solutions/frane/third_party/`.
7. **Say yes or no to publishing.** The public code is ready in `~/mic-agents/export313`. It goes online only after your yes: `gh repo create pitfa19/mic3-3.13-skill-factory --public`. After the push: pin the links in `submission.json` and `main.tex`, rebuild with `tectonic main.tex` from `paper/`, copy `main.pdf` to `paper.pdf` in the repo.
8. **Video.** Not built. The video lane (`mic3-video`) can start from the facts in `main.tex`.
9. **Send the form.** `python3 tools/submission.py form 3.13` prints the answers. You tick the two agreement boxes yourself.

## Wording to keep

- "The submitted skills score **0.942**: **25 of 25** runs passed on seeds 701-705, the counting skill **14 of 14** on seeds 701-714, **organisers' scorer, simulator only**."
- Never quote as results of the submitted version: stored camera axes **25/25 and 0.946 on 601-605**, **36/36 on 401-428** (factory version 19/36), the first factory run's 0.905 and 0.934. They belong to older versions and are always labelled so.
- Limits, always: lacey carbon **0 of 6**, **no tiling and stitching**, **fitted factors** (two size factors, one contrast limit, on development seeds 301-324).
- Fair to Lovro: their aperture skill scored 0 of 10 on seeds 501-510 only after the scorer's beam setting changed (10 of 10 when the earlier start state was restored).
- The agent's work is **counted only in part** (73 calls, about 15.8 M tokens in, 78 k out, both skills together); the factory itself is fully counted (34 calls).

## Space in the paper

2 pages with the slots empty. With about 60 / 100 / 150 / 20 / 170 / 150 words in the six slots (summary, problem, approach, caption, results, limits) it was checked to stay on 2 pages; 60 / 110 / 170 / 20 / 190 / 170 gave 3 pages.

## One command each

- Tests, no simulator: `cd tasks/3.13-frane/solutions/frane && python3 -m unittest discover -s tests` and `shasum -a 256 -c SHA256SUMS`.
- The acceptance verdict: `python3 runner/judge.py results/acceptance_701_714.jsonl` (prints `VERDICT: B (h/new)`; B = submitted, A = older stored-axes version).
- Rebuild the figures: `~/mic-agents/.venv/bin/python tasks/3.13-frane/submission/paper/figures/make.py` (or `uv run --with matplotlib --with numpy python3 figures/make.py`).
- Do not run the simulator for this task on the MacBook; those simulators belong to the 3.11 swarm.
