# 2.6 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Hybrid missed 1/2,400 in ordinary folds but 409/1,800 under shift. Radial missed 170 under shift.

Ranking features lost five ordinary hits against raw features. The later correction reduced shifted errors to 311 but still trailed the radial control. Hand-built symmetry does not establish that the model learned it. Independent local replay (synthetic diagnostic). The candidate made eight additional shifted errors. Loss rose from 12.500% to 14.722%. Development replay. With a fresh training draw on previously seen evaluation fields, calibration missed 112 of 360 shifted fields versus 46 for radial features. Unchanged predictions under transformations did not ensure accuracy. Exposed development check. Correction made 137 shifted errors in 360 fields versus 133 for raw and 45 for radial. Retain radial. On exposed development fields, standardization canceled the linear correction to within 3.89e-15 across 7,200 values. Both variants missed 97 of 360 shifted fields versus 44 for radial features. All 720 replay images had prior development exposure. Splitting features reduced shifted errors from 44 to 41 of 360 against radial features but increased ordinary errors from eight to 39 of 360. Scaling changed no predictions. On exposed fields, ridge reduced shifted errors from 45 to 36 but increased ordinary errors from 13 to 24. On exposed fields, residual features made 47 shifted errors versus 34 combined. None of 6,480 transformed decisions changed. Review 123 counted 38 shifted errors each for pooled and combined on exposed fields. Rounding hid the tie. First-class errors increased from 11 to 12.

Last review [18](../../archive/swarm/karla-reports/reviews/18.md) · negative.

## Sources for this handover

[Baseline](../../tasks/2.6-fabijan/baseline) · [Research](../../tasks/2.6-fabijan/research) · [physics-a notes](../../shared/physics-a/BASELINE.md)

- [shared/physics-a/BASELINE.md](../../shared/physics-a/BASELINE.md)
- [tasks/2.6-fabijan/baseline/scripts/task26_descriptors.py](../../tasks/2.6-fabijan/baseline/scripts/task26_descriptors.py)
- [archive/swarm/karla-reports/reviews/18.md](../../archive/swarm/karla-reports/reviews/18.md)
- [tasks/2.6-fabijan/research/experiments/2.6.md](../../tasks/2.6-fabijan/research/experiments/2.6.md)
- [tasks/2.6-fabijan/research/experiments/2.6-r2.md](../../tasks/2.6-fabijan/research/experiments/2.6-r2.md)
- [tasks/2.6-fabijan/research/zou47-audit-0235.json](../../tasks/2.6-fabijan/research/zou47-audit-0235.json)
- [tasks/2.6-fabijan/research/zou47-audit-0257.json](../../tasks/2.6-fabijan/research/zou47-audit-0257.json)
- [tasks/2.6-fabijan/research/zou47-audit-0328.json](../../tasks/2.6-fabijan/research/zou47-audit-0328.json)
- [tasks/2.6-fabijan/research/zou47-audit-0401.json](../../tasks/2.6-fabijan/research/zou47-audit-0401.json)
- [tasks/2.6-fabijan/research/zou47-audit-0435.json](../../tasks/2.6-fabijan/research/zou47-audit-0435.json)
- [tasks/2.6-fabijan/research/zou47-audit-0517.json](../../tasks/2.6-fabijan/research/zou47-audit-0517.json)
- [tasks/2.6-fabijan/research/zou47-audit-0604.json](../../tasks/2.6-fabijan/research/zou47-audit-0604.json)
- [tasks/2.6-fabijan/research/zou47-audit-0652.json](../../tasks/2.6-fabijan/research/zou47-audit-0652.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 18 | [Negative](../../archive/swarm/karla-reports/reviews/18.md) | [Lessons](../../archive/swarm/karla-reports/lessons/18.md) · [Transfers](../../archive/swarm/karla-reports/transfers/18.md) · [Skills](../../archive/swarm/karla-reports/skills/18.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 2 | [Experiment](../../tasks/2.6-fabijan/research/experiments/2.6-r2.md) | [Ideas](../../tasks/2.6-fabijan/research/ideas/2.6-r2.md) · [Methods](../../tasks/2.6-fabijan/research/methods/2.6-r2.md) · [Papers](../../tasks/2.6-fabijan/research/papers/2.6-r2.md) · [Plans](../../tasks/2.6-fabijan/research/plans/2.6-r2.md) |
| 1 | [Experiment](../../tasks/2.6-fabijan/research/experiments/2.6.md) | [Ideas](../../tasks/2.6-fabijan/research/ideas/2.6.md) · [Methods](../../tasks/2.6-fabijan/research/methods/2.6.md) · [Papers](../../tasks/2.6-fabijan/research/papers/2.6.md) · [Plans](../../tasks/2.6-fabijan/research/plans/2.6.md) |

[Recovery · 2.6-2.md](../../tasks/2.6-fabijan/research/recovery/2.6-2.md)

## Candidate methods, including untested ideas

[m-S4-09 · 69](../../archive/swarm/methods.jsonl#L69) · [m-S5-08 · 104](../../archive/swarm/methods.jsonl#L104) · [m-S5-11 · 107](../../archive/swarm/methods.jsonl#L107)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
