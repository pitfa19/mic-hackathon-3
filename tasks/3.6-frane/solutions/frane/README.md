# Partly autonomous TEM agent for nanotube diameter distributions (task 3.6, simulation only)

**Idea.** The first line of a specimen's recipe, the reactor log, already tells a lot: in the organiser's recipes the main tube diameter is 0.85 times the catalyst size. What the log cannot tell is a hidden second group of tubes and the spread. The agent images the specimen in the organiser's TEM simulator (low-magnification survey, matched-filter line finder, one 0.5 s close-up per line, wall-by-wall fit of each tube, a bundle test) and combines the measured diameters with the log into an estimate of the whole diameter distribution, in 60 s of simulated microscope time. Error is the 1-Wasserstein distance (in nm, the organiser's metric) between the estimated and the true distribution. Lower is better.

**What is autonomous.** Automatic, decided by the agent's loop: where to look (it surveys a fixed list of stage positions and a line finder picks the objects), which close-ups to take (one per line found), measuring (wall-by-wall fit and bundle test of each close-up) and estimating (the mixture with the reactor log). **Fixed by hand, not chosen by the agent:** the imaging settings (magnification, focus, exposure, beam, survey layout, the list of stage positions) and the 60 s budget. The planned stop rule adds no gain over a fixed 60 s. So the agent adapts where it measures, not how the microscope is set.

