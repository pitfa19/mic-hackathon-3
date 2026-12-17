# 2.10 · Simulate thermal drift in AFM

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L566-L579) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Frane](../../team/FRANE.md) · P0 · medium effort · Replayed gain

Show how temperature changes cause three-axis drift and distort a timed AFM scan, and test sensor-based drift correction during true temperature holds (simulation only).

[Baseline](../../tasks/2.10-frane/baseline) · [Solutions](../../tasks/2.10-frane/solutions) · [Research](../../tasks/2.10-frane/research) · [physics-b notes](../../shared/physics-b/BASELINE.md)

**Local evidence** · Simulation only: in Run 1 the stage is steady yet drift continues 87 / 50 / 182 nm (X / Y / Z) in the first 10 min of the hold. Across 40 random simulated instruments (160 early temperature holds), our slow-lag sensor bank cuts 3D drift error from 108 to 6.3 nm (old two-lag: 24.2 nm; sensors + 64 s re-visits live: 1.9 nm).

Simulation only, nothing tested on a real instrument. On 40 random instruments, re-mounted after calibration, sensors alone beat no correction in 160 of 160 cases and the old two-lag in 152. Losses: an uncalibrated nominal twin is worse than no correction (207 vs 108 nm), calibration needs three 1 h runs (3.15 h once), 15 min into a hold 10 of 160 cases got worse than none (14.7% left) and an end-to-end line (0.88 nm) beat sensors only (1.68 nm) in 144 of 160. Claims H2 and H6 failed. Extra stress test after the final result (simulation only, headline unchanged, correction not retuned): 22 planned cases, 17 hold, 4 degrade, 1 breaks. It holds for realistic physics changes (5.6 to 11.2 nm) and breaks when the sensors lag after calibration: main sensor 5 s 15.8 nm, 10 s 31, 40 s 111 (no correction 125), all four 157. Re-visits that cost extra time per scan beat it on accuracy (2.05 nm for +180 s, 1.22 nm for +640 s, against 6.0 nm at +0 s). Part sizes and heat links are assumed round values, varied by about 30% across instruments. No piezo creep, slipping contacts or tip wear. Separate check by Fabijan (two nonlinear synthetic programmes, another estimator): adaptive correction cut rescan error from 0.391 to 0.241 nm against a linear control, and from 0.494 to 0.417 nm with a shared 0.05 K sensor offset; it used the known sensor noise level. On six synthetic programmes, with and without constant offset, it beat both controls (0.252 nm clean power, 0.288 nm clamp); time-varying offsets were not tested there.

Last review [37](../../archive/swarm/karla-reports/reviews/37.md) · negative. Earlier gain [15](../../archive/swarm/karla-reports/reviews/15.md) still stands. Credit applies only to the replayed comparison.

## Scoring

No official scalar. Simulation only: 3D drift RMSE (nm) over a timed 512 s scan across 40 random simulated instruments x 4 new programmes per mode (160 cases), scored once after freezing code; also per-axis X/Y/Z error and ideal re-scan height error.

## Data and access

Simulation only (no experimental data). Material linear expansion coefficients come from Engineering Toolbox and MISUMI tables; all other instrument parameters are assumed round numbers for a small heated AFM stage. Frozen 40-world summary and verdicts are stored in solutions/frane/results/final_summary.json.

## Reproduction

In tasks/2.10-frane/solutions/frane run `uv run reproduce.py` (about 15 s): verifies FREEZE.txt, runs the physics checks, rebuilds tables and figures (figs/, results/, stress/results/tables.md, stress/fig_stress.png) from saved results without rerunning final.py or the stress final run. `--movie` adds scan_bending.mp4. Notebook with saved outputs in notebooks/.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 2.10 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Frane writes the paper prose, description and narration listed in submission/OWNER_TODO.md.
2. Measure real thermal time constants and sensor response on a heated-stage AFM to replace assumed parameters.
3. Test whether piezo creep and contact slip break the linear slow-lag bank.

## Delivery requirements

Package in submission/ with paper, figures and video draft. Nothing public or submitted.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
