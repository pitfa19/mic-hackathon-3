# 1.14 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

The reduced sampling is done in software. With 200 to 1,000 calibration curves the final method needs 451 to 667 kB for 10,000 curves against 1,660 kB lossless, at 1.25 to 1.12% curve error on development rows (straight lines 5.70%). The headline 7.21% to 1.07% on 2,500 final curves scored once (15 of 150 points, adhesion 4.94% to 0.53%, peak a tie) uses 7,000 calibration curves and 2.29 MB, bigger than lossless. Neighbouring rows of one map, not independent cases.

Final curves are 25 neighbouring rows of the training map, not 2,500 independent cases. At 15 points on development rows about 94% of the gain over straight lines (5.70%) is learning (1.33% with even points) and 6% point choice (1.06%); the mean curve alone has 14.26%, a cubic spline 5.51%. With 5,000 calibration curves the total is 1.75 MB, already above lossless. On a new material without new full curves both versions lose to straight lines (4.02%; simpler version 10.79%, final method 9.93% in an extra test after the final result; the material is a split of the same map); with 50 full curves the final method has 1.50%, the simpler version 3.17%. The simpler version won on 12 of 12 Bruker maps with 50 full curves (5.5 to 7 times smaller error). On a third set of polymer blends the plan's main claim (5, 10 and 25% of the points) failed, while 13 and 26 points passed on all 4 areas. A constant force offset of 25% raises our error from 1.06% to about 12%; an offset-safe version stays at 1.08% but fails its own rule at 8 points and was never scored on the final rows. No independent review yet. Fabijan's audit (not our final version): median and tail error improved, 15-point peak and worst 38-point adhesion worsened.

Last review [04](../../archive/swarm/karla-reports/reviews/04.md) · local gain. Credit applies only to the replayed comparison.

## Sources for this handover

[Baseline](../../tasks/1.14-frane/baseline) · [Solutions](../../tasks/1.14-frane/solutions) · [Research](../../tasks/1.14-frane/research) · [nanosurf notes](../../shared/nanosurf/BASELINE.md)

