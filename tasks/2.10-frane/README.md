# 2.10 · Simulate thermal drift in AFM

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L566-L579) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Frane](../../team/FRANE.md) · P0 · medium effort · Replayed gain

Show how temperature changes cause three-axis drift and distort a timed AFM scan, and test sensor-based drift correction during true temperature holds (simulation only).

[Baseline](../../tasks/2.10-frane/baseline) · [Solutions](../../tasks/2.10-frane/solutions) · [Research](../../tasks/2.10-frane/research) · [physics-b notes](../../shared/physics-b/BASELINE.md)

**Local evidence** · Simulation only: in Run 1 the stage is steady yet drift continues 87 / 50 / 182 nm (X / Y / Z) in the first 10 min of the hold. Across 40 random simulated instruments (160 early temperature holds), our slow-lag sensor bank cuts 3D drift error from 108 to 6.3 nm (old two-lag: 24.2 nm; sensors + 64 s re-visits live: 1.9 nm).

Simulation only, nothing tested on a real instrument. On the old simulator, the old two-lag method failed on holds (3.664 and 4.270 nm on C1 and C2) because it was fitted on one constant-power run; adding one temperature run cut that to 0.286 and 0.378 nm. On the new 6-part thermal twin (40 random instruments, re-mounted after calibration, 24 of 40 with a hidden slow part): sensors-only slow-lag bank passed H1 (108 to 6.3 nm, better in 160 of 160 vs none, 152 of 160 vs old two-lag 24.2 nm), H3 (power holds 29.8 to 13.8 nm), H4a/b (sensors + re-visits 29.5 to 1.9 nm live, 1.8 to 1.25 nm after) and H5 (6.8 nm with hidden part vs 5.6 nm without). Losses: an uncalibrated nominal twin Kalman filter is worse than no correction (207 vs 108 nm; calibrated 18 nm), and calibration needs three 1 h runs on the same instrument. 15 min into a hold, 10 of 160 cases got worse than no correction (14.7% left) and an end-to-end line (0.88 nm) beat sensors only (1.68 nm) in 144 of 160 cases. Claims H2 (mixed vs power-only calibration for the bank: -0.11 [-0.43, +0.21] nm) and H6 (pre-scan tracking: +3.05 [-0.23, +7.75] nm) failed. On power holds, re-visits alone beat sensors alone live (8.2 vs 13.8 nm) and beat the combination after (1.03 vs 1.14 nm). Heat capacities, links, lengths, sensor positions, noise (0.02 K) and cantilever bending (-15 nm/K) are assumed; no piezo creep, slipping contacts, humidity or tip wear. Extra stress test run after the final result (simulation only, correction not changed, headline stays 108 to 6.3 nm): 22 planned cases, 17 hold, 4 degrade, 1 breaks. It holds for realistic physics changes (temperature-dependent links and expansion 6.2 nm, three times stronger 8.0; radiation 5.6; drifting room 8.1 and 11.2; warm start 9.9; all together 10.0 nm), and breaks when the sensors change after calibration: a lag of the main sensor of 5 s gives 15.8 nm, 10 s 31 nm, 40 s 111 nm (no correction 125 nm), all four sensors 60 s 157 nm, worse than none. It loses on accuracy to re-visits that cost extra time per scan and need no calibration (2.05 nm for +180 s per scan, 1.22 nm for +640 s, against 6.0 nm at +0 s); calibration costs 3.15 h once. Part sizes, heat capacities and heat links are assumed round values; across the 40 instruments (about 30% spread in capacities, links and lever arms) the corrected error stays 6.3 [5.3, 7.5] nm, but no one-at-a-time sweep of part sizes was run.

Last review [37](../../archive/swarm/karla-reports/reviews/37.md) · negative. Earlier gain [15](../../archive/swarm/karla-reports/reviews/15.md) still stands. Credit applies only to the replayed comparison.

## Scoring

No official scalar. Simulation only: 3D drift RMSE (nm) over a timed 512 s scan across 40 random simulated instruments x 4 new programmes per mode (160 cases), scored once after freezing code; also per-axis X/Y/Z error and ideal re-scan height error.

## Data and access

Simulation only (no experimental data). Material linear expansion coefficients come from Engineering Toolbox and MISUMI tables; all other instrument parameters are assumed round numbers for a small heated AFM stage. Frozen 40-world summary and verdicts are stored in solutions/frane/results/final_summary.json.

## Reproduction

In tasks/2.10-frane/solutions/frane run `uv run reproduce.py` (about 15 s). It verifies FREEZE.txt, runs the 7 physics checks, regenerates the programme sweep tables and figures, prints the stored frozen final test summary without rerunning final.py, and rebuilds the stress-test tables and figure from their saved summary without rerunning it (stress/). It writes figs/*.png, results/checks.txt, programme_effect.*, pillars_run1.*, stress/results/tables.md, stress/fig_stress.png and stress/out/repro_rerun.json; add `--movie` for scan_bending.mp4. Notebook with saved outputs: solutions/frane/notebooks/01_thermal_drift_twin.ipynb. Optional: `uv run --with numpy --with scipy python3 diagnose.py` for the old-simulator two-lag diagnosis.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 2.10 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Frane writes the paper prose, description and narration listed in submission/OWNER_TODO.md.
2. Measure real thermal time constants and drift on a heated-stage AFM to replace assumed parameters, and test whether sensors change after calibration (lag) on a real instrument, the one case where the stress test broke the correction.
3. Test whether piezo creep and contact slip break the linear slow-lag bank.

## Delivery requirements

Package in submission/ with paper, figures and video draft. Nothing is public and nothing has been submitted.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