**Headline.** **On 25 public-replay specimens the agent reaches a mean error of 0.152 nm, against 0.430 nm for the rule that uses only the reactor log: better on 19, worse on 6.** On 27 other recipes it is 0.172 against 0.502 nm. Two conditions come with every number: **(1) simulator only**, nothing was tested on a microscope; **(2) the replay is public and not blind**: the 25 evaluation recipes contain the answers, and an earlier agent had opened S15 and S24 in full (without them: 0.158 against 0.391 nm). Everything that limits these numbers is listed in full in [Limits](#limits-all-of-them), right after the quickstart; the main one is that the result depends on the 0.85 rule.

| Mean error (nm, lower is better) | Log rule only | **Version 1 (primary)** | Version 2 (safer if the 0.85 rule is in doubt) |
|---|---:|---:|---:|
| Public replay, 25 specimens (not blind) | 0.430 | **0.152** | 0.169 |
| 27 recipes | 0.502 | **0.172** | 0.193 (1000-point scorer; version 1: 0.171) |
| 27 recipes, the 0.85 constant 10 % too high | 0.896 | 0.663 | **0.428** |
| Images alone, no log (27 recipes) | | 0.551 (worse than the log rule) | |

**Version 1 stays the primary result because it was fixed first, before any score.** Version 2 was made after the test result was seen (its limit was doubled, see the limits), and it costs a little when the rule is right (0.022 ± 0.009 nm). If you doubt the 0.85 rule, version 2 is the safer choice.

![How the agent works, on simulated images](results/figures/fig_a_how_it_works.png)

## Quickstart

```sh
python3 reproduce.py                   # about 30 s. Rebuilds every table and figure from saved/. NO simulator.
python3 -m unittest discover -s tests  # 27 tests (about 45 s; 25 run without data, two need the simulator and the organiser folder: set TEM_CNT_DATA)
python3 run_live.py --data /path/to/tem_cnt_data --spec S12          # live agent on ONE training specimen (needs the simulator), about 2-3 minutes
python3 organiser_run.py --specimens /path/to/test --out mine.npz   # for the ORGANISER: hidden folder in, score.py's format out
python3 /path/to/tem_cnt_data/score.py mine.npz /path/to/test       # the organiser's own scorer
```

Needs Python 3.11 or newer with numpy, scipy and matplotlib (`requirements.txt`). Live imaging also needs the simulator's Python wheel `temtwin`, built from the organiser's [tem_sim](https://github.com/cab-ucf/tem_sim) repository (Rust; GPL-3.0-or-later, not included here) and the organiser's [tem_cnt_data](https://github.com/cab-ucf/tem_cnt_data) folder. `reproduce.py --recompute-all` also re-estimates all 25 replay specimens from the saved measurements (about 1.5 minutes; identical to the stored estimates, largest difference 0).

## Limits (all of them)

**Read these with every number above.**

- **Simulator only.** The close-up fit uses the same textbook optics as the simulator. A real microscope would do worse.
- **Images alone are not enough.** Without line 1 of the recipe the agent's own images score **0.551 nm** on the 27 recipes, worse than the **0.502 nm** of the log rule alone. The gain exists only in the combination, so it rests on reading line 1 (next sections).
- **The replay is not blind.** The 25 evaluation recipes are public and contain the answers. An earlier agent had opened S15 and S24 in full, and S15 gives the largest gain. Without S15 and S24: **0.158 against 0.391 nm** (17 better, 6 worse). The best three specimens (S15, S1, S9) make 49 % of the total gain.
- **The 27 test recipes are 27 of the 33 training recipes** (six were used to set the constants). They are not a fresh sample: the log rule's form was chosen after looking at all 33 recipes (its constants are leave-one-out).
- **Everything depends on the 0.85 rule.** The log rule says the main tube diameter is 0.85 times the catalyst size. It holds for all 33 training recipes, and the agent trusts it almost completely. If the constant is 10 % off, the agent's error rises from 0.17 to 0.66 nm on the 27 test recipes (the log rule: 0.50 to 0.90). Version 2 (below) tolerates this, at a small cost when the rule is right.
- **Thin single tubes under 1 nm are mostly missed** when lone (6 of 36 under 0.8 nm, 19 of 41 between 0.8 and 1 nm found). A hidden second group of tubes 0.4 to 0.8 nm wide is mostly missed too, and the estimate is then too confident.
- **One specimen varies by about 0.2 nm between runs** (standard deviation of one recipe's error over three runs, 10 recipes; a new seed also gives new tubes). Only means over many specimens mean much.
- **Length does not work well enough** (see table 7): it fails the planned limit.
- **Imaging settings were fixed by hand** on development specimens (magnification, focus, exposure, the beam, the survey layout). Only the close-up targets and the (not useful) stop rule adapt.
- **Version 2 was made after the test result was seen.** Its first choice rule failed (no setting kept the loss under 0.02 nm when the rule is right; the smallest was 0.024), and **the limit was doubled to 0.04 nm** after seeing that table (`plans/PLAN2.md`).
- **Time is simulated microscope time** (60 s per specimen, including stage moves); computing time (about 2 minutes per specimen here) is not counted.
- **More limits:** one simulator, one imaging run per specimen for the headline, no real microscope, the fit sees the same optics as the simulator, the bundle fit is rough, analysis was done after imaging (it costs no microscope time but a live system needs computing time), and the simulator repeats the same camera noise in every image after a change of settings, which makes false detections repeat in the same spot (close-ups reject most).
- **Using line 1 of the recipe rests on the organiser's README wording; the organisers were not asked.** See the next section.

## Is reading line 1 of a recipe allowed?
The organiser's `tem_cnt_data/README.md` says, about the recipe files: "Its first line is the reactor log, which is what a lab would know. The rest is the truth: for the microscope to read, not the agent." Their own example loads the whole file into the simulator and nothing else: `temtwin.open("train-S1", samples=[open("train/S1.toml").read()])`. This package does the same split: the agent code never reads a recipe; the estimate reads **line 1 only** (`readline()`, checked by a test); the simulator, in its own process, reads the whole file to draw images. I read "what a lab would know" as permission to use line 1, but it is my reading: the organisers were not asked, and nothing was sent to them. The task text in the brief itself does not mention the reactor log. Without line 1 the agent's images alone score 0.551 nm on the 27 recipes against 0.502 for the log rule alone, so the question matters.

## What the commands do

- **`reproduce.py`** checks that the 13 frozen files match the hashes written before the scores were computed, rebuilds tables 1 to 8 and four figures into `results/`, compares 20 numbers stated in the reports and the task brief with the recomputed ones (`results/claims_vs_recomputed.txt`), and re-runs the estimate on two replay specimens from their saved measurements. It writes `results/tables.md`, `tables.json`, `dose_per_specimen.csv`, `figures/` and a hash of all numbers.
- **`run_live.py`** runs the frozen agent (`tem36/frozen/agent.py`) on one training specimen for 60 s of simulated time, measures the close-ups, estimates from the reactor log and the images with the habits of the other 32 training recipes, and scores against that specimen's truth. Example, S12 with seed 2012: log rule 0.437, version 1 **0.078**, version 2 0.091 nm (the same as the frozen run).
- **`organiser_run.py`** is for the hidden test folder. **It reads only the images and line 1 (the reactor log) of each recipe from its own process**; the simulator, which has to load the whole recipe to draw images, runs in a separate process that answers only requests for images and stage moves (no truth, no faults, no specimen exchange, image shift capped at 1 µm, `frozen/safe_scope.py`). It writes `S<n>` keys with 1000 diameters each, which is what `score.py` reads. A unit test checks that only `readline()` touches the recipe. I tried it on two training specimens only (S12 and S22, with `--leave-out-same-name` so that a specimen does not see its own recipe): 0.113 and 0.149 nm by my exact scorer, 0.111 and 0.145 by the organiser's `score.py` (which samples 200,000 draws, so it differs by up to 0.004 nm). Version 1 by default; `--version 2` for the post-hoc variant. It is not a sandbox: code that opened the recipe itself could cheat. **Unfamiliar folders** (`tem36/hidden.py`, wrappers outside the frozen files; `tests/test_hidden.py`): any `*.toml` name works and the output key is the file stem, which is what `score.py` reads (a name that is not `S<n>` gets a note, a safe alias for the simulator and its own seed; `score.py` itself sorts by `int(stem[1:])` and may stop on such names); scientific notation and spacing in the log line are parsed; a missing or unusable `catalyst_nm` or `feed` makes that specimen fall back to the images with a broad prior (no 0.85 rule) and prints a warning; a `feed` that would make the double-walled share exceed 1 is capped with a warning (no NaN); no tube found gives the prior with a warning; a non-finite estimate is an error for that specimen. If no specimen can be estimated, **no file is written** and the exit status is 1; if some are missing, the file is written, the missing ones are listed and the exit status is 3. Work from other settings is never reused. For normal input the estimates are bit-identical to before (checked on S12 and S22). Tried with the simulator on renamed training data (30 s each, `sample_A` = S12, `test-1` = S22, `broken_log` = S12 without catalyst and feed, `feed5` = S22 with feed 5): all four written under their stems; errors 0.052, 0.292, 0.311 (broad prior: much worse than with the rule, 0.052 for the same specimen) and 0.057 nm (single runs, different seeds, so only a robustness check, not a score).

## Results (rebuilt by `reproduce.py`; full tables in `results/tables.md`)

### Public replay, 25 evaluation specimens, one run, organiser's `score.py`

| | log rule | version 1 (primary) | version 2 (post hoc) |
|---|---:|---:|---:|
| mean error (nm) | 0.430 | **0.152** | 0.169 |
| median error (nm) | 0.290 | 0.089 | 0.110 |
| gain over the log rule | | 0.277 ± 0.083 (95 % 0.12 to 0.44) | 0.261 ± 0.084 |
| better / worse | | 19 / 6 | 17 / 8 |

Without the best three specimens the gain is 0.162 nm. Worst: S16 (0.607 against 0.290 for the log rule) and S12 (0.237 against 0.010), where the images made a good log estimate worse; not investigated. The plan was written before the run (`plans/EVAL_PLAN.md`): the replay counts as confirmed if the 95 % range of the gain lies above 0, and it does.

### 27 test recipes at 60 s, all arms at equal microscope time

| Estimate | mean error (nm) | own images better by | better / worse |
|---|---:|---:|---:|
| **own images + log** | **0.172** | | |
| log rule only (no microscope time) | 0.502 | 0.330 ± 0.107 | 22 / 5 |
| images of the nearest-catalyst specimen + log | 0.958 | 0.786 ± 0.201 | 23 / 4 |
| shared images from other specimens + log | 2.925 | 2.754 ± 0.259 | 27 / 0 |
| own images without the log | 0.551 | 0.380 ± 0.099 | 27 / 0 |

On the 7 recipes with a hidden second group the gain is 0.601 ± 0.336 (5 better, 2 worse: suggestive, not proven); on the 20 without it is 0.236 ± 0.084. Images alone are no better than the log alone; the gain comes from combining them.

| Microscope time (s) | 0 | 10 | 20 | 40 | 60 | 120 |
|---|---:|---:|---:|---:|---:|---:|
| own images + log (nm) | 0.514 | 0.323 | 0.231 | 0.172 | 0.172 | 0.143 |

### Finding and measuring (27 test recipes)
96 % of the objects are found (2133 of 2216) and 99 % of detections are real. Lone tubes are measured with a median error of 0.030 nm; bundles are rough (median error of the mean tube width 0.296 nm, 31 % off by more than 0.5 nm). On empty places the agent's own loop invented nothing (0 lines found on three sparse specimens, 72 surveys according to the second report); forced close-ups there wrongly accepted 3 % as tubes (`saved/side_results.json`).

### If the 0.85 rule is wrong (27 test recipes, mean error in nm; constant multiplied by the factor)

| factor | 0.80 | 0.90 | 0.95 | 1.00 | 1.05 | 1.10 | 1.20 |
|---|---:|---:|---:|---:|---:|---:|---:|
| log rule | 1.243 | 0.748 | 0.576 | 0.503 | 0.653 | 0.896 | 1.462 |
| version 1 | 1.010 | 0.584 | 0.346 | 0.171 | 0.371 | 0.663 | 1.310 |
| version 2 | 0.238 | 0.316 | 0.318 | 0.193 | 0.321 | 0.428 | 0.551 |

Version 2 lets the images move the main diameter away from 0.85 times the catalyst size (chance 0.8 that the rule holds, spread 0.10). It costs 0.022 ± 0.009 nm when the rule is right, and on the public replay 0.016 ± 0.010 nm. It was fixed after the test result and the review were seen; its width was chosen on the 6 development recipes.

### Electron dose (never reported before; computed here)
The simulator's own dose readout during a live run gives a beam current of 1.886 nA and a dose rate of 16.65 electrons per Å² per second at the centre of the beam spot (about 3 µm across), the same for every image because the agent fixes the beam. My model, "rate times seconds of beam on at that stage position", matched the simulator after every one of 120 images on S12 and 120 on S22 to 0.05 % and 0.06 %, and gives for the saved logs: **per specimen, in 60 s of microscope time, the beam is on for about 40 s (surveys 1 s each, close-ups 0.5 s each); the largest dose at one position is 88 e/Å² on average (range 25 to 266) and the mean over the positions visited is 41 e/Å²; about 4.8 × 10¹¹ electrons enter the column.** The rate was read on S12 and S22 and is assumed equal for all other runs (same settings). The agent never reads the dose and has no dose limit; the task text sets none, and I did not check what damage the simulator applies at these doses. Per specimen: `results/dose_per_specimen.csv`.

### Length (does not work)
Only 312 of 1179 survey lines (26 %) have both ends inside the 2 × 2 µm field. The median length is off by 14 % with the log rule, 28 % with images alone and 10 % with both; the length distribution error is 238, 404 and 192 nm. The gain of images and log over the log alone, 46 ± 30 nm (better on 14 of 27), is below the planned limit of 2 standard errors. It is not part of the claims.

## Numbers that differ between the reports and the saved files
`results/claims_vs_recomputed.txt` lists 20 stated numbers: 19 match. One differs slightly: the upper end of the 95 % range of the gain over the log rule on the 27 test recipes is 0.55 here (report: 0.56; bootstrap draws). The run-to-run figure "0.20 nm" of the second report is the standard deviation over three runs (0.202; median 0.12); two runs of one recipe differ by about 0.29 (root mean square). The earlier review of this work (reviewer's own recomputation) gave 0.170 and 0.505 on the 27 recipes with the organiser's 1000-point metric from the saved estimates, a difference of 0.002 to 0.003 from the 200-point figures used here; I use the 200-point figures (0.172 and 0.502, from `saved/step6.json.gz`).

## Figures (`results/figures/`)
(a) `fig_a_how_it_works`: how the agent works, on simulated images of a development specimen (S12): the survey, the lines found, one close-up, and its fit. (b) `fig_b_error_vs_time`: error against microscope time with the log rule and the controls, and each test recipe. (c) `fig_c_public_replay`: the public replay per specimen. (d) `fig_d_rule_wrong`: what happens when the 0.85 rule is wrong, versions 1 and 2.

## What is in this folder
- `tem36/frozen/`: the frozen agent, **byte for byte** (13 files, SHA-256 in `tem36/__init__.py`, checked by `reproduce.py` and the tests): `agent.py` (loop), `linefind.py`, `tubefit.py`, `bundlefit.py`, `measure_all.py`, `posterior.py`, `estimator.py`, `safe_scope.py`, `step6.py`, `score3.py` (truth side), and `v2/` (`post2.py` = version 2 and the 1000-quantile output, `estimate.py`, `measure_n.py`). `score3.py` and `step6.py` need the simulator or training truth and are kept for reference; their stored outputs are in `saved/`.
- `tem36/` (not frozen): `scope.py` (lets the frozen safe scope read recipes from any folder), `live.py`, `recipes.py`, `saved.py`, `tables.py`, `length.py`, `dose.py`, `figs.py`.
- `saved/`: the small saved files (about 5 MB in all). Run logs and fits of the runs (`runs_*.json.gz`: 33 training specimens, 25 replay, 6 development repeats, two seed repeats), the frozen scorers' outputs (`step6.json.gz`, `score3_all33.json.gz`, `stress_*.json.gz`, `replay_scores.json`, `spread_scores.json`), the 25 replay estimates (`replay_estimates.npz`, 1000 quantiles each, in the layout `score.py` reads once the key is the specimen name), the first log line of each replay recipe, the dose calibration, one development example (`example_S12.npz`), and `train_recipes.json`. **No raw simulator output and no recipe file is stored.** `train_recipes.json` holds the log line and the sampling parameters of the 33 training recipes (needed for the habits the estimate learns from); these numbers come from the organiser's GPL-3.0-or-later data and are credited below. `scripts/pack_saved.py` shows how the files were made from the raw runs (not runnable here).
- `plans/`: the written plans (criteria before results). `reports/`: the three run reports.
- `notebooks/01_rebuild_and_read.ipynb`: executed, with outputs. `tests/`: unit tests. `scripts/`: dose check, notebook builder.

## Disclosure and credit
- Built on 16 and 17 December 2026, after the official start. Nothing in this folder existed before.
- The organiser's TEM simulator and data (tem_sim, tem_cnt_data, GPL-3.0-or-later) are used through their Python interface and their files; none of their code is copied here (`safe_scope.py` and the others are our own). The simulator wheel and `score.py` are not included.
- NumPy, SciPy, Matplotlib. Method: matched filters and a wall-by-wall projected-phase model of a tube under the published microscope constants, combined by Bayesian weighting of candidate mixtures.
- Written with Claude Code.
- An earlier agent opened two complete public-replay recipes (S15 and S24) before the replay; nothing was tuned or scored on them. `test.tar.age` (the hidden test set) was never touched.
