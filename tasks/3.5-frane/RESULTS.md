# 3.5 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Historical crop, 0.172 Hz frequency error but 0.922 relative potential contrast error.

Interpolation used 13,671 of 102,541 points. The large energy contrast error limits interpretation. A later metadata audit identified a bundled decoder but stopped before any numerical replay. Adaptive contrast improved in all four measured quadrants. Held-column similarity reached 0.413 against a required 0.5. The failed transport was separately charged before a successful retry. Independent local replay (synthetic diagnostic). Observed contrast error fell from 0.417 to 0.350 while clean-field accuracy worsened under both offsets. Independent synthetic check. Offset correction lost to pooled smoothing on all six fields at both nonzero offsets. Independent synthetic check. At 0.09 drift, subtraction lowered mean loss from 4.431 to 2.195 versus adaptive smoothing. At 0.03 drift it raised loss from 1.041 to 1.482. The direction held in all six fields at each level. Independent synthetic check. At 0.03 drift, attenuation reduced clean loss to 0.9585 versus 0.9966 for adaptive and 1.3953 for full subtraction across six fields. At 0.09 drift it tied full subtraction on every field. The earlier advantage there came from one field. Observed output stayed fixed. Independent synthetic replay. At low drift, mean clean loss fell from 0.935136 to 0.909261 against adaptive interpolation, but three of six fields regressed. High drift showed no reliable advantage over full subtraction. Synthetic replay. The high-drift gain survived deletion checks. Regression at low drift blocks adoption. Review 119 found three high-drift field regressions versus held. Removing either of two fields reversed the mean comparison.

Last review [27](../../archive/swarm/karla-reports/reviews/27.md) · blocked or inconclusive.

## Sources for this handover

[Baseline](../../tasks/3.5-frane/baseline) · [Research](../../tasks/3.5-frane/research) · [active-b notes](../../shared/active-b/BASELINE.md)

- [shared/active-b/BASELINE.md](../../shared/active-b/BASELINE.md)
- [tasks/3.5-frane/baseline/scripts/mapping.py](../../tasks/3.5-frane/baseline/scripts/mapping.py)
- [archive/swarm/karla-reports/reviews/27.md](../../archive/swarm/karla-reports/reviews/27.md)
- [tasks/3.5-frane/research/experiments/3.5-r2.md](../../tasks/3.5-frane/research/experiments/3.5-r2.md)
- [tasks/3.5-frane/research/experiments/3.5-r3.md](../../tasks/3.5-frane/research/experiments/3.5-r3.md)
- [tools/public_inputs.json](../../tools/public_inputs.json)
- [tools/verify_input.py](../../tools/verify_input.py)
- [tasks/3.5-frane/research/zou47-audit-0224.json](../../tasks/3.5-frane/research/zou47-audit-0224.json)
- [tasks/3.5-frane/research/zou47-audit-0235.json](../../tasks/3.5-frane/research/zou47-audit-0235.json)
- [tasks/3.5-frane/research/zou47-audit-0304.json](../../tasks/3.5-frane/research/zou47-audit-0304.json)
- [tasks/3.5-frane/research/zou47-audit-0336.json](../../tasks/3.5-frane/research/zou47-audit-0336.json)
- [tasks/3.5-frane/research/zou47-audit-0411.json](../../tasks/3.5-frane/research/zou47-audit-0411.json)
- [tasks/3.5-frane/research/zou47-audit-0449.json](../../tasks/3.5-frane/research/zou47-audit-0449.json)
- [tasks/3.5-frane/research/zou47-audit-0539.json](../../tasks/3.5-frane/research/zou47-audit-0539.json)
- [tasks/3.5-frane/research/zou47-audit-0646.json](../../tasks/3.5-frane/research/zou47-audit-0646.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 27 | [Blocked or inconclusive](../../archive/swarm/karla-reports/reviews/27.md) | [Lessons](../../archive/swarm/karla-reports/lessons/27.md) · [Transfers](../../archive/swarm/karla-reports/transfers/27.md) · [Skills](../../archive/swarm/karla-reports/skills/27.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 3 | [Experiment](../../tasks/3.5-frane/research/experiments/3.5-r3.md) | [Ideas](../../tasks/3.5-frane/research/ideas/3.5-r3.md) · [Methods](../../tasks/3.5-frane/research/methods/3.5-r3.md) · [Papers](../../tasks/3.5-frane/research/papers/3.5-r3.md) · [Plans](../../tasks/3.5-frane/research/plans/3.5-r3.md) |
| 2 | [Experiment](../../tasks/3.5-frane/research/experiments/3.5-r2.md) | [Ideas](../../tasks/3.5-frane/research/ideas/3.5-r2.md) · [Methods](../../tasks/3.5-frane/research/methods/3.5-r2.md) · [Papers](../../tasks/3.5-frane/research/papers/3.5-r2.md) · [Plans](../../tasks/3.5-frane/research/plans/3.5-r2.md) |
| 1 | [Experiment](../../tasks/3.5-frane/research/experiments/3.5.md) | [Ideas](../../tasks/3.5-frane/research/ideas/3.5.md) · [Methods](../../tasks/3.5-frane/research/methods/3.5.md) · [Papers](../../tasks/3.5-frane/research/papers/3.5.md) · [Plans](../../tasks/3.5-frane/research/plans/3.5.md) |

[Recovery · 3.5-2.md](../../tasks/3.5-frane/research/recovery/3.5-2.md)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
