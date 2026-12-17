# 1.24 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Assignment gave the lowest repeat error on 45 shared trace pairs at 0.09021 nA, versus 0.10058 for discovery and 0.10302 for tracking.

On 50 blind synthetic movies the planned three-way vote scored 0.95304 pair F1. Geometry plus drift scored 0.95979 against 0.94727 for the prior tracker. It kept 42 of 42 moves and joined 2 of 42 replacements. All methods missed 0.981. Physical identity remains unresolved. In a separate replay on 1,280 synthetic groups, rejecting unstable links reduced weighted loss from 0.36083 to 0.32916. Recall fell from 99.45% to 99.04%. It still linked 11,427 of 11,520 indistinguishable replacements. Independent local replay (synthetic diagnostic). Adding density created 119 more false links on replacement cases. Keep n399 for this loss. The separate blind movie evaluation measures a different objective. Independent synthetic check. The veto reduced loss by 5.53% against uniform and 19.29% against n399, mostly on lookalikes. Against n399, incorrect links on replacement cases fell from 4,532 to 4,151 overall but rose by 168 in sparse fields. Recall rose by 3.64 percentage points. That passes the original one-sided requirement and exceeds a symmetric two-point tolerance. Physical identity remains unresolved. Independent synthetic check. Loss fell 2.34% against uniform. On sparse rows the veto created 4,399 wrong copy links versus 3,711 for n399. Recall rose by 2.37 percentage points. This passes the directional requirement but exceeds the symmetric tolerance. Independent synthetic replay. Fallback cut wrong copy links from 17,612 to 15,209 against n399, improving every copy condition. Recall fell 4.55 percentage points overall and 9.05 points at high noise. Reject under the two-point limit. Synthetic replay reduced incorrect copy links from 17,834 to 16,221. Recall passed, but 401 of 540 deleted sparse links were correct and loss exceeded the veto control. Scatter gained 5.66 recall points versus n399. On sparse copies it avoided 4,607 misses but added 649 incorrect links. Eight of twelve copy cells regressed.

Last review [29](../../archive/swarm/karla-reports/reviews/29.md) · blocked or inconclusive.

## Sources for this handover

[Baseline](../../tasks/1.24-fabijan/baseline) · [Solutions](../../tasks/1.24-fabijan/solutions) · [Data](../../tasks/1.24-fabijan/data) · [Research](../../tasks/1.24-fabijan/research) · [data-access-b notes](../../shared/data-access-b/BASELINE.md)

