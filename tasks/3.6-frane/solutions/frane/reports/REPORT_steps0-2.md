# Task 3.6, steps 0 to 2: report

Night of 16 to 17 December 2026. Work stopped after step 2 as agreed. The eval set was not read or scored, and `test.tar.age` was not touched. Nothing was published or committed.

## Verdict: GO, including thin tubes

At the focus chosen in advance (-400 nm), with one 1 s image per tube and 10 isolated tubes crossing a hole in each specimen:

| Specimen | True diameters (nm) | Measurable | Median error (nm) | Worst error (nm) |
|---|---|---:|---:|---:|
| S4 (thick) | 5.8 to 11.2 | 10/10 | 0.023 | 0.05 |
| S7 (few walls) | 2.8 to 4.3 | 10/10 | 0.021 | 0.06 |
| S12 (thin) | 1.1 to 3.0 | 10/10 | 0.018 | 0.08 |
| S28 (thin) | 1.0 to 2.4 | 10/10 | 0.019 | 0.32 |

The limit was a median of 0.3 nm and 7 of 10 measurable in S4 and S7. "Error" means absolute error.

- **On film:** 10 other tubes per specimen gave 10/10 measurable, with medians of 0.014 to 0.034 nm. Holes are not needed for isolated tubes.
- **Invented tubes:** none in 48 empty-film and none in 24 empty-hole views, at any focus.
- **Worst case:** one single-walled tube in S28 (true 1.76 nm) was read as double-walled and came out 0.32 nm too wide.

### Focus matters most for thin tubes

Measurable tubes out of 10, with the median error of those measured (hole arm):

| Focus | S4 | S7 | S12 | S28 |
|---|---|---|---|---|
| -60 nm | 10, 0.023 nm | 10, 0.038 nm | **4**, 0.067 nm | **2**, 0.064 nm |
| -150 nm | 10, 0.017 nm | 10, 0.044 nm | 10, 0.028 nm | 9, 0.017 nm |
| -400 nm | 10, 0.023 nm | 10, 0.021 nm | 10, 0.018 nm | 10, 0.019 nm |

At -60 nm, two tubes that passed the limit were still badly wrong: S7 by 2.2 nm and a film tube in S12 by 8.3 nm. Do not use -60 nm.

## What this does not show

1. **The agent did not find these tubes.** The truth placed each one within about 4 nm of the image centre. Finding tubes without help (step 3) is untested and is now the main risk.
2. **Only isolated tubes were tested.** Most single-walled tubes sit in bundles. Just 8 of the 80 test tubes were single-walled (median error 0.032 nm at -400 nm). Bundles are untested.
3. **The fit uses the same textbook optics as the simulator**, so errors this small mean "possible in this simulator". A real microscope would do worse.
4. **The stage settled for 60 s with the beam off before each tube.** The 1 s is exposure only. Images straight after a move were not tested.
5. **The fit's own error bars are too small:** its 68% range held the truth in roughly half the cases. Widen them before step 5 uses them.

**Extra check, not planned and done after the verdict:** I told the fit a wrong focus. 30 nm off changed almost nothing (median at most 0.027 nm). 100 nm off gave medians of 0.029 and 0.087 nm, with 86% of tubes within 0.3 nm in the worse direction.

## Step 1: reactor-log rule

`estimator.py` uses the first line only. Every constant is fitted on the other 32 recipes. Scored with the organiser's `score.py` on the training folder:

| Method | Mean error (nm) |
|---|---:|
| Catalyst size alone | 1.535 |
| Old method | 1.226 |
| New rule | **0.533** |

- Better on 30 of 33 recipes. Mean gain 0.694 ± 0.133 nm.
- **The 0.85 claim holds:** the ratio is 0.848 to 0.852, and all 33 recipes match exactly 0.85 once catalyst rounding is allowed for. The main group is also the heaviest in all 33.
- The 9 recipes with a second group cause 54% of the remaining error. The log does not reveal them, so this is where images can help.
- The rule describes the organiser's recipe generator, not nature. The form of the rule was chosen after looking at all 33 recipes. Only its constants are leave-one-out.

## Step 0: simulator

- **Build:** worked first time with Rust 1.93.0. The compile took 2 minutes, and about 5 minutes including downloads. The rustup checksum matched.
- **Brightness:** 7.85 electrons/pixel at 1e5, 4 s, default beam (expected about 8). With `c2` = 21.0 and 1 s it is 66.6.
- **Earlier views, checked on S1, S4, S12 and S22:** x = 0 and x = 275 nm are empty hole. **x = 575 nm is not: it is on the film, but with no tube in view.** None of the three views contained a tube, and their brightness statistics were the same on all four specimens. See `out/step0_earlier_views.png`. These are training specimens, not the eval specimens used earlier.
- **Wrapper (`safe_scope.py`):** the simulator runs in a separate process. Requests for `_sim`, `ideal`, the truth, faults and specimen exchange were all refused in a test. Image shift is capped at 1 µm. It does not stop code that opens the recipe files directly. Step 2 did not use it, because centring needed the truth.

## Changes made along the way

- Detection limit, deciding focus and fit length were set on S9, S15, S22 and S31, then frozen before any test image was taken (`out/frozen.sha256`).
- Test specimens use different simulator seeds. With one shared seed, the empty-hole images were identical on every specimen, which would have made the control look stronger than it was. This probably also explains the identical images in the earlier runs.

## Machine load

- At most 4 threads at low priority, one heavy job at a time, checked with `ok.sh` first. Nothing heavy ran before the go-ahead at 23:36.
- Imaging took about 10 minutes for development and 8.5 for the test, plus about 3 minutes of fitting each. Peak memory for imaging was 1.8 GB. System load stayed around 3 to 4.5.
- Swap rose from 1.5 to 2.9 GB during the first imaging run and then stayed near 2.7 GB. I cannot say how much of that was mine.
- Disk: 2.3 GB, all inside the work folder. Shell profiles are unchanged. `target/` (0.4 GB) can be deleted.

## Files

| File | What it is |
|---|---|
| `PLAN.md` | Criteria and the log of changes |
| `estimator.py` | Log rule |
| `safe_scope.py`, `test_wrapper.py` | Truth-hiding wrapper and its test |
| `take_images.py`, `fit_images.py`, `tubefit.py`, `score_step2.py` | Step 2: imaging, fitting (never opens the truth), the model, scoring |
| `examples/` | Seven images with fitted walls, including one empty view and one at the poor focus |
| `out/step2_test_report.txt` | Every single fit |
| `out/sensitivity.txt` | Wrong-focus check |

To rerun: `. ./env.sh`, then use `.venv/bin/python`.

## Decision needed

Continue to step 3 (finding tubes without the truth)? I suggest yes, using -400 nm for close-ups, and testing bundles early because they hold most of the single-walled tubes.
