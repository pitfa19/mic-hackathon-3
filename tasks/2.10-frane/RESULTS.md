# 2.10 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Simulation only: in Run 1 the stage is steady yet drift continues 87 / 50 / 182 nm (X / Y / Z) in the first 10 min of the hold. Across 40 random simulated instruments (160 early temperature holds), our slow-lag sensor bank cuts 3D drift error from 108 to 6.3 nm (old two-lag: 24.2 nm).

Simulation only, nothing tested on a real instrument. On 40 random instruments, re-mounted after calibration, sensors alone beat no correction in 160 of 160 cases and the old two-lag in 152. Losses: an uncalibrated nominal twin is worse than no correction (207 vs 108 nm), calibration needs three 1 h runs (3.15 h once), 15 min into a hold 10 of 160 cases got worse than none (14.7% left) and an end-to-end line (0.88 nm) beat sensors only (1.68 nm) in 144 of 160. Claims H2 and H6 failed. Extra stress test after the final result (simulation only, headline unchanged, correction not retuned): 22 planned cases, 17 hold, 4 degrade, 1 breaks. It holds for realistic physics changes (5.6 to 11.2 nm) and breaks when the sensors lag after calibration: main sensor 5 s 15.8 nm, 10 s 31, 40 s 111 (no correction 125), all four 157. Re-visits that cost extra time per scan beat it on accuracy (2.05 nm for +180 s, 1.22 nm for +640 s, against 6.0 nm at +0 s). Part sizes and heat links are assumed round values, varied by about 30% across instruments. No piezo creep, slipping contacts or tip wear. Separate check by Fabijan (two nonlinear synthetic programmes, another estimator): adaptive correction cut rescan error from 0.391 to 0.241 nm against a linear control, and from 0.494 to 0.417 nm with a shared 0.05 K sensor offset; it used the known sensor noise level. On six synthetic programmes, with and without constant offset, it beat both controls (0.252 nm clean power, 0.288 nm clamp); time-varying offsets were not tested there.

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
- [tasks/2.10-frane/research/zou47-replay.json](../../tasks/2.10-frane/research/zou47-replay.json)
- [tasks/2.10-frane/research/zou47-audit-0224.json](../../tasks/2.10-frane/research/zou47-audit-0224.json)
- [tasks/2.10-frane/research/zou47-audit-0244.json](../../tasks/2.10-frane/research/zou47-audit-0244.json)
- [tasks/2.10-frane/research/zou47-audit-0325.json](../../tasks/2.10-frane/research/zou47-audit-0325.json)
- [tasks/2.10-frane/research/zou47-audit-0401.json](../../tasks/2.10-frane/research/zou47-audit-0401.json)
- [tasks/2.10-frane/research/zou47-audit-0444.json](../../tasks/2.10-frane/research/zou47-audit-0444.json)
- [tasks/2.10-frane/research/zou47-audit-0539.json](../../tasks/2.10-frane/research/zou47-audit-0539.json)
- [tasks/2.10-frane/research/zou47-audit-0629.json](../../tasks/2.10-frane/research/zou47-audit-0629.json)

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
