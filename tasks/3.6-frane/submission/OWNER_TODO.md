# What only Frane can do · task 3.6

Form deadline: **Fri 18 Dec, 05:59 Zagreb**. Team target: 04:00. Everything here is local. Nothing has been published or sent. **No video was built** (see item 5).

Already done: the agent package (`solutions/frane/`, one command `python3 reproduce.py`, about 30 s, no simulator), a live command for one training specimen (`run_live.py`) and a command for the organizers' hidden folder (`organiser_run.py`), 27 tests, an executed notebook, four figures, the electron dose per specimen, paper figures and a two-page paper with **empty prose slots** (`paper/main.tex`), a teammate review sheet ([REVIEW.md](REVIEW.md)).

**Honest status in one line:** simulation only; 0.152 against 0.430 nm on 25 public-replay specimens (not blind; S15 and S24 were opened earlier; without them 0.158 against 0.391), 19 better and 6 worse; it depends on the 0.85 rule. Say all of that every time you quote the headline.

## Your list, in order

1. **Team review first.** Send [REVIEW.md](REVIEW.md) to Fabijan and Lovro.
2. **Fill in the names.** `shared/submission-kit/team.json` (team name, surnames, emails, affiliations, roles; shared file, agree first). Then replace the `TODO` names at the top of `paper/main.tex`.
3. **Write the paper text.** In `paper/main.tex` replace each red `\owner{...}`: there are 7 (summary, problem, approach, two figure captions, results, limits; the checker prints 8 because line 2 of the file names the macro). Facts are in the `% facts` comments above each slot. **Say plainly:** simulation only; public replay not blind; depends on the 0.85 rule; thin single tubes under 1 nm mostly missed; one specimen varies by about 0.2 nm between runs; length does not work well enough; settings fixed by hand; the limit for version 2 was doubled after a failed first choice.
4. **Write the description** in `submission.json`, field `description`, 500 characters at most (the paper summary can be the same text).
5. **Video:** none built, as agreed. If you want one later, the honest story is "an agent that beats the reactor-log rule on a replay, and why that depends on one rule".
6. **Check two things only you can confirm:** the AI tools line (it lists Claude Code only; add others you used, and the tag "Claude API credits" if applicable), and the `prior_work` list (dates of the earlier swarm audits are not confirmed; the baseline script is the 14 Dec catalyst-size one).
7. **Say yes or no to publishing.** A ready copy of the public code is in `~/mic-agents/export36` (no raw simulator output, about 7 MB). It goes online only after your yes. **Pick a licence:** the package holds a small table of training-recipe parameters (`saved/train_recipes.json`) derived from the organizers' GPL-3.0-or-later files and credits them; none of their code is copied. A GPL-compatible licence is the safe choice; or delete that table and load `train/*.toml` through `--train` (the code supports both). Then fill `links.repo` and `links.paper` and replace `@@REPO@@`, `@@VIDEO@@` in `paper/main.tex`.
8. **Line 1 of the recipes (decide, and say it in the paper):** the organiser's `tem_cnt_data/README.md` says "Its first line is the reactor log, which is what a lab would know. The rest is the truth: for the microscope to read, not the agent." and their example loads the whole file into the simulator only (`temtwin.open("train-S1", samples=[open("train/S1.toml").read()])`). We read that as permission to use line 1; it is our reading, the organisers were not asked, and the brief does not mention the reactor log. Whether to ask them is yours; nothing was sent.
9. **The organizers' command:** `organiser_run.py` (README, "What the commands do") is meant for the hidden folder. Whether and how to tell the organizers is yours to decide; nothing was sent.
10. **Send the form** (`python3 tools/submission.py form 3.6`). You tick the agreement boxes.

**Reproduce:** `cd tasks/3.6-frane/solutions/frane && python3 reproduce.py` (needs numpy, scipy, matplotlib). Live imaging also needs the organizers' simulator wheel (`temtwin`) and `tem_cnt_data`; see the README.
**Paper space:** the PDF has 2 pages with empty slots; with filler text of about 60 / 60 / 100 / 20 / 160 / 20 / 100 words in the seven slots (summary, problem, approach, caption 1, results, caption 2, limits) it still has 2 pages (tested); much longer text pushes a figure to a third page.

## Words used here

- **Specimen / recipe:** one simulated nanotube sample; its recipe file holds the truth, and its first line is the reactor log.
- **Reactor log:** catalyst size, temperature, feed, time: what a lab would know.
- **0.85 rule:** the main tube diameter is 0.85 times the catalyst size (true for all 33 training recipes).
- **Public replay:** running the frozen agent once on the 25 public evaluation specimens. Not blind, because the recipes (with the answers) are public.
- **Version 1 / 2:** version 1 trusts the 0.85 rule; version 2 (made after the test) allows that it may be wrong.
- **Error:** 1-Wasserstein distance between the estimated and the true diameter distribution, in nm.
- **Dose:** electrons per square angstrom hitting the specimen.

## Facts for each paper slot

**1. Summary / description:** simulation only; a partly autonomous agent (automatic: where to look, which close-ups, measuring, estimating; fixed by hand: imaging settings and the 60 s) that surveys, finds tubes, takes close-ups, fits walls and combines the diameters with the reactor log; 60 s of simulated microscope time per specimen; 0.152 against 0.430 nm (25 public-replay specimens, not blind, 19 better / 6 worse); 0.172 against 0.502 on 27 recipes; depends on the 0.85 rule.
**2. Problem:** the organizers give a simulator, 33 training and 25 public evaluation recipes and score the Wasserstein distance; the log already gives the main diameter if you know the rule; images must add a hidden second group; thin tubes are faint.
**3. Approach:** matches Fig. 1: survey 2 × 2 µm, lines, 0.5 s close-up, wall fit; Bayesian weighting with habits from the other 32 recipes; leak-checked wrapper; frozen by hash.
**4. Fig. 1 caption:** simulated images of development specimen S12: survey, lines found (chosen one orange), close-up, fit (3.40 nm, 3 walls).
**5. Results:** wins: 0.152 vs 0.430 (public replay), 0.158 vs 0.391 without S15 and S24, 0.172 vs 0.502 on 27 recipes, controls (nearest-catalyst images 0.958; shared images 2.925; own images without the log 0.551). Losses: S16 and S12 worse; second group 0.4 to 0.8 nm missed; thin lone tubes missed; if the 0.85 constant is 10 % off, 0.17 becomes 0.66 (version 2: 0.43, costing 0.022 when the rule is right); run-to-run 0.2 nm; length fails.
**6. Fig. 2 caption:** (a) error against microscope time with controls; (b) public replay per specimen; (c) the 0.85 constant multiplied by 0.8 to 1.2.
**7. Limits:** simulation only; same optics in the simulator and the fit; settings fixed by hand; the log rule is the organizers' generator, not nature; the test that would settle it is a specimen set that breaks the 0.85 rule, scored once; electron dose is only computed, with no limit imposed.
