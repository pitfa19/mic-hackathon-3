# 1.14 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Verified at 38 points, median error 2.678% → 2.613%. With extra calibration, 0.64% preliminary.

On 10,000 curves, averaging linear and shape-preserving cubic interpolation also cut 15-point median error from 5.809% to 5.696%, but the worst 5% got worse. The calibrated comparison used the full backward scan. Some learned variants also change sampling positions. Its 15-point peak error rose from 0.15% to 0.64%.

Last review [04](../../swarm/karla-reports/reviews/04.md) · local gain. Credit applies only to the replayed comparison.

## Sources for this handover

[nanosurf code](../../nanosurf) · [Baseline](../../nanosurf/BASELINE.md)

- [nanosurf/BASELINE.md](../../nanosurf/BASELINE.md)
- [nanosurf/t114_reconstruct.py](../../nanosurf/t114_reconstruct.py)
- [nanosurf/p13_t114_pod.py](../../nanosurf/p13_t114_pod.py)
- [swarm/results.jsonl](../../swarm/results.jsonl)
- [swarm/karla-reports/reviews/04.md](../../swarm/karla-reports/reviews/04.md)
- [swarm/karla-reports/experiments/1.14-r4.md](../../swarm/karla-reports/experiments/1.14-r4.md)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 03 | [Blocked or inconclusive](../../swarm/karla-reports/reviews/03.md) | [Lessons](../../swarm/karla-reports/lessons/03.md) · [Transfers](../../swarm/karla-reports/transfers/03.md) · [Skills](../../swarm/karla-reports/skills/03.md) |
| 04 | [Local gain](../../swarm/karla-reports/reviews/04.md) | [Lessons](../../swarm/karla-reports/lessons/04.md) · [Transfers](../../swarm/karla-reports/transfers/04.md) · [Skills](../../swarm/karla-reports/skills/04.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 4 | [Experiment](../../swarm/karla-reports/experiments/1.14-r4.md) | [Ideas](../../swarm/karla-reports/ideas/1.14-r4.md) · [Methods](../../swarm/karla-reports/methods/1.14-r4.md) · [Papers](../../swarm/karla-reports/papers/1.14-r4.md) · [Plans](../../swarm/karla-reports/plans/1.14-r4.md) |
| 3 | [Experiment](../../swarm/karla-reports/experiments/1.14-r3.md) | [Ideas](../../swarm/karla-reports/ideas/1.14-r3.md) · [Methods](../../swarm/karla-reports/methods/1.14-r3.md) · [Papers](../../swarm/karla-reports/papers/1.14-r3.md) · [Plans](../../swarm/karla-reports/plans/1.14-r3.md) |
| 2 | [Experiment](../../swarm/karla-reports/experiments/1.14-r2.md) | [Ideas](../../swarm/karla-reports/ideas/1.14-r2.md) · [Methods](../../swarm/karla-reports/methods/1.14-r2.md) · [Papers](../../swarm/karla-reports/papers/1.14-r2.md) · [Plans](../../swarm/karla-reports/plans/1.14-r2.md) |
| 1 | [Experiment](../../swarm/karla-reports/experiments/1.14.md) | [Ideas](../../swarm/karla-reports/ideas/1.14.md) · [Methods](../../swarm/karla-reports/methods/1.14.md) · [Papers](../../swarm/karla-reports/papers/1.14.md) · [Plans](../../swarm/karla-reports/plans/1.14.md) |

[Recovery · 1.14-3.md](../../swarm/karla-reports/recovery/1.14-3.md)

## Original result rows

[m-P13L-02 · 6](../../swarm/results.jsonl#L6) · [m-P13L-02 · 7](../../swarm/results.jsonl#L7) · [m-P13L-02 · 8](../../swarm/results.jsonl#L8) · [m-P13L-02 · 9](../../swarm/results.jsonl#L9) · [m-P13L-02 · 10](../../swarm/results.jsonl#L10) · [m-P13L-02 · 11](../../swarm/results.jsonl#L11) · [m-P13L-01 · 12](../../swarm/results.jsonl#L12) · [m-P13L-03 · 13](../../swarm/results.jsonl#L13) · [m-P13L-03 · 14](../../swarm/results.jsonl#L14) · [m-P13L-01 · 15](../../swarm/results.jsonl#L15) · [m-P13L-02 · 16](../../swarm/results.jsonl#L16) · [m-P13L-02 · 17](../../swarm/results.jsonl#L17) · [m-P13L-02 · 18](../../swarm/results.jsonl#L18)

## Candidate methods, including untested ideas

[m-S1-02 · 2](../../swarm/methods.jsonl#L2) · [m-S1-03 · 3](../../swarm/methods.jsonl#L3) · [m-S1-06 · 6](../../swarm/methods.jsonl#L6) · [m-S1-07 · 7](../../swarm/methods.jsonl#L7) · [m-S1-08 · 8](../../swarm/methods.jsonl#L8) · [m-S1-14 · 14](../../swarm/methods.jsonl#L14) · [m-S1-19 · 19](../../swarm/methods.jsonl#L19)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
