# 3.25 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Whole-frame selection 144/512 vs 138 matched stops, with worse distance. Pretrained 503/512 in sample.

Whole-frame ranking found every optimum already visited, yet lost on terminal distance. Central ranking scored 113 against the historical hill baseline of 129. The pretrained controller saw all 40 volumes during training.

Last review [12](../../swarm/karla-reports/reviews/12.md) · blocked or inconclusive.

## Sources for this handover

[gyms-data code](../../gyms-data) · [Baseline](../../gyms-data/BASELINE.md)

- [gyms-data/BASELINE.md](../../gyms-data/BASELINE.md)
- [gyms-data/scripts_local/sem_bench.py](../../gyms-data/scripts_local/sem_bench.py)
- [swarm/results.jsonl](../../swarm/results.jsonl)
- [swarm/karla-reports/experiments/3.25-r2.md](../../swarm/karla-reports/experiments/3.25-r2.md)
- [swarm/karla-reports/experiments/3.25-r3.md](../../swarm/karla-reports/experiments/3.25-r3.md)
- [swarm/karla-reports/Selection.md](../../swarm/karla-reports/Selection.md)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 12 | [Blocked or inconclusive](../../swarm/karla-reports/reviews/12.md) | [Lessons](../../swarm/karla-reports/lessons/12.md) · [Transfers](../../swarm/karla-reports/transfers/12.md) · [Skills](../../swarm/karla-reports/skills/12.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 3 | [Experiment](../../swarm/karla-reports/experiments/3.25-r3.md) | [Ideas](../../swarm/karla-reports/ideas/3.25-r3.md) · [Methods](../../swarm/karla-reports/methods/3.25-r3.md) · [Papers](../../swarm/karla-reports/papers/3.25-r3.md) · [Plans](../../swarm/karla-reports/plans/3.25-r3.md) |
| 2 | [Experiment](../../swarm/karla-reports/experiments/3.25-r2.md) | [Ideas](../../swarm/karla-reports/ideas/3.25-r2.md) · [Methods](../../swarm/karla-reports/methods/3.25-r2.md) · [Papers](../../swarm/karla-reports/papers/3.25-r2.md) · [Plans](../../swarm/karla-reports/plans/3.25-r2.md) |
| 1 | [Experiment](../../swarm/karla-reports/experiments/3.25.md) | [Ideas](../../swarm/karla-reports/ideas/3.25.md) · [Methods](../../swarm/karla-reports/methods/3.25.md) · [Papers](../../swarm/karla-reports/papers/3.25.md) · [Plans](../../swarm/karla-reports/plans/3.25.md) |

[Recovery · 3.25-2.md](../../swarm/karla-reports/recovery/3.25-2.md)

## Original result rows

[baseline-stop · 61](../../swarm/results.jsonl#L61) · [baseline-hill · 62](../../swarm/results.jsonl#L62) · [baseline-pretrained · 63](../../swarm/results.jsonl#L63) · [m-P8L-05 · 64](../../swarm/results.jsonl#L64)

## Candidate methods, including untested ideas

[m-S6-19 · 59](../../swarm/methods.jsonl#L59) · [m-P8L-05 · 151](../../swarm/methods.jsonl#L151) · [m-P8b-04 · 156](../../swarm/methods.jsonl#L156) · [m-P8b-05 · 157](../../swarm/methods.jsonl#L157) · [m-P8b-06 · 158](../../swarm/methods.jsonl#L158)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
