# 2.10 · Simulate thermal drift in AFM

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L566-L579) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Frane](../../team/FRANE.md) · P0 · medium effort · Replayed gain

Show how temperature changes cause three-axis drift and distort a timed AFM scan, and test sensor-based drift correction during true temperature holds (simulation only).

[Baseline](../../tasks/2.10-frane/baseline) · [Solutions](../../tasks/2.10-frane/solutions) · [Research](../../tasks/2.10-frane/research) · [physics-b notes](../../shared/physics-b/BASELINE.md)

**Local evidence** · Simulation only: in Run 1 the stage is steady yet drift continues 87 / 50 / 182 nm (X / Y / Z) in the first 10 min of the hold. Across 40 random simulated instruments (160 early temperature holds), our slow-lag sensor bank cuts 3D drift error from 108 to 6.3 nm (old two-lag: 24.2 nm; sensors + 64 s re-visits live: 1.9 nm).

Simulation only, nothing tested on a real instrument. On the old simulator, the old two-lag method failed on holds (3.664 and 4.270 nm on C1 and C2) because it was fitted on one constant-power run; adding one temperature run cut that to 0.286 and 0.378 nm. On the new 6-part thermal twin (40 random instruments, re-mounted after calibration, 24 of 40 with a hidden slow part): sensors-only slow-lag bank passed H1 (108 to 6.3 nm, better in 160 of 160 vs none, 152 of 160 vs old two-lag 24.2 nm), H3 (power holds 29.8 to 13.8 nm), H4a/b (sensors + re-visits 29.5 to 1.9 nm live, 1.8 to 1.25 nm after) and H5 (6.8 nm with hidden part vs 5.6 nm without). Losses: an uncalibrated nominal twin Kalman filter is worse than no correction (207 vs 108 nm; calibrated 18 nm), and calibration needs three 1 h runs on the same instrument. 15 min into a hold, 10 of 160 cases got worse than no correction (14.7% left) and an end-to-end line (0.88 nm) beat sensors only (1.68 nm) in 144 of 160 cases. Claims H2 (mixed vs power-only calibration for the bank: -0.11 [-0.43, +0.21] nm) and H6 (pre-scan tracking: +3.05 [-0.23, +7.75] nm) failed. On power holds, re-visits alone beat sensors alone live (8.2 vs 13.8 nm) and beat the combination after (1.03 vs 1.14 nm). Heat capacities, links, lengths, sensor positions, noise (0.02 K) and cantilever bending (-15 nm/K) are assumed; no piezo creep, slipping contacts, humidity or tip wear.

Last review [37](../../archive/swarm/karla-reports/reviews/37.md) · negative. Earlier gain [15](../../archive/swarm/karla-reports/reviews/15.md) still stands. Credit applies only to the replayed comparison.

## Scoring

No official scalar. Simulation only: 3D drift RMSE (nm) over a timed 512 s scan across 40 random simulated instruments x 4 new programmes per mode (160 cases), scored once after freezing code; also per-axis X/Y/Z error and ideal re-scan height error.

## Data and access

Simulation only (no experimental data). Material linear expansion coefficients come from Engineering Toolbox and MISUMI tables; all other instrument parameters are assumed round numbers for a small heated AFM stage. Frozen 40-world final test cases are stored in solutions/frane/results/final_cases.csv.gz (1.30 MB).

## Reproduction

In tasks/2.10-frane/solutions/frane run `uv run reproduce.py` (about 15 s; add `--movie` for scan_bending.mp4). It verifies FREEZE.txt, runs the 7 physics checks, regenerates the programme sweep tables and figures, and prints the stored frozen final test summary without rerunning final.py. Run `uv run --with numpy --with scipy python3 diagnose.py` for the old-simulator two-lag diagnosis.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 2.10 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Frane writes the paper prose, description and narration listed in submission/OWNER_TODO.md.
2. Measure real thermal time constants and drift on a heated-stage AFM to replace assumed parameters.
3. Test whether piezo creep and contact slip break the linear slow-lag bank.

## Delivery requirements

Package in submission/ with paper, figures and video draft. Nothing is public and nothing has been submitted.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
