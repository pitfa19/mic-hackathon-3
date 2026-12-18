# 3.25 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Whole-frame selection 144/512 vs 138 matched stops, with worse distance. Pretrained 503/512 in sample. Lovro reports GP-UCB search stopping exactly at the optimum in 329/512 episodes against 129/512 for hill climbing, on four held-out 7³ volumes. Most failures never visit the optimum.

Whole-frame ranking found every optimum already visited, yet lost on terminal distance. Central ranking scored 113 against the historical hill baseline of 129. The pretrained controller saw all 40 volumes during training. Synthetic autofocus score rose from 0.601 to 0.724 but seven of 28 volumes regressed. Removing the gain adjustment scored 0.780. Keep the control under the frozen rule. Independent local replay (synthetic diagnostic). Cautious focusing gained 28 stops overall but lost eight on one volume. Keep the control. Independent synthetic check. Texture selection reduced hits from 640 to 513 of 756 and introduced two volume exits. Retain the cautious method. Independent synthetic check. Curvature guidance increased hits from 563 to 607 of 756 against cautious search. It regressed on two of 42 volumes despite zero exits. Independent synthetic check. Tie breaking raised exact hits from 583 to 620 of 756 versus cautious, with no exits. Four volumes lost hits, violating the per-volume requirement. Independent synthetic replay. Exact stops rose by 15 against cautious to 574 of 756. One volume regressed. Of 182 misses, 160 never visited the correct position. Boundary checks avoided exits but lost hits on 26 of 42 volumes against cautious search. Neighbor slope gave 530 exact stops versus 597 with cautious. Zero exits did not compensate for fewer stripe visits.

Last review [12](../../archive/swarm/karla-reports/reviews/12.md) · blocked or inconclusive.

## Sources for this handover

[Baseline](../../tasks/3.25-lovro/baseline) · [Solutions](../../tasks/3.25-lovro/solutions) · [Data](../../tasks/3.25-lovro/data) · [Research](../../tasks/3.25-lovro/research) · [gyms-data notes](../../shared/gyms-data/BASELINE.md)

- [shared/gyms-data/BASELINE.md](../../shared/gyms-data/BASELINE.md)
- [tasks/3.25-lovro/baseline/scripts_local/sem_bench.py](../../tasks/3.25-lovro/baseline/scripts_local/sem_bench.py)
- [archive/swarm/results.jsonl](../../archive/swarm/results.jsonl)
- [tasks/3.25-lovro/research/experiments/3.25-r2.md](../../tasks/3.25-lovro/research/experiments/3.25-r2.md)
- [tasks/3.25-lovro/research/experiments/3.25-r3.md](../../tasks/3.25-lovro/research/experiments/3.25-r3.md)
- [archive/swarm/karla-reports/Selection.md](../../archive/swarm/karla-reports/Selection.md)
- [tasks/3.25-lovro/research/zou47-audit-0158.json](../../tasks/3.25-lovro/research/zou47-audit-0158.json)
- [tasks/3.25-lovro/research/zou47-audit-0235.json](../../tasks/3.25-lovro/research/zou47-audit-0235.json)
- [tasks/3.25-lovro/research/zou47-audit-0304.json](../../tasks/3.25-lovro/research/zou47-audit-0304.json)
- [tasks/3.25-lovro/research/zou47-audit-0333.json](../../tasks/3.25-lovro/research/zou47-audit-0333.json)
- [tasks/3.25-lovro/research/zou47-audit-0407.json](../../tasks/3.25-lovro/research/zou47-audit-0407.json)
- [tasks/3.25-lovro/research/zou47-audit-0444.json](../../tasks/3.25-lovro/research/zou47-audit-0444.json)
- [tasks/3.25-lovro/research/zou47-audit-0526.json](../../tasks/3.25-lovro/research/zou47-audit-0526.json)
- [tasks/3.25-lovro/research/zou47-audit-0620.json](../../tasks/3.25-lovro/research/zou47-audit-0620.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 12 | [Blocked or inconclusive](../../archive/swarm/karla-reports/reviews/12.md) | [Lessons](../../archive/swarm/karla-reports/lessons/12.md) · [Transfers](../../archive/swarm/karla-reports/transfers/12.md) · [Skills](../../archive/swarm/karla-reports/skills/12.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 3 | [Experiment](../../tasks/3.25-lovro/research/experiments/3.25-r3.md) | [Ideas](../../tasks/3.25-lovro/research/ideas/3.25-r3.md) · [Methods](../../tasks/3.25-lovro/research/methods/3.25-r3.md) · [Papers](../../tasks/3.25-lovro/research/papers/3.25-r3.md) · [Plans](../../tasks/3.25-lovro/research/plans/3.25-r3.md) |
| 2 | [Experiment](../../tasks/3.25-lovro/research/experiments/3.25-r2.md) | [Ideas](../../tasks/3.25-lovro/research/ideas/3.25-r2.md) · [Methods](../../tasks/3.25-lovro/research/methods/3.25-r2.md) · [Papers](../../tasks/3.25-lovro/research/papers/3.25-r2.md) · [Plans](../../tasks/3.25-lovro/research/plans/3.25-r2.md) |
| 1 | [Experiment](../../tasks/3.25-lovro/research/experiments/3.25.md) | [Ideas](../../tasks/3.25-lovro/research/ideas/3.25.md) · [Methods](../../tasks/3.25-lovro/research/methods/3.25.md) · [Papers](../../tasks/3.25-lovro/research/papers/3.25.md) · [Plans](../../tasks/3.25-lovro/research/plans/3.25.md) |

[Recovery · 3.25-2.md](../../tasks/3.25-lovro/research/recovery/3.25-2.md)

## Original result rows

[baseline-stop · 61](../../archive/swarm/results.jsonl#L61) · [baseline-hill · 62](../../archive/swarm/results.jsonl#L62) · [baseline-pretrained · 63](../../archive/swarm/results.jsonl#L63) · [m-P8L-05 · 64](../../archive/swarm/results.jsonl#L64)

## Candidate methods, including untested ideas

[m-S6-19 · 59](../../archive/swarm/methods.jsonl#L59) · [m-P8L-05 · 151](../../archive/swarm/methods.jsonl#L151) · [m-P8b-04 · 156](../../archive/swarm/methods.jsonl#L156) · [m-P8b-05 · 157](../../archive/swarm/methods.jsonl#L157) · [m-P8b-06 · 158](../../archive/swarm/methods.jsonl#L158)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
