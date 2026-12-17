# 2.10 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Simulation only: in Run 1 the stage is steady yet drift continues 87 / 50 / 182 nm (X / Y / Z) in the first 10 min of the hold. Across 40 random simulated instruments (160 early temperature holds), our slow-lag sensor bank cuts 3D drift error from 108 to 6.3 nm (old two-lag: 24.2 nm; sensors + 64 s re-visits live: 1.9 nm).

Simulation only, nothing tested on a real instrument. On the old simulator, the old two-lag method failed on holds (3.664 and 4.270 nm on C1 and C2) because it was fitted on one constant-power run; adding one temperature run cut that to 0.286 and 0.378 nm. On the new 6-part thermal twin (40 random instruments, re-mounted after calibration, 24 of 40 with a hidden slow part): sensors-only slow-lag bank passed H1 (108 to 6.3 nm, better in 160 of 160 vs none, 152 of 160 vs old two-lag 24.2 nm), H3 (power holds 29.8 to 13.8 nm), H4a/b (sensors + re-visits 29.5 to 1.9 nm live, 1.8 to 1.25 nm after) and H5 (6.8 nm with hidden part vs 5.6 nm without). Losses: an uncalibrated nominal twin Kalman filter is worse than no correction (207 vs 108 nm; calibrated 18 nm), and calibration needs three 1 h runs on the same instrument. 15 min into a hold, 10 of 160 cases got worse than no correction (14.7% left) and an end-to-end line (0.88 nm) beat sensors only (1.68 nm) in 144 of 160 cases. Claims H2 (mixed vs power-only calibration for the bank: -0.11 [-0.43, +0.21] nm) and H6 (pre-scan tracking: +3.05 [-0.23, +7.75] nm) failed. On power holds, re-visits alone beat sensors alone live (8.2 vs 13.8 nm) and beat the combination after (1.03 vs 1.14 nm). Heat capacities, links, lengths, sensor positions, noise (0.02 K) and cantilever bending (-15 nm/K) are assumed; no piezo creep, slipping contacts, humidity or tip wear. Extra stress test run after the final result (simulation only, correction not changed, headline stays 108 to 6.3 nm): 22 planned cases, 17 hold, 4 degrade, 1 breaks. It holds for realistic physics changes (temperature-dependent links and expansion 6.2 nm, three times stronger 8.0; radiation 5.6; drifting room 8.1 and 11.2; warm start 9.9; all together 10.0 nm), and breaks when the sensors change after calibration: a lag of the main sensor of 5 s gives 15.8 nm, 10 s 31 nm, 40 s 111 nm (no correction 125 nm), all four sensors 60 s 157 nm, worse than none. It loses on accuracy to re-visits that cost extra time per scan and need no calibration (2.05 nm for +180 s per scan, 1.22 nm for +640 s, against 6.0 nm at +0 s); calibration costs 3.15 h once. Part sizes, heat capacities and heat links are assumed round values; across the 40 instruments (about 30% spread in capacities, links and lever arms) the corrected error stays 6.3 [5.3, 7.5] nm, but no one-at-a-time sweep of part sizes was run.

Last review [37](../../archive/swarm/karla-reports/reviews/37.md) · negative. Earlier gain [15](../../archive/swarm/karla-reports/reviews/15.md) still stands. Credit applies only to the replayed comparison.

## Sources for this handover

[Baseline](../../tasks/2.10-frane/baseline) · [Solutions](../../tasks/2.10-frane/solutions) · [Research](../../tasks/2.10-frane/research) · [physics-b notes](../../shared/physics-b/BASELINE.md)

