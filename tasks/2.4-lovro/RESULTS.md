# 2.4 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Retained four-shot ridge 0.40957 → 0.43117, winning on nine of ten public columns.

Coverage fell from 176 to 172 of 180 parameters. Clipped ridge reached 0.433528 with 173 covered on reused columns, an exploratory result. With full ridge point estimates fixed, even ideal interval widths cannot reach 0.537. Better estimates matter more than adjusting widths. The saved lens-only fit scores 0.172 on seed 211, below nominal, because its image analysis agrees with the model on only 5 of 17 settings. Synthetic replay reduced column error from 0.570 to 0.530 prior units. Sensitivity to the assumed prior scale limits the result. The organizer calls solve.py with level, seed, URL, output path and team. Each level averages three seeds. Each seed allows 3,000 full acquisitions and 5,400 seconds from the first column call. Ties use acquisition count. Synthetic inversion has not validated this interface. Independent local replay (synthetic diagnostic). Empirical scaling did not improve inversion error. The control-to-candidate error ratio was 0.998. Independent synthetic check. The bounded update missed the required check on all three panels. Replay error was 0.93794 against 0.92002 for the bridge control. Independent synthetic check. The update veto lost to pooling on both mean error (0.94272 versus 0.93318 prior units) and the large-scale 95th percentile. Independent synthetic check. The large-case 95th percentile fell to 3.295 from 7.729 for bridge. The paired mean and tail intervals included zero gain. Earlier panels still veto the change. Independent synthetic check. Scaling reduced mean error from 0.992 to 0.954 against products. One group drove the gain. Both the mean and upper-tail intervals included zero. Independent synthetic replay. The update limit raised error from 0.8833 to 0.8886 prior units against scaling. Both intervals for large-case tail differences included zero. Synthetic replay. Halving the radius repeated 67 of 68 proposal measurements. Mean error rose from 0.966599 to 0.972653 versus scaling. The large-case 95th percentile also regressed. Synthetic replay. Step clipping eliminated repeated proposals in 75 opportunities. Scaling still won on mean loss by 0.005067. Damping avoided all 55 repeat opportunities but raised mean error from 0.930688 to 0.939212 and large-case tail error from 3.383687 to 3.420229. Earlier control 3458 remains missing.

Last review [35](../../archive/swarm/karla-reports/reviews/35.md) · negative. Earlier gain [06](../../archive/swarm/karla-reports/reviews/06.md) still stands. Credit applies only to the replayed comparison.

## Sources for this handover

[Baseline](../../tasks/2.4-lovro/baseline) · [Solutions](../../tasks/2.4-lovro/solutions) · [Results](../../tasks/2.4-lovro/results) · [Research](../../tasks/2.4-lovro/research) · [mlm3-physics notes](../../shared/mlm3-physics/BASELINE.md)

