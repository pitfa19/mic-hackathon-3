# 1.23 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

TIFF, optical flow took 2.32 s vs 16.47 s for correlation, with higher image error of 19.17 vs 15.00.

Smoothing improved the BMP alignment error by 0.0034 gray levels but worsened TIFF by 0.0248 and ran slower than the original flow. A reversible warp can still imply incorrect strain. Absolute displacement and strain remain unvalidated.

Last review [39](../../swarm/karla-reports/reviews/39.md) · negative.

## Sources for this handover

[data-access-b code](../../data-access-b) · [Baseline](../../data-access-b/BASELINE.md)

- [data-access-b/BASELINE.md](../../data-access-b/BASELINE.md)
- [data-access-b/scripts/strain23.py](../../data-access-b/scripts/strain23.py)
- [swarm/karla-reports/reviews/39.md](../../swarm/karla-reports/reviews/39.md)
- [swarm/karla-reports/experiments/1.23-r4.md](../../swarm/karla-reports/experiments/1.23-r4.md)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 08 | [Blocked or inconclusive](../../swarm/karla-reports/reviews/08.md) | [Lessons](../../swarm/karla-reports/lessons/08.md) · [Transfers](../../swarm/karla-reports/transfers/08.md) · [Skills](../../swarm/karla-reports/skills/08.md) |
| 39 | [Negative](../../swarm/karla-reports/reviews/39.md) | [Lessons](../../swarm/karla-reports/lessons/39.md) · [Transfers](../../swarm/karla-reports/transfers/39.md) · [Skills](../../swarm/karla-reports/skills/39.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 4 | [Experiment](../../swarm/karla-reports/experiments/1.23-r4.md) | [Ideas](../../swarm/karla-reports/ideas/1.23-r4.md) · [Methods](../../swarm/karla-reports/methods/1.23-r4.md) · [Papers](../../swarm/karla-reports/papers/1.23-r4.md) · [Plans](../../swarm/karla-reports/plans/1.23-r4.md) |
| 3 | [Experiment](../../swarm/karla-reports/experiments/1.23-r3.md) | [Ideas](../../swarm/karla-reports/ideas/1.23-r3.md) · [Methods](../../swarm/karla-reports/methods/1.23-r3.md) · [Papers](../../swarm/karla-reports/papers/1.23-r3.md) · [Plans](../../swarm/karla-reports/plans/1.23-r3.md) |
| 2 | [Experiment](../../swarm/karla-reports/experiments/1.23-r2.md) | [Ideas](../../swarm/karla-reports/ideas/1.23-r2.md) · [Methods](../../swarm/karla-reports/methods/1.23-r2.md) · [Papers](../../swarm/karla-reports/papers/1.23-r2.md) · [Plans](../../swarm/karla-reports/plans/1.23-r2.md) |
| 1 | [Experiment](../../swarm/karla-reports/experiments/1.23.md) | [Ideas](../../swarm/karla-reports/ideas/1.23.md) · [Methods](../../swarm/karla-reports/methods/1.23.md) · [Papers](../../swarm/karla-reports/papers/1.23.md) · [Plans](../../swarm/karla-reports/plans/1.23.md) |

[Recovery · 1.23-2.md](../../swarm/karla-reports/recovery/1.23-2.md)

## Candidate methods, including untested ideas

[m-P9L-34 · 140](../../swarm/methods.jsonl#L140) · [m-P9L-35 · 141](../../swarm/methods.jsonl#L141) · [m-P9L-36 · 142](../../swarm/methods.jsonl#L142)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
