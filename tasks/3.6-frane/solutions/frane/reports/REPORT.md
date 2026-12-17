# Task 3.6: report on steps 3 to 6

17 December 2026, laptop run. The report on steps 0 to 2 is in `REPORT_steps0-2.md`. **The eval set was not read, imaged or scored in this run, and `test.tar.age` was not touched.** Nothing was published or committed.

## Verdict

**Images of the right specimen beat the reactor log.** With 60 s of simulated microscope time per specimen, the mean error falls from 0.50 to **0.17 nm** on 27 training recipes that were not used for tuning. The agent finds and measures the tubes itself, without the truth.

![Error against microscope time](fig36.png)

| Step | Result | Criterion (fixed in advance) | Verdict |
|---|---|---|---|
| Refit check | 5 of 5 step-2 tubes give the first machine's numbers | same numbers | OK |
| 3 Find tubes | 96 % found (2133 of 2216), 99 % of detections real | at least 60 % and 80 % | **GO** |
| 4 Measure them | median error 0.030 nm on lone tubes | at most 0.3 nm | **GO** |
| 5 Pilot (6 development recipes) | 0.67 to 0.16 nm, 6 of 6 better | better on average | **GO** |
| 6 Frozen test (27 recipes) | beats log rule and nearest-catalyst images | both gains above 2 standard errors | **PASS** |

## Main comparison, equal microscope time (60 s)

| Estimate | 27 test recipes (nm) | Own images better by (± standard error) | Better / worse |
|---|---:|---:|---:|
| **Own images + log** | **0.172** | | |
| Log rule only (uses no microscope time) | 0.502 | 0.330 ± 0.107 | 22 / 5 |
| Images of the nearest-catalyst specimen + log | 0.958 | 0.786 ± 0.201 | 23 / 4 |
| Shared images (tubes pooled from other specimens) + log | 2.925 | 2.754 ± 0.259 | 27 / 0 |
| Average distribution of the other recipes | 4.484 | 4.313 ± 0.347 | 27 / 0 |
| Own images without the log | 0.551 | 0.380 ± 0.099 | 27 / 0 |

- 95 % range of the gain over the log rule: 0.15 to 0.56 nm.
- All 33 recipes, including the 6 used for tuning: 0.185 against 0.532 nm, 28 better and 5 worse.
- Images alone are no better than the log alone. The gain comes from combining them.

### Does it reveal the hidden second group? Often, but not when that group is very thin

| Test recipes | n | Log rule | Own images | Gain | Better / worse |
|---|---:|---:|---:|---:|---:|
| With a second group | 7 | 0.919 | 0.318 | 0.601 ± 0.336 | 5 / 2 |
| Without | 20 | 0.356 | 0.121 | 0.236 ± 0.084 | 17 / 3 |

- On the second-group recipes alone, the gain is only 1.8 standard errors. With 7 recipes this is **suggestive, not proven**. Against nearest-catalyst images it is 0.475 ± 0.384.
- **It works** when the second group is about 1 nm or wider: S21, S26, S19 and, more weakly, S1.
- **It fails** on S10, S17 and S18, whose second group is 0.4 to 0.8 nm wide. The error does not improve, and the estimate is too confident there (it expects an error of 0.03 to 0.08 nm; the real one is 0.22 to 0.42).
- S3 (development) stayed poor in the final run: 1.29 nm after 60 s. Its second group is rare and wide, and that run had only 17 tubes.

## Size bias in finding tubes

| Tubes (test specimens) | Found |
|---|---:|
| Thin, under 2.5 nm | 91 % |
| 2.5 to 5 nm | 100 % |
| Thick, over 5 nm | 99 % |
| Single-walled in bundles | 100 % (212 of 212) |
| **Single-walled, lone** | **76 %** (231 of 302) |
| **Lone, 0.8 to 1.0 nm** | **19 of 41** |
| **Lone, under 0.8 nm** | **6 of 36** |

By the agreed rule (thin against thick, 20 points) the bias is not strong: 8 points. But below about 1 nm it is severe, and this is why S10, S17 and S18 fail. Telling the estimate that thin tubes are often missed did not help (tried afterwards, gain 0.001 nm).

## Bundles

- **They can be measured, but roughly.** On development specimens at known positions the median error of the mean tube width was 0.15 nm. In the test it was **0.296 nm, barely under the 0.3 limit**, and 31 % were off by more than 0.5 nm. About 3 in 10 were taken for one tube.
- **Effect on the result is small** (all 33 recipes, 60 s, checked after the test). Leaving bundles out adds 0.017 ± 0.007 nm. Treating each as one tube adds 0.041 ± 0.018 nm, or 0.092 ± 0.041 nm on thin specimens.

## Settling and speed

48 lone development tubes, same tube each time:

