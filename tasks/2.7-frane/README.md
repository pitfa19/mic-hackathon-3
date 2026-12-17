# 2.7 · Simulate AFM scanning

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L537-L545) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Frane](../../team/FRANE.md) · P1 · medium effort · Preliminary

Build a runnable Python twin of an AFM in contact and tapping mode that shows how probe shape, feedback and scan settings change the height image and the force (simulation only).

[Baseline](../../tasks/2.7-frane/baseline) · [Solutions](../../tasks/2.7-frane/solutions) · [Research](../../tasks/2.7-frane/research) · [physics-b notes](../../shared/physics-b/BASELINE.md)

**Local evidence** · Simulation only: a contact- and tapping-mode AFM twin with a Python API, an offline page with a live force needle and 25 written checks and predictions: 20 of 25 met, 5 missed (T4, C6, A3, A5, A6). It was 19 of 25 at first; the energy check passed only after a later fix of the simulator, limits unchanged. Two tests of diagnosing a bad scan from its images both failed.

Nothing tested on a real instrument. The twin matched formulas written before the runs (contact lag within 3e-7, loop stability limit within 2 %, tip edge width within 3 % contact and 27 % tapping, exact drift; page equals Python to 1e-13). Energy check: 0.0126 nN nm at first, 0.000014 after the later fix (limit 0.001). Independent scipy check: 3 of 4 cases within limits written beforehand; the stiff SiO2 case missed our own 1e-4 limit (3.6e-4; 9.0e-5 at 512 steps). Missed: branch classification 94.3 % vs 95 % and hysteresis, gain slope on a synthetic particle surface (-0.42), force plateau, a wrong phase prediction, an adhesion trend. Garcia and San Paulo (1999): both planned comparisons failed and still fail. No bug found; the contact distance a0, which the paper does not print, decides the 10 nm case (0.165 nm, ours: no transition; 0.190 nm: transition at 0.67 as published) and the start condition matters; found after the fact, not agreement. Step height and the 30 and 60 nm cases still disagree. Diagnosis failed twice, with the earlier code, not rerun: one scan 68.8 % (80 % needed), nothing wrong left alone 30 % (90 %); two scans 76.1 % (85 %), 43 % (90 %). Earlier replay and independent checks, kept: The correction lowered mean peak excess from 0.933 to 0.911 nN but raised mean height error from 0.034 to 0.059 nm. On four new synthetic surfaces, previous-row feedback reduced height error from 0.1250 to 0.0663 nm against equal-gain feedback. Mean peak force excess rose from 0.2404 to 0.2471 nN. On nine synthetic surfaces, memory reduced height error from 0.09285 to 0.05041 nm versus slope. Independent synthetic check: first-line prediction lost to memory on all eight seeds. Peak force rose on 12 of 16 tilt settings. One predictor arm timed out (charge 1761) and has no replay score. Identical histories on 24 smooth and jump pairs imply first-line and full-image error floors of 0.018512 and 0.005344 nm. Both exceed the tenfold targets.

Last review [22](../../archive/swarm/karla-reports/reviews/22.md) · negative.

## Scoring

No official scalar. The local comparison requires both low height error and limited peak force overshoot on matched synthetic scans.

## Data and access

Synthetic surfaces made locally; no experimental data. Piezo, delay, noise, tip and sample values are assumed round numbers, not calibrated.

## Reproduction

In tasks/2.7-frane/solutions/frane run `uv run reproduce.py` (about 2 min; needs a C compiler, contact mode has a slow Python fallback). Executed notebook in notebooks/.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 2.7 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Frane writes the paper prose and description listed in submission/OWNER_TODO.md.
2. Calibrate the constants on a real scan before any physical claim.
3. Test blunt tip against round surface only with a new written rule.

## Delivery requirements

Package in solutions/frane and submission/ (two-page paper, prose slots empty). Nothing public, no video.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
