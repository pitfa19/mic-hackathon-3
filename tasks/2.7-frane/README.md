# 2.7 · Simulate AFM scanning

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L537-L545) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Frane](../../team/FRANE.md) · P1 · medium effort · Preliminary

Build a runnable Python twin of an AFM in contact and tapping mode that shows how probe shape, feedback and scan settings change the height image and the force (simulation only).

[Baseline](../../tasks/2.7-frane/baseline) · [Solutions](../../tasks/2.7-frane/solutions) · [Research](../../tasks/2.7-frane/research) · [physics-b notes](../../shared/physics-b/BASELINE.md)

**Local evidence** · Simulation only: a contact- and tapping-mode AFM twin with a Python API, an offline page with a live force needle and 25 written checks and predictions: 19 pass, 6 fail. Two tests of diagnosing a bad scan from its images both failed.

Simulation only; nothing tested on a real instrument. The contact and tapping twin matched formulas written before the runs: contact lag error = slope x speed / gain within 3e-7, loop stability limit within 2 %, tip edge width within 3 % (contact) and 27 % (tapping), exact drift; the page equals the Python twin to 1e-13. 6 of 25 written items failed, the same 6 before and after bug fixes found by an independent review (kernel delay, Kp unit, noise, engagement; limits unchanged): tapping energy check (0.0126 vs 0.001 nN nm at the default 256 steps; 0.0009 with dt_per_period=1024, post hoc), branch classification 94.3 % vs 95 %, small-amplitude hysteresis, gain slope on a synthetic particle surface (-0.42), tapping force plateau, a wrong phase prediction, an adhesion trend. Both comparisons planned with Garcia and San Paulo (1999) failed; a finer rerun finds no steplike transition at 10, 30 or 60 nm, and an earlier 'match at 60 nm' was a cut chosen afterwards. Diagnosis failed twice, with the earlier code and not rerun: one scan 68.8 % (80 % needed), nothing wrong left alone 30 % (90 %); two scans on new surfaces 76.1 % (85 %), 43 % (90 %). Earlier replay and independent checks, kept: The correction lowered mean peak excess from 0.933 to 0.911 nN but raised mean height error from 0.034 to 0.059 nm. Each of ten seeds contributes three related observations. On four new synthetic surfaces, previous-row feedback reduced height error from 0.1250 to 0.0663 nm against equal-gain feedback. Mean peak force excess rose from 0.2404 to 0.2471 nN. The blend gave 0.0670 nm and 0.2391 nN. On nine synthetic surfaces, memory reduced height error from 0.09285 to 0.05041 nm versus slope. Two tilt settings increased peak force. Independent synthetic check. First-line prediction lost to memory on all eight seeds. Peak force rose on 12 of 16 tilt settings. Independent synthetic check. The bounded predictor produced no output after a connection timeout on charge 1761. No replay score is available for that arm. Identical histories on 24 smooth and jump pairs imply first-line and full-image error floors of 0.018512 and 0.005344 nm. Both exceed the tenfold targets.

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
