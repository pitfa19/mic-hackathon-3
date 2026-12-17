# 1.19 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Historical inner-region overlap 0.866 on 52 tiles. No discontinuity score.

The M5 laptop ran YOLOv11 on 52 public 640-pixel test tiles. Outer-class overlap was 0.065 directly, 0.456 when comparing rings and 0.868 when comparing enclosed regions. The mask convention matters. Karla and mini checks of bytes and generated polygons produced no real gap result. The single-fetch rule, closed model loading and compute caps were internal historical choices.

[Current restart brief](../../tasks/1.19-fabijan/RESTART.md) · Pre-restart review [09](../../archive/swarm/karla-reports/reviews/09.md) · blocked or inconclusive.

## Sources for this handover

[Baseline](../../tasks/1.19-fabijan/baseline) · [Data](../../tasks/1.19-fabijan/data) · [Research](../../tasks/1.19-fabijan/research) · [bio-seg notes](../../shared/bio-seg/BASELINE.md)

- [tasks/1.19-fabijan/RESTART.md](../../tasks/1.19-fabijan/RESTART.md)
- [tasks/1.19-fabijan/research/input-audit-2026-12-17.md](../../tasks/1.19-fabijan/research/input-audit-2026-12-17.md)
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