- [tasks/1.14-frane/solutions/frane/README.md](../../tasks/1.14-frane/solutions/frane/README.md)
- [tasks/1.14-frane/solutions/frane/reproduce.py](../../tasks/1.14-frane/solutions/frane/reproduce.py)
- [tasks/1.14-frane/solutions/frane/final/locked.txt](../../tasks/1.14-frane/solutions/frane/final/locked.txt)
- [tasks/1.14-frane/solutions/frane/results/final_rows.json](../../tasks/1.14-frane/solutions/frane/results/final_rows.json)
- [tasks/1.14-frane/solutions/frane/results/new_material.json](../../tasks/1.14-frane/solutions/frane/results/new_material.json)
- [tasks/1.14-frane/solutions/frane/results/measurements.json](../../tasks/1.14-frane/solutions/frane/results/measurements.json)
- [tasks/1.14-frane/solutions/frane/results/second_dataset.json](../../tasks/1.14-frane/solutions/frane/results/second_dataset.json)
- [tasks/1.14-frane/solutions/frane/results/offset.json](../../tasks/1.14-frane/solutions/frane/results/offset.json)
- [tasks/1.14-frane/solutions/frane/results/third_dataset.json](../../tasks/1.14-frane/solutions/frane/results/third_dataset.json)
- [tasks/1.14-frane/solutions/frane/results/ladder.json](../../tasks/1.14-frane/solutions/frane/results/ladder.json)
- [tasks/1.14-frane/solutions/frane/results/datasize.json](../../tasks/1.14-frane/solutions/frane/results/datasize.json)
- [tasks/1.14-frane/solutions/frane/datasize/datasize.txt](../../tasks/1.14-frane/solutions/frane/datasize/datasize.txt)
- [tasks/1.14-frane/solutions/frane/ladder/ladder.txt](../../tasks/1.14-frane/solutions/frane/ladder/ladder.txt)
- [tasks/1.14-frane/solutions/frane/third_dataset/final3.txt](../../tasks/1.14-frane/solutions/frane/third_dataset/final3.txt)
- [shared/nanosurf/BASELINE.md](../../shared/nanosurf/BASELINE.md)
- [tasks/1.14-frane/baseline/t114_reconstruct.py](../../tasks/1.14-frane/baseline/t114_reconstruct.py)
- [tasks/1.14-frane/solutions/p13_t114_pod.py](../../tasks/1.14-frane/solutions/p13_t114_pod.py)
- [archive/swarm/results.jsonl](../../archive/swarm/results.jsonl)
- [archive/swarm/karla-reports/reviews/04.md](../../archive/swarm/karla-reports/reviews/04.md)
- [tasks/1.14-frane/research/experiments/1.14-r4.md](../../tasks/1.14-frane/research/experiments/1.14-r4.md)
- [tasks/1.14-frane/research/zou47-audit-0224.json](../../tasks/1.14-frane/research/zou47-audit-0224.json)
- [tasks/1.14-frane/research/zou47-audit-0235.json](../../tasks/1.14-frane/research/zou47-audit-0235.json)
- [tasks/1.14-frane/research/zou47-audit-0304.json](../../tasks/1.14-frane/research/zou47-audit-0304.json)
- [tasks/1.14-frane/research/zou47-audit-0336.json](../../tasks/1.14-frane/research/zou47-audit-0336.json)
- [tasks/1.14-frane/research/zou47-audit-0411.json](../../tasks/1.14-frane/research/zou47-audit-0411.json)
- [tasks/1.14-frane/research/zou47-audit-0449.json](../../tasks/1.14-frane/research/zou47-audit-0449.json)
- [tasks/1.14-frane/research/zou47-audit-0539.json](../../tasks/1.14-frane/research/zou47-audit-0539.json)
- [tasks/1.14-frane/solutions/frane/results/new_material_final.json](../../tasks/1.14-frane/solutions/frane/results/new_material_final.json)
- [tasks/1.14-frane/solutions/frane/new_material/final_method_test.txt](../../tasks/1.14-frane/solutions/frane/new_material/final_method_test.txt)
- [tasks/1.14-frane/research/zou47-audit-0646.json](../../tasks/1.14-frane/research/zou47-audit-0646.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 03 | [Blocked or inconclusive](../../archive/swarm/karla-reports/reviews/03.md) | [Lessons](../../archive/swarm/karla-reports/lessons/03.md) · [Transfers](../../archive/swarm/karla-reports/transfers/03.md) · [Skills](../../archive/swarm/karla-reports/skills/03.md) |
| 04 | [Local gain](../../archive/swarm/karla-reports/reviews/04.md) | [Lessons](../../archive/swarm/karla-reports/lessons/04.md) · [Transfers](../../archive/swarm/karla-reports/transfers/04.md) · [Skills](../../archive/swarm/karla-reports/skills/04.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 4 | [Experiment](../../tasks/1.14-frane/research/experiments/1.14-r4.md) | [Ideas](../../tasks/1.14-frane/research/ideas/1.14-r4.md) · [Methods](../../tasks/1.14-frane/research/methods/1.14-r4.md) · [Papers](../../tasks/1.14-frane/research/papers/1.14-r4.md) · [Plans](../../tasks/1.14-frane/research/plans/1.14-r4.md) |
| 3 | [Experiment](../../tasks/1.14-frane/research/experiments/1.14-r3.md) | [Ideas](../../tasks/1.14-frane/research/ideas/1.14-r3.md) · [Methods](../../tasks/1.14-frane/research/methods/1.14-r3.md) · [Papers](../../tasks/1.14-frane/research/papers/1.14-r3.md) · [Plans](../../tasks/1.14-frane/research/plans/1.14-r3.md) |
| 2 | [Experiment](../../tasks/1.14-frane/research/experiments/1.14-r2.md) | [Ideas](../../tasks/1.14-frane/research/ideas/1.14-r2.md) · [Methods](../../tasks/1.14-frane/research/methods/1.14-r2.md) · [Papers](../../tasks/1.14-frane/research/papers/1.14-r2.md) · [Plans](../../tasks/1.14-frane/research/plans/1.14-r2.md) |
| 1 | [Experiment](../../tasks/1.14-frane/research/experiments/1.14.md) | [Ideas](../../tasks/1.14-frane/research/ideas/1.14.md) · [Methods](../../tasks/1.14-frane/research/methods/1.14.md) · [Papers](../../tasks/1.14-frane/research/papers/1.14.md) · [Plans](../../tasks/1.14-frane/research/plans/1.14.md) |

[Recovery · 1.14-3.md](../../tasks/1.14-frane/research/recovery/1.14-3.md)

## Original result rows

[m-P13L-02 · 6](../../archive/swarm/results.jsonl#L6) · [m-P13L-02 · 7](../../archive/swarm/results.jsonl#L7) · [m-P13L-02 · 8](../../archive/swarm/results.jsonl#L8) · [m-P13L-02 · 9](../../archive/swarm/results.jsonl#L9) · [m-P13L-02 · 10](../../archive/swarm/results.jsonl#L10) · [m-P13L-02 · 11](../../archive/swarm/results.jsonl#L11) · [m-P13L-01 · 12](../../archive/swarm/results.jsonl#L12) · [m-P13L-03 · 13](../../archive/swarm/results.jsonl#L13) · [m-P13L-03 · 14](../../archive/swarm/results.jsonl#L14) · [m-P13L-01 · 15](../../archive/swarm/results.jsonl#L15) · [m-P13L-02 · 16](../../archive/swarm/results.jsonl#L16) · [m-P13L-02 · 17](../../archive/swarm/results.jsonl#L17) · [m-P13L-02 · 18](../../archive/swarm/results.jsonl#L18)

## Candidate methods, including untested ideas

[m-S1-02 · 2](../../archive/swarm/methods.jsonl#L2) · [m-S1-03 · 3](../../archive/swarm/methods.jsonl#L3) · [m-S1-06 · 6](../../archive/swarm/methods.jsonl#L6) · [m-S1-07 · 7](../../archive/swarm/methods.jsonl#L7) · [m-S1-08 · 8](../../archive/swarm/methods.jsonl#L8) · [m-S1-14 · 14](../../archive/swarm/methods.jsonl#L14) · [m-S1-19 · 19](../../archive/swarm/methods.jsonl#L19)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
