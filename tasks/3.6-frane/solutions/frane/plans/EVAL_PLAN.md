# Public eval replay: plan, written before any eval input was opened in this work
17 December 2026, 04:39. Approved by the main session, once.

**Name:** "public replay". The eval recipes are public and contain the answers, so this is no blind test. An earlier agent opened recipes S15 and S24 in full; the method was not changed because of them, but they are not unseen. `test.tar.age` is not touched.

**Runs:** all 25 specimens, seed 5000 + number, frozen agent (`agent.py`), 60 s of simulated microscope time from the first survey. Closing measurements after 60 s are dropped. Measuring with the frozen `measure_all.py` (called with fewer processes, `measure_n.py`).

**Who reads what:** the agent asks only for images. The estimate reads line 1 of the recipe (reactor log) and the saved fits. The simulator, in its own process, must load the full recipe to make images. The scorer alone reads the truth.

**Estimates, 1000 quantiles each, from the same run:**
1. Primary: version 1, frozen (`../out/frozen36.sha256`); the only change is the output grid, 1000 instead of 200 quantiles.
2. Secondary: version 2, post-hoc (`post2.py`: spread 0.10, chance that the rule holds 0.8).
3. Baseline: the log-only rule.

All habits are learned from the 33 training recipes.

**Score:** the organiser's `score.py`, unchanged, once, after all 25 runs are complete. All 25 are in the mean.
**Primary result:** mean paired gain of version 1 over the log rule with its standard error and 95 % bootstrap interval. It counts as confirmed if the interval lies above 0. Also given: mean, median, better/worse counts, the gain without the best three, and the result without S15 and S24.
**Crash:** a failed specimen may be repaired and rerun with the same seed before any score is computed, and is reported. Nothing is tuned afterwards. No second run.