- [shared/mlm3-physics/BASELINE.md](../../shared/mlm3-physics/BASELINE.md)
- [tasks/2.4-lovro/results/baselines/titan_l1_submission.json](../../tasks/2.4-lovro/results/baselines/titan_l1_submission.json)
- [archive/swarm/karla-reports/reviews/06.md](../../archive/swarm/karla-reports/reviews/06.md)
- [archive/swarm/karla-reports/reviews/35.md](../../archive/swarm/karla-reports/reviews/35.md)
- [tasks/2.4-lovro/research/experiments/2.4-r4.md](../../tasks/2.4-lovro/research/experiments/2.4-r4.md)
- [tasks/2.4-lovro/solutions/lovro/README.md](../../tasks/2.4-lovro/solutions/lovro/README.md)
- [tasks/2.4-lovro/research/zou47-audit-0158.json](../../tasks/2.4-lovro/research/zou47-audit-0158.json)
- [tasks/2.4-lovro/research/zou47-audit-0224.json](../../tasks/2.4-lovro/research/zou47-audit-0224.json)
- [tasks/2.4-lovro/research/zou47-audit-0235.json](../../tasks/2.4-lovro/research/zou47-audit-0235.json)
- [tasks/2.4-lovro/research/zou47-audit-0251.json](../../tasks/2.4-lovro/research/zou47-audit-0251.json)
- [tasks/2.4-lovro/research/zou47-audit-0316.json](../../tasks/2.4-lovro/research/zou47-audit-0316.json)
- [tasks/2.4-lovro/research/zou47-audit-0328.json](../../tasks/2.4-lovro/research/zou47-audit-0328.json)
- [tasks/2.4-lovro/research/zou47-audit-0357.json](../../tasks/2.4-lovro/research/zou47-audit-0357.json)
- [tasks/2.4-lovro/research/zou47-audit-0425.json](../../tasks/2.4-lovro/research/zou47-audit-0425.json)
- [tasks/2.4-lovro/research/zou47-audit-0500.json](../../tasks/2.4-lovro/research/zou47-audit-0500.json)
- [tasks/2.4-lovro/research/zou47-audit-0534.json](../../tasks/2.4-lovro/research/zou47-audit-0534.json)
- [tasks/2.4-lovro/research/zou47-audit-0629.json](../../tasks/2.4-lovro/research/zou47-audit-0629.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 06 | [Local gain](../../archive/swarm/karla-reports/reviews/06.md) | [Lessons](../../archive/swarm/karla-reports/lessons/06.md) · [Transfers](../../archive/swarm/karla-reports/transfers/06.md) · [Skills](../../archive/swarm/karla-reports/skills/06.md) |
| 35 | [Negative](../../archive/swarm/karla-reports/reviews/35.md) | [Lessons](../../archive/swarm/karla-reports/lessons/35.md) · [Transfers](../../archive/swarm/karla-reports/transfers/35.md) · [Skills](../../archive/swarm/karla-reports/skills/35.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 5 | No report | [Ideas](../../tasks/2.4-lovro/research/ideas/2.4-r5.md) · [Papers](../../tasks/2.4-lovro/research/papers/2.4-r5.md) · [Plans](../../tasks/2.4-lovro/research/plans/2.4-r5.md) |
| 4 | [Experiment](../../tasks/2.4-lovro/research/experiments/2.4-r4.md) | [Ideas](../../tasks/2.4-lovro/research/ideas/2.4-r4.md) · [Methods](../../tasks/2.4-lovro/research/methods/2.4-r4.md) · [Papers](../../tasks/2.4-lovro/research/papers/2.4-r4.md) · [Plans](../../tasks/2.4-lovro/research/plans/2.4-r4.md) |
| 3 | [Experiment](../../tasks/2.4-lovro/research/experiments/2.4-r3.md) | [Ideas](../../tasks/2.4-lovro/research/ideas/2.4-r3.md) · [Methods](../../tasks/2.4-lovro/research/methods/2.4-r3.md) · [Papers](../../tasks/2.4-lovro/research/papers/2.4-r3.md) · [Plans](../../tasks/2.4-lovro/research/plans/2.4-r3.md) |
| 2 | [Experiment](../../tasks/2.4-lovro/research/experiments/2.4-r2.md) | [Ideas](../../tasks/2.4-lovro/research/ideas/2.4-r2.md) · [Methods](../../tasks/2.4-lovro/research/methods/2.4-r2.md) · [Papers](../../tasks/2.4-lovro/research/papers/2.4-r2.md) · [Plans](../../tasks/2.4-lovro/research/plans/2.4-r2.md) |
| 1 | [Experiment](../../tasks/2.4-lovro/research/experiments/2.4.md) | [Ideas](../../tasks/2.4-lovro/research/ideas/2.4.md) · [Methods](../../tasks/2.4-lovro/research/methods/2.4.md) · [Papers](../../tasks/2.4-lovro/research/papers/2.4.md) · [Plans](../../tasks/2.4-lovro/research/plans/2.4.md) |

[Recovery · 2.4-2.md](../../tasks/2.4-lovro/research/recovery/2.4-2.md)

[Recovery · 2.4-3.md](../../tasks/2.4-lovro/research/recovery/2.4-3.md)

## Candidate methods, including untested ideas

[m-S5-01 · 97](../../archive/swarm/methods.jsonl#L97) · [m-S5-02 · 98](../../archive/swarm/methods.jsonl#L98) · [m-S5-03 · 99](../../archive/swarm/methods.jsonl#L99) · [m-S5-04 · 100](../../archive/swarm/methods.jsonl#L100) · [m-S5-05 · 101](../../archive/swarm/methods.jsonl#L101)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
