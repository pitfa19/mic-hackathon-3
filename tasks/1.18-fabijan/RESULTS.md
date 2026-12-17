# 1.18 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Historical experimental F1 fell from 0.9436 to 0.9274 after smoothing across ten images.

Smoothing improved matched position error from 0.4103 to 0.2609 pixels but doubled misses from 25 to 51. The synthetic test improved from 0.8429 to 0.9692 F1. The experimental reversal makes transfer the main issue. The synthetic ranking gain failed to replicate. At matched retention, loss rose from 0.02283 to 0.02313 on 24 fresh groups. Keep the confidence baseline. Independent synthetic replay measured loss of 0.020053 for change ranking and 0.020042 for excess. Keep the confidence baseline under the selection rule. Independent synthetic check. Stability added 18 and 17 misses against change at 50% and 75% coverage respectively. Independent synthetic check. Penalizing unmatched peaks improved recall at both coverage levels but reduced precision. Independent synthetic check. Precision improved at both coverage levels but misses rose by eight and eleven respectively. Retain the control. Independent synthetic check. At four retained variants, suppression added 24 false detections and 27 misses versus prominence. At six it added 28 and 20. Full coverage was unchanged. Persistence missed two more points at each coverage on the same synthetic scene. False calls stayed unchanged. Adaptive detection removed 683 false calls at full coverage but missed 17 additional points. Precision rose from 94.61% to 97.61%.

Last review [05](../../archive/swarm/karla-reports/reviews/05.md) · blocked or inconclusive.

## Sources for this handover

[Solutions](../../tasks/1.18-fabijan/solutions) · [Research](../../tasks/1.18-fabijan/research) · [dl4em notes](../../shared/dl4em/BASELINE.md)

- [shared/dl4em/BASELINE.md](../../shared/dl4em/BASELINE.md)
- [tasks/1.18-fabijan/research/experiments/1.18.md](../../tasks/1.18-fabijan/research/experiments/1.18.md)
- [archive/swarm/karla-reports/reviews/05.md](../../archive/swarm/karla-reports/reviews/05.md)
- [archive/swarm/DEFERRED.md](../../archive/swarm/DEFERRED.md)
- [tools/public_inputs.json](../../tools/public_inputs.json)
- [tools/verify_input.py](../../tools/verify_input.py)
- [tasks/1.18-fabijan/research/zou47-audit-0158.json](../../tasks/1.18-fabijan/research/zou47-audit-0158.json)
- [tasks/1.18-fabijan/research/zou47-audit-0224.json](../../tasks/1.18-fabijan/research/zou47-audit-0224.json)
- [tasks/1.18-fabijan/research/zou47-audit-0244.json](../../tasks/1.18-fabijan/research/zou47-audit-0244.json)
- [tasks/1.18-fabijan/research/zou47-audit-0304.json](../../tasks/1.18-fabijan/research/zou47-audit-0304.json)
- [tasks/1.18-fabijan/research/zou47-audit-0333.json](../../tasks/1.18-fabijan/research/zou47-audit-0333.json)
- [tasks/1.18-fabijan/research/zou47-audit-0413.json](../../tasks/1.18-fabijan/research/zou47-audit-0413.json)
- [tasks/1.18-fabijan/research/zou47-audit-0517.json](../../tasks/1.18-fabijan/research/zou47-audit-0517.json)
- [tasks/1.18-fabijan/research/zou47-audit-0620.json](../../tasks/1.18-fabijan/research/zou47-audit-0620.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 05 | [Blocked or inconclusive](../../archive/swarm/karla-reports/reviews/05.md) | [Lessons](../../archive/swarm/karla-reports/lessons/05.md) · [Transfers](../../archive/swarm/karla-reports/transfers/05.md) · [Skills](../../archive/swarm/karla-reports/skills/05.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 1 | [Experiment](../../tasks/1.18-fabijan/research/experiments/1.18.md) | [Ideas](../../tasks/1.18-fabijan/research/ideas/1.18.md) · [Methods](../../tasks/1.18-fabijan/research/methods/1.18.md) · [Papers](../../tasks/1.18-fabijan/research/papers/1.18.md) · [Plans](../../tasks/1.18-fabijan/research/plans/1.18.md) |

## Candidate methods, including untested ideas

[m-S6-01 · 41](../../archive/swarm/methods.jsonl#L41) · [m-S6-02 · 42](../../archive/swarm/methods.jsonl#L42) · [m-S6-07 · 47](../../archive/swarm/methods.jsonl#L47) · [m-S6-18 · 58](../../archive/swarm/methods.jsonl#L58) · [m-S6-20 · 60](../../archive/swarm/methods.jsonl#L60) · [m-P7L-11 · 120](../../archive/swarm/methods.jsonl#L120) · [m-P7L-12 · 121](../../archive/swarm/methods.jsonl#L121) · [m-P1L-09 · 169](../../archive/swarm/methods.jsonl#L169)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
