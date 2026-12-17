# Teammate review sheet · Task 3.6 (partly autonomous TEM agent, nanotube diameter distributions)

**Status:** everything here is **simulation only** (the organizers' TEM simulator). Code, results, a notebook, tests and a 2-page paper draft with empty prose slots (`paper/main.pdf`) are ready for review. No video. Please try to break the claims below, especially the ones marked **check**.

## What the task asks
An agent that chooses TEM imaging conditions and measurements to estimate the diameter distribution (and length) of a nanotube sample with the least imaging time; scored by Wasserstein distance to the truth, lower is better (organizer brief, section 3.6). The first line of a recipe is the reactor log; the rest is the truth.

## What we did
1. A partly autonomous agent. Automatic: where to look, which close-ups, measuring, estimating. Fixed by hand: the imaging settings and the 60 s. (survey at low magnification, line finder, one 0.5 s close-up per line, wall-by-wall fit, bundle fit) that sees only images, plus an estimate that combines the measured diameters with the reactor log (Bayesian weighting of candidate mixtures learned from the other 32 training recipes).
2. Criteria written before each result (`solutions/frane/plans/`); code frozen by hash before the test (13 files, byte-identical in the package, tested).
3. One entry command that rebuilds every table and figure without the simulator (`python3 reproduce.py`, about 30 s), a live command for one training specimen, a command the organizer can run on the hidden folder (`organiser_run.py`; reads images and line 1 only), 27 tests, an executed notebook.
4. Electron dose, never reported before: computed from the simulator's recorded dose rate (model checked on two live runs).

## Results (simulation only; `solutions/frane/results/tables.md`)
- **Public replay, 25 evaluation specimens, one run, organizer's `score.py`:** agent **0.152** nm against **0.430** nm for the log-only rule; 19 better, 6 worse; gain 0.277 ± 0.083 (95 % 0.12 to 0.44). **Not blind.** Without S15 and S24 (opened earlier by an agent): 0.158 against 0.391, 17 better and 6 worse. The best three specimens make 49 % of the gain; without them the gain is 0.162.
- **27 test recipes** (training recipes not used for tuning): 0.172 against 0.502, 22 better and 5 worse, gain 0.330 ± 0.107. Controls at equal time: nearest-catalyst images 0.958, shared images 2.925, own images without the log 0.551 (worse than the log rule alone, 0.502: the gain is only in the combination, so it rests on reading line 1). Version 1 is primary because it was fixed first; version 2 is the safer choice if the 0.85 rule is in doubt (replay 0.169; rule 10 % too high 0.428 against 0.663).
- **If the 0.85 rule is 10 % off:** agent 0.17 → 0.66 nm (log rule 0.50 → 0.90); version 2 0.43.
- **Dose:** about 40 s of beam on per specimen; largest dose at one position 88 e/Å² on average (25 to 266); 4.8 × 10¹¹ electrons.

## What failed or is weak (stated plainly)
- **Everything rests on the 0.85 rule** (main diameter = 0.85 × catalyst size). It holds for all 33 training recipes, and the images cannot correct it when it is wrong. The replay really tests whether the other syntheses obey the same rule. **check:** is there any evidence for the rule outside the organizers' recipe generator?
- **Version 2** (tolerates a wrong rule) was made after the test result and the review were seen; its first choice rule failed (smallest loss 0.024 nm against the wish 0.02) and **the limit was doubled to 0.04 nm** after seeing the table. It costs 0.022 ± 0.009 nm on the 27 recipes when the rule is right.
- **Thin lone tubes under 1 nm are mostly missed** (6 of 36 under 0.8 nm); a hidden second group 0.4 to 0.8 nm wide is missed and the estimate is then too confident (S10, S17, S18).
- **Single specimens vary by about 0.2 nm between runs** (10 recipes, three runs; S21 0.26 to 1.06, S1 0.06 to 0.66). S12 and S16 got worse on the replay (0.237 against 0.010; 0.607 against 0.290), not investigated.
- **Length fails its limit:** 46 ± 30 nm gain over the log, under 2 standard errors; only 26 % of survey lines have both ends in the field. Not a claim.
- **Imaging settings were fixed by hand** on development specimens; only the close-up targets adapt, and the stop rule gives no gain over a fixed 60 s.
- Time is simulated microscope time; computing (about 2 minutes per specimen) is not counted.

## Where to look for weak spots (check)
- **Reading line 1 of a recipe (check):** the organiser's `tem_cnt_data/README.md` says: "Its first line is the reactor log, which is what a lab would know. The rest is the truth: for the microscope to read, not the agent." Their example loads the whole file into the simulator only: `temtwin.open("train-S1", samples=[open("train/S1.toml").read()])`. We read this as permission to use line 1 (agent code never reads a recipe; the estimate reads line 1 only, tested; the simulator, in its own process, reads the whole file). It is our reading: the organisers were not asked, and the task brief does not mention the reactor log. Without line 1 the images alone give 0.551 nm against 0.502 for the log alone.
- **Baseline fairness:** the log-only baseline is our own zero-image rule (constants leave-one-out on the 33 training recipes; its form was chosen after seeing all 33). The 14 Dec catalyst-size-only baseline (1.535 nm on training) was not scored on the replay. An independent review tried six stronger log-only rules on the 27 recipes; none beat the frozen rule (0.503 vs 0.503 to 0.547).
- **Twin against twin:** the fit uses the same textbook optics as the simulator; a real microscope would do worse.
- **Leak check:** the agent code imports only the safe wrapper; the simulator runs in another process and refuses requests for truth, faults and specimen exchange. It is not a sandbox. The public replay used the frozen code with only the output grid changed (1000 instead of 200 quantiles), and one run with no repair.
- **Numbers differing between reports and saved files:** one, the upper end of a 95 % range (0.55 here against 0.56 in the report). The reviewer's 1000-point recomputation of the 27 recipes (0.170 and 0.505) differs from the 200-point figures used here (0.172 and 0.502) by 0.003 at most. See `solutions/frane/results/claims_vs_recomputed.txt`.
- **Dose model:** the rate was read live on S12 and S22 and assumed equal for the other runs (same settings). The saved logs have no dose readout. I did not check what damage the simulator applies.
- **Licence:** the package holds a small table of training-recipe parameters (`saved/train_recipes.json`) derived from the organizers' GPL-3.0-or-later files. No organizer code is copied.
- **Nothing was run on the hidden test set**, and `test.tar.age` was never touched.