- [tasks/1.24-fabijan/solutions/identity/README.md](../../tasks/1.24-fabijan/solutions/identity/README.md)
- [tasks/1.24-fabijan/solutions/identity/validation/README.md](../../tasks/1.24-fabijan/solutions/identity/validation/README.md)
- [tasks/1.24-fabijan/solutions/identity/validation/protocol.md](../../tasks/1.24-fabijan/solutions/identity/validation/protocol.md)
- [tasks/1.24-fabijan/solutions/identity/validation/aggregate.csv](../../tasks/1.24-fabijan/solutions/identity/validation/aggregate.csv)
- [tasks/1.24-fabijan/solutions/identity/validation/intervals.csv](../../tasks/1.24-fabijan/solutions/identity/validation/intervals.csv)
- [tasks/1.24-fabijan/solutions/identity/validation/verify_tables.py](../../tasks/1.24-fabijan/solutions/identity/validation/verify_tables.py)
- [tasks/1.24-fabijan/solutions/validation/README.md](../../tasks/1.24-fabijan/solutions/validation/README.md)
- [tasks/1.24-fabijan/solutions/validation/aggregate.csv](../../tasks/1.24-fabijan/solutions/validation/aggregate.csv)
- [tasks/1.24-fabijan/solutions/validation/protocol.md](../../tasks/1.24-fabijan/solutions/validation/protocol.md)
- [tasks/1.24-fabijan/solutions/validation/differences.csv](../../tasks/1.24-fabijan/solutions/validation/differences.csv)
- [tasks/1.24-fabijan/solutions/validation/limits.csv](../../tasks/1.24-fabijan/solutions/validation/limits.csv)
- [tasks/1.24-fabijan/solutions/validation/sensitivity.csv](../../tasks/1.24-fabijan/solutions/validation/sensitivity.csv)
- [tasks/1.24-fabijan/solutions/validation/check.py](../../tasks/1.24-fabijan/solutions/validation/check.py)
- [tasks/1.24-fabijan/solutions/tracking/README.md](../../tasks/1.24-fabijan/solutions/tracking/README.md)
- [tasks/1.24-fabijan/solutions/tracking/evidence.html](../../tasks/1.24-fabijan/solutions/tracking/evidence.html)
- [tasks/1.24-fabijan/solutions/tracking/iv.csv](../../tasks/1.24-fabijan/solutions/tracking/iv.csv)
- [tasks/1.24-fabijan/solutions/tracking/scores.csv](../../tasks/1.24-fabijan/solutions/tracking/scores.csv)
- [tasks/1.24-fabijan/solutions/tracking/candidate.py](../../tasks/1.24-fabijan/solutions/tracking/candidate.py)
- [tasks/1.24-fabijan/solutions/discovery/README.md](../../tasks/1.24-fabijan/solutions/discovery/README.md)
- [tasks/1.24-fabijan/solutions/discovery/candidate.py](../../tasks/1.24-fabijan/solutions/discovery/candidate.py)
- [tasks/1.24-fabijan/solutions/discovery/scores.csv](../../tasks/1.24-fabijan/solutions/discovery/scores.csv)
- [tasks/1.24-fabijan/solutions/discovery/links.csv](../../tasks/1.24-fabijan/solutions/discovery/links.csv)
- [tasks/1.24-fabijan/solutions/discovery/uncertainty.csv](../../tasks/1.24-fabijan/solutions/discovery/uncertainty.csv)
- [tasks/1.24-fabijan/solutions/discovery/prior.txt](../../tasks/1.24-fabijan/solutions/discovery/prior.txt)
- [tasks/1.24-fabijan/solutions/field_tracking/README.md](../../tasks/1.24-fabijan/solutions/field_tracking/README.md)
- [tasks/1.24-fabijan/solutions/field_tracking/evidence/scores.csv](../../tasks/1.24-fabijan/solutions/field_tracking/evidence/scores.csv)
- [tasks/1.24-fabijan/solutions/field_tracking/evidence/return_scores.csv](../../tasks/1.24-fabijan/solutions/field_tracking/evidence/return_scores.csv)
- [tasks/1.24-fabijan/solutions/field_tracking/evidence/iv.csv](../../tasks/1.24-fabijan/solutions/field_tracking/evidence/iv.csv)
- [tasks/1.24-fabijan/solutions/field_tracking/evidence/ranges.csv](../../tasks/1.24-fabijan/solutions/field_tracking/evidence/ranges.csv)
- [tasks/1.24-fabijan/solutions/field_tracking/evidence/substitute.json](../../tasks/1.24-fabijan/solutions/field_tracking/evidence/substitute.json)
- [tasks/1.24-fabijan/solutions/field_tracking/evidence/maps-small.png](../../tasks/1.24-fabijan/solutions/field_tracking/evidence/maps-small.png)
- [tasks/1.24-fabijan/solutions/field_tracking/evidence/iv-small.png](../../tasks/1.24-fabijan/solutions/field_tracking/evidence/iv-small.png)
- [shared/data-access-b/BASELINE.md](../../shared/data-access-b/BASELINE.md)
- [tasks/1.24-fabijan/baseline/scripts/track24.py](../../tasks/1.24-fabijan/baseline/scripts/track24.py)
- [archive/swarm/karla-reports/reviews/29.md](../../archive/swarm/karla-reports/reviews/29.md)
- [tasks/1.24-fabijan/research/experiments/1.24-r4.md](../../tasks/1.24-fabijan/research/experiments/1.24-r4.md)
- [tasks/1.24-fabijan/research/plans/1.24-r5.md](../../tasks/1.24-fabijan/research/plans/1.24-r5.md)
- [archive/swarm/karla-reports/Index.md](../../archive/swarm/karla-reports/Index.md)
- [tasks/1.24-fabijan/research/experiments/1.24-r2.md](../../tasks/1.24-fabijan/research/experiments/1.24-r2.md)
- [tasks/1.24-fabijan/research/experiments/1.24-r3.md](../../tasks/1.24-fabijan/research/experiments/1.24-r3.md)
- [tasks/1.24-fabijan/research/zou47-replay.json](../../tasks/1.24-fabijan/research/zou47-replay.json)
- [tasks/1.24-fabijan/research/zou47-audit-0235.json](../../tasks/1.24-fabijan/research/zou47-audit-0235.json)
- [tasks/1.24-fabijan/research/zou47-audit-0257.json](../../tasks/1.24-fabijan/research/zou47-audit-0257.json)
- [tasks/1.24-fabijan/research/zou47-audit-0333.json](../../tasks/1.24-fabijan/research/zou47-audit-0333.json)
- [tasks/1.24-fabijan/research/zou47-audit-0417.json](../../tasks/1.24-fabijan/research/zou47-audit-0417.json)
- [tasks/1.24-fabijan/research/zou47-audit-0508.json](../../tasks/1.24-fabijan/research/zou47-audit-0508.json)
- [tasks/1.24-fabijan/research/zou47-audit-0624.json](../../tasks/1.24-fabijan/research/zou47-audit-0624.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 29 | [Blocked or inconclusive](../../archive/swarm/karla-reports/reviews/29.md) | [Lessons](../../archive/swarm/karla-reports/lessons/29.md) · [Transfers](../../archive/swarm/karla-reports/transfers/29.md) · [Skills](../../archive/swarm/karla-reports/skills/29.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 5 | No report | [Ideas](../../tasks/1.24-fabijan/research/ideas/1.24-r5.md) · [Papers](../../tasks/1.24-fabijan/research/papers/1.24-r5.md) · [Plans](../../tasks/1.24-fabijan/research/plans/1.24-r5.md) |
| 4 | [Experiment](../../tasks/1.24-fabijan/research/experiments/1.24-r4.md) | [Ideas](../../tasks/1.24-fabijan/research/ideas/1.24-r4.md) · [Methods](../../tasks/1.24-fabijan/research/methods/1.24-r4.md) · [Papers](../../tasks/1.24-fabijan/research/papers/1.24-r4.md) · [Plans](../../tasks/1.24-fabijan/research/plans/1.24-r4.md) |
| 3 | [Experiment](../../tasks/1.24-fabijan/research/experiments/1.24-r3.md) | [Ideas](../../tasks/1.24-fabijan/research/ideas/1.24-r3.md) · [Methods](../../tasks/1.24-fabijan/research/methods/1.24-r3.md) · [Papers](../../tasks/1.24-fabijan/research/papers/1.24-r3.md) · [Plans](../../tasks/1.24-fabijan/research/plans/1.24-r3.md) |
| 2 | [Experiment](../../tasks/1.24-fabijan/research/experiments/1.24-r2.md) | [Ideas](../../tasks/1.24-fabijan/research/ideas/1.24-r2.md) · [Methods](../../tasks/1.24-fabijan/research/methods/1.24-r2.md) · [Papers](../../tasks/1.24-fabijan/research/papers/1.24-r2.md) · [Plans](../../tasks/1.24-fabijan/research/plans/1.24-r2.md) |
| 1 | [Experiment](../../tasks/1.24-fabijan/research/experiments/1.24.md) | [Ideas](../../tasks/1.24-fabijan/research/ideas/1.24.md) · [Methods](../../tasks/1.24-fabijan/research/methods/1.24.md) · [Papers](../../tasks/1.24-fabijan/research/papers/1.24.md) · [Plans](../../tasks/1.24-fabijan/research/plans/1.24.md) |

[Recovery · 1.24-2.md](../../tasks/1.24-fabijan/research/recovery/1.24-2.md)

## Candidate methods, including untested ideas

[m-P9L-35 · 141](../../archive/swarm/methods.jsonl#L141) · [m-P9L-36 · 142](../../archive/swarm/methods.jsonl#L142) · [m-P9L-37 · 143](../../archive/swarm/methods.jsonl#L143)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
