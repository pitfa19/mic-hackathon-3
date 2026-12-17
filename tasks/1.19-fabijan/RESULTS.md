# 1.19 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Historical inner-region overlap 0.866 on 52 tiles. No discontinuity score.

On 210 held-out abstract polygon pairs, pixel-centre sampling gave 0.01134 mean absolute overlap error. Exact geometry gave about 1.3e-13. This tests metric arithmetic only. The historical score is unchanged. The earlier model and annotations use different outer-region definitions. Training overlap is unknown. The later recovery check produced no new score. On 1,200 abstract polygon shifts, two methods tied at zero magnitude error. An axis swap can pass this metric. No biological inputs or weights were used. On 48 abstract polygons, contour matching reduced shift magnitude error from 0.1881 to 0.0045 px. Only generated shapes were used. Independent synthetic check. On abstract polygons, contour error was 26.24 times lower than area correlation and 2.11 times lower than edges. Five occluded shifts failed. Independent synthetic check. Boundary capping raised incorrect shifts on abstract polygons from five to thirteen against uncapped contour. Retain uncapped contour. Independent synthetic check. On abstract polygons, both corrected shifts came from one polygon. One remaining error had the correct length and a 90 degree direction error. The paired interval reached zero. Independent synthetic check. On abstract polygons, edge-only voting corrected one of 2,400 vectors versus supported voting. Seven wrong vectors remained. The previous direction regression still blocks promotion. On abstract polygons, area correction saved one direction against joint correction but increased magnitude error. Diagonal support fixed one direction and broke another. Seven corrupted vectors were wrong. All 1,800 clean vectors passed.

Last review [09](../../archive/swarm/karla-reports/reviews/09.md) · blocked or inconclusive.

## Sources for this handover

[Baseline](../../tasks/1.19-fabijan/baseline) · [Data](../../tasks/1.19-fabijan/data) · [Research](../../tasks/1.19-fabijan/research) · [bio-seg notes](../../shared/bio-seg/BASELINE.md)

- [shared/bio-seg/BASELINE.md](../../shared/bio-seg/BASELINE.md)
- [tasks/1.19-fabijan/research/experiments/1.19-r2.md](../../tasks/1.19-fabijan/research/experiments/1.19-r2.md)
- [archive/swarm/karla-reports/Selection.md](../../archive/swarm/karla-reports/Selection.md)
- [tasks/1.19-fabijan/research/zou47-audit-0158.json](../../tasks/1.19-fabijan/research/zou47-audit-0158.json)
- [tasks/1.19-fabijan/research/zou47-audit-0224.json](../../tasks/1.19-fabijan/research/zou47-audit-0224.json)
- [tasks/1.19-fabijan/research/zou47-audit-0244.json](../../tasks/1.19-fabijan/research/zou47-audit-0244.json)
- [tasks/1.19-fabijan/research/zou47-audit-0304.json](../../tasks/1.19-fabijan/research/zou47-audit-0304.json)
- [tasks/1.19-fabijan/research/zou47-audit-0333.json](../../tasks/1.19-fabijan/research/zou47-audit-0333.json)
- [tasks/1.19-fabijan/research/zou47-audit-0413.json](../../tasks/1.19-fabijan/research/zou47-audit-0413.json)
- [tasks/1.19-fabijan/research/zou47-audit-0517.json](../../tasks/1.19-fabijan/research/zou47-audit-0517.json)
- [tasks/1.19-fabijan/research/zou47-audit-0620.json](../../tasks/1.19-fabijan/research/zou47-audit-0620.json)
- [tasks/1.19-fabijan/research/public-1217/evidence.json](../../tasks/1.19-fabijan/research/public-1217/evidence.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 09 | [Blocked or inconclusive](../../archive/swarm/karla-reports/reviews/09.md) | [Lessons](../../archive/swarm/karla-reports/lessons/09.md) · [Transfers](../../archive/swarm/karla-reports/transfers/09.md) · [Skills](../../archive/swarm/karla-reports/skills/09.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 2 | [Experiment](../../tasks/1.19-fabijan/research/experiments/1.19-r2.md) | [Plans](../../tasks/1.19-fabijan/research/plans/1.19-r2.md) |
| 1 | [Experiment](../../tasks/1.19-fabijan/research/experiments/1.19.md) | [Ideas](../../tasks/1.19-fabijan/research/ideas/1.19.md) · [Methods](../../tasks/1.19-fabijan/research/methods/1.19.md) · [Papers](../../tasks/1.19-fabijan/research/papers/1.19.md) · [Plans](../../tasks/1.19-fabijan/research/plans/1.19.md) |

[Recovery · 1.19-2.md](../../tasks/1.19-fabijan/research/recovery/1.19-2.md)

## Candidate methods, including untested ideas

[m-S2-02 · 75](../../archive/swarm/methods.jsonl#L75) · [m-S2-05 · 78](../../archive/swarm/methods.jsonl#L78) · [m-S2-06 · 79](../../archive/swarm/methods.jsonl#L79) · [m-S2-07 · 80](../../archive/swarm/methods.jsonl#L80) · [m-S2-09 · 82](../../archive/swarm/methods.jsonl#L82) · [m-S2-10 · 83](../../archive/swarm/methods.jsonl#L83) · [m-S2-11 · 84](../../archive/swarm/methods.jsonl#L84) · [m-S2-12 · 85](../../archive/swarm/methods.jsonl#L85) · [m-P9L-20 · 126](../../archive/swarm/methods.jsonl#L126) · [m-P9L-23 · 129](../../archive/swarm/methods.jsonl#L129) · [m-P9L-24 · 130](../../archive/swarm/methods.jsonl#L130) · [m-P9L-25 · 131](../../archive/swarm/methods.jsonl#L131) · [m-P9L-26 · 132](../../archive/swarm/methods.jsonl#L132) · [m-P9L-27 · 133](../../archive/swarm/methods.jsonl#L133) · [m-P9L-28 · 134](../../archive/swarm/methods.jsonl#L134) · [m-F1-01 · 180](../../archive/swarm/methods.jsonl#L180)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
