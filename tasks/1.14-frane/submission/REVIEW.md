# Teammate review sheet · Task 1.14 (Rebuild AFM force curves from 15 of 150 points)

**Status:** code, saved results, tests, a 2-page paper draft with empty prose slots and an OWNER_TODO are ready. The draft video is **out of date** and was not re-rendered (see `OWNER_TODO.md`). Please read before the form: an independent review of the first package found real problems. This sheet shows what was checked, what was wrong and what changed. Nothing is published.

## What the task asks
Nanosurf asks whether fewer points per force curve plus machine learning can be good enough. Wanted: rebuilt curves, data size, reconstruction error and one measured property.

## What we did
A model learned from 7,000 full curves (8 groups, Gaussian mixture, statistics, no neural network) rebuilds 135 of 150 samples from 15 chosen ones. The data is the SBS-PS example map of the nanosurf package (MIT). Development rows 0-69, locked final rows 75-99 scored once on 16 Dec. Extra tests: a new material, a constant force offset, a Bruker second dataset (12 maps), a polymer-blend third dataset.

## Main result, with its limits
| | Straight lines | Ours |
|---|---:|---:|
| Curve error, 15 points, final rows (median, % of range) | 7.21 | **1.07** |
| Adhesion error | 4.94 | **0.53** |
| Peak error | 0.12 | 0.13 (tie) |

- **Same map, neighbouring rows.** The 2,500 final curves are 25 neighbouring rows of one 100 x 100 map, from the sample, probe and scan the model learned from, and older versions had already scored part of them. They are not 2,500 independent cases. The honest unit is 5 blocks of 5 rows (better in 5 of 5; the intervals are rough). It is not a test on another sample, probe or instrument.
- It saves bytes, not scan time. The reduced sampling is done in software (full curves measured, 135 of 150 samples hidden); no instrument recorded fewer points.
- **Lead with the useful operating point:** 200 to 1,000 calibration curves, 451 to 667 kB against 1,660 kB lossless, 1.25 to 1.12 % curve error (development rows). The 1.07 % above used 7,000 calibration curves and 2,287 kB, **bigger than lossless**.
- **Extra test, after the final result** (final method on the new-material split, development rows, plan first in `new_material/PLAN_FINAL_METHOD.md`): 0 full curves 9.93 % against 4.02 % for straight lines (loses), 50 curves 1.50 %, 200 curves 1.21 %. Same map, not another sample.

## Review findings and what we found in the files
| Finding | Checked | Result and fix |
|---|---|---|
| Learned-even 1.33 % against chosen 1.07 % mixes development and final rows | Yes, reviewer right on the mixing | 1.33 % (A1 model, even points) and 1.06 % are both development rows (`swarm114/a/s4_final_15.txt`, "A1 model at uniform"). On the final rows only the other model with even points was scored (1.28 %). One ladder with all steps on the same 7,000 development curves, plus the saved final numbers where they exist (README, `results/ladder.json`) |
| Baseline ladder missing: mean curve, cubic | Yes | Mean curve 14.26, mean + lines 6.40, straight lines 5.70, cubic 5.51, learned even 1.33, learned chosen 1.06 (15 points, development rows, same curves). Cubic is a small step at 15 points only (better in 5 of 7 tests) and worse at 8 and 38. Saved cubic values agree with `swarm114/c/results.csv` (14.63, 5.51). Mean curve and cubic were **not** scored on the locked rows |
| How much is learning, how much point choice | Yes | Learning 94 %, point choice 6 % at 15 points (development). Final rows, with the other model for even points: 97 % and 3 %. The even-point value of the final model itself was never scored on the final rows |
| Data size leaves out calibration curves and model | **Yes, reviewer right** | Old "9.4 times fewer bytes" and "6.8 times" are **withdrawn**. One total for 10,000 curves: raw 3,020 kB, lossless 1,660 kB, straight lines 320 kB (5.70 % on development rows, 7.21 % on final rows); final method 200 calibration curves 451 kB (1.25 %, development rows), 1,000 curves 667 kB (1.12 %, development), 5,000 curves 1,747 kB (1.06 %, development), **7,000 curves 2,287 kB (1.07 % on final rows, larger than lossless)**. Model 76,851 bytes (float32, rebuilt from the stored numbers and checked); reviewer's estimate 73.5 kB, ours is the measured payload. Reviewer's total 2.284 MB agrees within 0.2 % |
| Same map, neighbouring rows, earlier versions saw part of the final rows | Yes | Said next to the headline in README, task page, paper facts, OWNER_TODO and `submission.json`. No intervals that treat curves as independent |
| Third-dataset failed rule only in the README | Yes | Now in the paper summary facts, results facts, limits facts, OWNER_TODO, task page, `submission.json` and the video list. Passed: 13 and 26 points on 4 of 4 areas. **Failed:** the planned main claim at 5, 10 and 25 % (2, 1 and 1 of 4 areas) |
| Reproduction needs network or package install | True, small | Unchanged: `uv run` needs the package cache. Everything new (`test_ladder_datasize.py`) needs only the standard library and the saved files |

## What changed in the package
Baseline ladder table and figure (Fig. 2a) in the paper, data-size table (Table 2), same-map text, rebuilt tests, refrozen `submission.json`, a list of what the draft video says wrongly. After the strict judge: the useful operating point leads, "learned from full curves of the same kind" corrected, software subsampling stated, numpy pin loosened (2.3 to 2.5 tested), final method run on the new-material split (extra test). No locked row was scored again, `final/check.py` was not run, no raw data of the third dataset is anywhere.

## Weakest points we know of
1. One map, one sample, one probe. The only other-map evidence uses the simpler version with 50 new full curves per map, which is calibration data too.
2. With its calibration curves the headline model is not smaller than ordinary lossless compression of a 10,000-curve map. Only a few hundred to 1,000 calibration curves pay off, and reusing calibration curves for another map is not measured (the new-material test shows it can fail).
3. Development numbers were chosen among about 60 variants on the same rows, so they are slightly optimistic.
4. The final model with even points, the mean curve and cubic were never scored on the locked rows (and will not be).
5. Failed or mixed: new material without new curves (10.79 against 4.02 %, final method 9.93 %), constant offset (breaks the final method), third dataset main claim, stiffness at 15 points, time shift.

## Questions for you (Fabijan / Lovro)
1. Does the paper now lead with a claim we can defend? Suggested: "about 15 points plus a model learned from a few hundred full curves of the same map".
2. Is the same-map warning loud enough in the summary, or should the 1.07 % wait until after the ladder?
3. Should the third dataset (mixed, non-commercial no-derivatives) stay in the paper at all, given the failed main claim?
4. Is "Data size" Table 2 clear for a newcomer?