- [tasks/2.10-frane/solutions/frane/README.md](../../tasks/2.10-frane/solutions/frane/README.md)
- [tasks/2.10-frane/solutions/frane/reproduce.py](../../tasks/2.10-frane/solutions/frane/reproduce.py)
- [tasks/2.10-frane/solutions/frane/PLAN.md](../../tasks/2.10-frane/solutions/frane/PLAN.md)
- [tasks/2.10-frane/solutions/frane/FREEZE.txt](../../tasks/2.10-frane/solutions/frane/FREEZE.txt)
- [tasks/2.10-frane/solutions/frane/results/checks.txt](../../tasks/2.10-frane/solutions/frane/results/checks.txt)
- [tasks/2.10-frane/solutions/frane/results/final_summary.json](../../tasks/2.10-frane/solutions/frane/results/final_summary.json)
- [tasks/2.10-frane/solutions/frane/results/final_verdicts.json](../../tasks/2.10-frane/solutions/frane/results/final_verdicts.json)
- [tasks/2.10-frane/solutions/frane/results/diagnose.json](../../tasks/2.10-frane/solutions/frane/results/diagnose.json)
- [tasks/2.10-frane/solutions/frane/results/explore.json](../../tasks/2.10-frane/solutions/frane/results/explore.json)
- [tasks/2.10-frane/solutions/frane/results/programme_effect.json](../../tasks/2.10-frane/solutions/frane/results/programme_effect.json)
- [tasks/2.10-frane/solutions/frane/results/pillars_run1.json](../../tasks/2.10-frane/solutions/frane/results/pillars_run1.json)
- [shared/physics-b/BASELINE.md](../../shared/physics-b/BASELINE.md)
- [tasks/2.10-frane/baseline/src/t210_thermal_drift.py](../../tasks/2.10-frane/baseline/src/t210_thermal_drift.py)
- [archive/swarm/karla-reports/reviews/15.md](../../archive/swarm/karla-reports/reviews/15.md)
- [archive/swarm/karla-reports/reviews/37.md](../../archive/swarm/karla-reports/reviews/37.md)
- [tasks/2.10-frane/research/experiments/2.10-r3.md](../../tasks/2.10-frane/research/experiments/2.10-r3.md)
- [tasks/2.10-frane/solutions/frane/stress/README.md](../../tasks/2.10-frane/solutions/frane/stress/README.md)
- [tasks/2.10-frane/solutions/frane/stress/PLAN.md](../../tasks/2.10-frane/solutions/frane/stress/PLAN.md)
- [tasks/2.10-frane/solutions/frane/stress/results/final_summary.json](../../tasks/2.10-frane/solutions/frane/stress/results/final_summary.json)
- [tasks/2.10-frane/solutions/frane/stress/results/tables.md](../../tasks/2.10-frane/solutions/frane/stress/results/tables.md)
- [tasks/2.10-frane/solutions/frane/notebooks/01_thermal_drift_twin.ipynb](../../tasks/2.10-frane/solutions/frane/notebooks/01_thermal_drift_twin.ipynb)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 15 | [Local gain](../../archive/swarm/karla-reports/reviews/15.md) | [Lessons](../../archive/swarm/karla-reports/lessons/15.md) · [Transfers](../../archive/swarm/karla-reports/transfers/15.md) · [Skills](../../archive/swarm/karla-reports/skills/15.md) |
| 37 | [Negative](../../archive/swarm/karla-reports/reviews/37.md) | [Lessons](../../archive/swarm/karla-reports/lessons/37.md) · [Transfers](../../archive/swarm/karla-reports/transfers/37.md) · [Skills](../../archive/swarm/karla-reports/skills/37.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 3 | [Experiment](../../tasks/2.10-frane/research/experiments/2.10-r3.md) | [Ideas](../../tasks/2.10-frane/research/ideas/2.10-r3.md) · [Methods](../../tasks/2.10-frane/research/methods/2.10-r3.md) · [Papers](../../tasks/2.10-frane/research/papers/2.10-r3.md) · [Plans](../../tasks/2.10-frane/research/plans/2.10-r3.md) |
| 2 | [Experiment](../../tasks/2.10-frane/research/experiments/2.10-r2.md) | [Ideas](../../tasks/2.10-frane/research/ideas/2.10-r2.md) · [Methods](../../tasks/2.10-frane/research/methods/2.10-r2.md) · [Papers](../../tasks/2.10-frane/research/papers/2.10-r2.md) · [Plans](../../tasks/2.10-frane/research/plans/2.10-r2.md) |
| 1 | [Experiment](../../tasks/2.10-frane/research/experiments/2.10.md) | [Ideas](../../tasks/2.10-frane/research/ideas/2.10.md) · [Methods](../../tasks/2.10-frane/research/methods/2.10.md) · [Papers](../../tasks/2.10-frane/research/papers/2.10.md) · [Plans](../../tasks/2.10-frane/research/plans/2.10.md) |

[Recovery · 2.10-2.md](../../tasks/2.10-frane/research/recovery/2.10-2.md)

## Candidate methods, including untested ideas

[m-S5-06 · 102](../../archive/swarm/methods.jsonl#L102) · [m-S5-07 · 103](../../archive/swarm/methods.jsonl#L103) · [m-P1L-03 · 163](../../archive/swarm/methods.jsonl#L163)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