| Image | Measurable | Median error | 90 % within |
|---|---:|---:|---:|
| 1 s after 60 s of settling | 48 | 0.033 nm | 0.06 nm |
| 1 s by image shift, after 60 s of settling | 48 | 0.024 nm | 0.06 nm |
| 1 s right after a stage move | 48 | 0.026 nm | 0.26 nm |
| **0.5 s right after a stage move** | 48 | **0.023 nm** | **0.08 nm** |

- **No settling is needed** if the exposure is 0.5 s. A 1 s exposure smears thin tubes.
- **Speed: about 38 different tubes or bundles per minute** of simulated time (4 to 79, depending on how crowded the specimen is). This includes moves and surveys. The earlier method, 60 s of settling before each tube, gave about 1.
- **Stop rule** (stop when the expected gain is below 0.001 nm/s): 0.164 nm after 68 s on average (20 to 120 s). That is no real improvement on a fixed 60 s.

| Microscope time | 0 s | 10 s | 20 s | 40 s | 60 s | 120 s |
|---|---:|---:|---:|---:|---:|---:|
| Own images (nm) | 0.514 | 0.323 | 0.231 | 0.172 | 0.172 | 0.143 |
| Nearest-catalyst images (nm) | 0.514 | 0.632 | 0.948 | 0.942 | 0.958 | 0.953 |

## Empty-image control

Places with no tube within 1.1 µm, chosen with the truth, on three sparse test specimens (S1, S17, S27):

- **The agent's own loop invented nothing:** 0 lines in 72 surveys, so no close-ups and no tubes. Its estimate then stays at the starting one (0.514 nm, the 0 s column above), no better than the log rule.
- **Forced close-ups at random spots there:** 9 of 288 (3 %) were wrongly accepted as tubes. Hole rims are the likely cause, but I did not check each one. The fit alone should therefore not be trusted without the survey, which masks the rims.
- In the real test runs, 5 of 2348 close-ups were accepted with no true tube matched.
- My first version of this control was wrong: a changed simulator seed also changes the tubes, so some "empty" places were not empty. It was fixed and rerun. No setting used in the loop depends on the fix, but the close-up limit (6.9) was chosen with that faulty control in view.

## How it works

1. Move to the next place on a fixed list, the same for every specimen.
2. Survey 2 x 2 µm in 1 s: four images at 10,000x, strongly out of focus (-12 µm) so that thin tubes show.
3. Find lines, ignoring the rims of the holes.
4. Take one 0.5 s close-up per line by image shift (at most 1 µm), at 100,000x and -400 nm.
5. Fit the walls. Decide whether it is one tube or a bundle.
6. Combine with the log rule: weigh many possible distributions by how well they explain the tubes.

## Limits

- **Simulator only.** The fit uses the same textbook optics as the simulator. Expect worse on a real microscope.
- **The starting estimate learned the organiser's recipe generator**, not nature. Its constants are leave-one-out, but its form (0.85 rule, possible second group) was chosen after seeing all 33 recipes.
- **The 27 test recipes are not a fresh sample.** Their recipe files were used in step 1, and S4, S7 and S28 were imaged in step 2. No image tuning used them in this run.
- One imaging run per specimen. A repeat would differ: S3 gave 0.69 nm in development and 1.29 nm in the final run, after small code changes and on a different patch of tubes (a new simulator seed gives new tubes from the same recipe).
- Analysis was done after imaging. It costs no simulated microscope time, but a live system would need computing time.
- The simulator repeats the same camera noise in every image taken after a change of settings. This makes false detections repeat in the same spot. Close-ups rejected most of them.
- **Disclosure:** an earlier agent opened two complete eval recipes, S15 and S24, and the 0.85 factor was visible there. Nothing was tuned or scored on eval. Any eval result is a "public replay", not a fresh test.

## Ready for eval

The code is frozen (`out/frozen36.sha256`, hashes still match). `agent.py` takes names such as `eval-S1`. `measure_all.py` works on its output unchanged. `step6.py` reads training truth to score, so eval needs a short script that calls `posterior.Prior(all 33 training recipes, first line of the eval recipe)` and writes `score.py`'s format. I did not write or run it. It would take about 3 minutes per specimen here.

## Files

| File | What it is |
|---|---|
| `fig36.png`, `figure36.py` | The figure |
| `PLAN.md`, `STATE.md` | Criteria with every change; progress |
| `agent.py`, `linefind.py`, `measure_all.py`, `tubefit.py`, `bundlefit.py`, `posterior.py` | The agent: imaging, finding, fitting, estimating |
| `score3.py`, `step6.py`, `summary27.py` | Scoring (uses the truth) |
| `known.py`, `settle_score.py`, `control_empty.py`, `ablate.py`, `explore_bias.py` | Settling, bundle and control tests |
| `out/score3_test27.txt`, `out/step6_test27.txt`, `out/step6_all33.txt` | Full numbers |
| `out/final/` | All close-ups and measurements |
