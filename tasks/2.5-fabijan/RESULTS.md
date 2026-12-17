# 2.5 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Full-frame control 0.33875 vs frozen taper 0.33862 and coarse 0 on 17 local specimens. Film only.

No object-resolution improvement appeared. Reducing tile mismatch 283-fold changed no seam penalty. The whole-frame method took 32.10 ms vs 167.72 ms for the later tiled method in the same tracing setup. Independent local replay (exposed development only). The candidate raised loss from 43.972% to 44.128% with regressions in object and seam scores. Independent synthetic check. Detail correlation increased by 0.00119 overall. Under contrast reversal it decreased by 0.00485 against the thickness control, with losses on all three seeds. Independent synthetic check. Local fitting raised high-frequency correlation from 0.09995 to 0.17764 in reversed contrast. All three methods had zero mean object-resolution gain. In synthetic replay local correction reduced the mean object resolution score by 0.002994 versus thickness. Only one seed changed the score. It gained 0.04490 with the right sign and lost 0.22452 with the wrong one. Independent synthetic replay. All 12 improved frequency crossings among 120 comparisons came from two objects where matched blur crossed at bin zero. High-frequency detail and film scores worsened. No resolution gain established. All 60 eligible film hashes matched blur. Both changed object crossings used the wrong sign on synthetic replay. Wrong signs reduced high-frequency correlation in all ten synthetic scenes against matched blur. Five correct-sign window crossings improved and seven wrong-sign crossings worsened. Review 123 found worse high-frequency detail in every wrong-sign condition versus blur.

Last review [38](../../archive/swarm/karla-reports/reviews/38.md) · negative. Earlier gain [06](../../archive/swarm/karla-reports/reviews/06.md) still stands. Credit applies only to the replayed comparison.

## Sources for this handover

[Data](../../tasks/2.5-fabijan/data) · [Research](../../tasks/2.5-fabijan/research) · [mlm3-physics notes](../../shared/mlm3-physics/BASELINE.md)

- [shared/mlm3-physics/BASELINE.md](../../shared/mlm3-physics/BASELINE.md)
- [archive/swarm/karla-reports/reviews/06.md](../../archive/swarm/karla-reports/reviews/06.md)
- [archive/swarm/karla-reports/reviews/38.md](../../archive/swarm/karla-reports/reviews/38.md)
- [tasks/2.5-fabijan/research/experiments/2.5-r3.md](../../tasks/2.5-fabijan/research/experiments/2.5-r3.md)
- [tasks/2.5-fabijan/research/experiments/2.5-r4.md](../../tasks/2.5-fabijan/research/experiments/2.5-r4.md)
- [archive/swarm/karla-reports/Selection.md](../../archive/swarm/karla-reports/Selection.md)
- [tasks/2.5-fabijan/research/zou47-audit-0235.json](../../tasks/2.5-fabijan/research/zou47-audit-0235.json)
- [tasks/2.5-fabijan/research/zou47-audit-0257.json](../../tasks/2.5-fabijan/research/zou47-audit-0257.json)
- [tasks/2.5-fabijan/research/zou47-audit-0328.json](../../tasks/2.5-fabijan/research/zou47-audit-0328.json)
- [tasks/2.5-fabijan/research/zou47-audit-0401.json](../../tasks/2.5-fabijan/research/zou47-audit-0401.json)
- [tasks/2.5-fabijan/research/zou47-audit-0435.json](../../tasks/2.5-fabijan/research/zou47-audit-0435.json)
- [tasks/2.5-fabijan/research/zou47-audit-0517.json](../../tasks/2.5-fabijan/research/zou47-audit-0517.json)
- [tasks/2.5-fabijan/research/zou47-audit-0604.json](../../tasks/2.5-fabijan/research/zou47-audit-0604.json)
- [tasks/2.5-fabijan/research/zou47-audit-0652.json](../../tasks/2.5-fabijan/research/zou47-audit-0652.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 06 | [Local gain](../../archive/swarm/karla-reports/reviews/06.md) | [Lessons](../../archive/swarm/karla-reports/lessons/06.md) · [Transfers](../../archive/swarm/karla-reports/transfers/06.md) · [Skills](../../archive/swarm/karla-reports/skills/06.md) |
| 38 | [Negative](../../archive/swarm/karla-reports/reviews/38.md) | [Lessons](../../archive/swarm/karla-reports/lessons/38.md) · [Transfers](../../archive/swarm/karla-reports/transfers/38.md) · [Skills](../../archive/swarm/karla-reports/skills/38.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 5 | No report | [Ideas](../../tasks/2.5-fabijan/research/ideas/2.5-r5.md) · [Papers](../../tasks/2.5-fabijan/research/papers/2.5-r5.md) · [Plans](../../tasks/2.5-fabijan/research/plans/2.5-r5.md) |
| 4 | [Experiment](../../tasks/2.5-fabijan/research/experiments/2.5-r4.md) | [Ideas](../../tasks/2.5-fabijan/research/ideas/2.5-r4.md) · [Methods](../../tasks/2.5-fabijan/research/methods/2.5-r4.md) · [Papers](../../tasks/2.5-fabijan/research/papers/2.5-r4.md) · [Plans](../../tasks/2.5-fabijan/research/plans/2.5-r4.md) |
| 3 | [Experiment](../../tasks/2.5-fabijan/research/experiments/2.5-r3.md) | [Ideas](../../tasks/2.5-fabijan/research/ideas/2.5-r3.md) · [Methods](../../tasks/2.5-fabijan/research/methods/2.5-r3.md) · [Papers](../../tasks/2.5-fabijan/research/papers/2.5-r3.md) · [Plans](../../tasks/2.5-fabijan/research/plans/2.5-r3.md) |
| 2 | [Experiment](../../tasks/2.5-fabijan/research/experiments/2.5-r2.md) | [Ideas](../../tasks/2.5-fabijan/research/ideas/2.5-r2.md) · [Methods](../../tasks/2.5-fabijan/research/methods/2.5-r2.md) · [Papers](../../tasks/2.5-fabijan/research/papers/2.5-r2.md) · [Plans](../../tasks/2.5-fabijan/research/plans/2.5-r2.md) |
| 1 | [Experiment](../../tasks/2.5-fabijan/research/experiments/2.5.md) | [Ideas](../../tasks/2.5-fabijan/research/ideas/2.5.md) · [Methods](../../tasks/2.5-fabijan/research/methods/2.5.md) · [Papers](../../tasks/2.5-fabijan/research/papers/2.5.md) · [Plans](../../tasks/2.5-fabijan/research/plans/2.5.md) |

[Recovery · 2.5-2.md](../../tasks/2.5-fabijan/research/recovery/2.5-2.md)

[Recovery · 2.5-3.md](../../tasks/2.5-fabijan/research/recovery/2.5-3.md)

## Candidate methods, including untested ideas

[m-S1-15 · 15](../../archive/swarm/methods.jsonl#L15) · [m-S1-16 · 16](../../archive/swarm/methods.jsonl#L16)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
