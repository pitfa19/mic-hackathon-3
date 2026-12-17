# 1.6 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Only 33/150 medium planes in the historical projection test. No verified 3D result.

On 12 held-out synthetic translations, refinement cut mean error from 0.06052 to 0.01154 medium voxels. The 5.24× pooled gain includes 46.02× on clean cases, 4.63× at 10% noise and 3.68× at 30%. One validation case regressed and no held-out case did. The noise calculation bounds root mean square error under model assumptions. It cannot prove a lower limit on mean distance. The best image correlation and structural similarity came from different depths in a truncated volume. None of the 14 high volumes provides independent evidence about a second medium specimen. Synthetic replay recovered all 48 poses. Each comparison with the two closest controls rested on two groups out of 24, with uncertainty reaching zero gain. Independent synthetic off-grid replay reduced mean corner error from 5.869 to 0.201 voxels across 72 volumes. The candidate searched more angles. Real registration remains unverified. Independent synthetic check. Angular refinement cut corner error by 28.6% against grid search. All three methods missed the same five corrupted translations. Independent synthetic check. Voting reduced translation misses from seven to six. Evidence for an improvement was inconclusive. Independent synthetic check. Forward ranking corrected seven of ten corrupted translation misses. One remaining error grew from 9.994 to 16.016. The paired interval still included zero. Independent synthetic check. Refinement recovered all five shifts missed by sweep. Every true shift was available on replay. Five of six earlier misses lacked the true proposal, and the first panel lost one correct shift. On synthetic replay, gradient proposals lost one corrupted translation. Six intensity proposals retained lower mean error. Plane voting changed 71 of 144 shortlists but never won. All three wrong translations had a correct alternative on the list.

Last review [05](../../archive/swarm/karla-reports/reviews/05.md) · blocked or inconclusive.

## Sources for this handover

[Solutions](../../tasks/1.6-fabijan/solutions) · [Data](../../tasks/1.6-fabijan/data) · [Research](../../tasks/1.6-fabijan/research) · [registration notes](../../shared/registration/BASELINE.md) · [Shared registration](../../shared/registration/scripts/rfi_match.py)

- [shared/registration/BASELINE.md](../../shared/registration/BASELINE.md)
- [shared/registration/scripts/rfi_match.py](../../shared/registration/scripts/rfi_match.py)
- [archive/swarm/karla-reports/reviews/05.md](../../archive/swarm/karla-reports/reviews/05.md)
- [tasks/1.6-fabijan/research/experiments/1.6-r2.md](../../tasks/1.6-fabijan/research/experiments/1.6-r2.md)
- [tasks/1.6-fabijan/research/methods/1.6-r2.md](../../tasks/1.6-fabijan/research/methods/1.6-r2.md)
- [tasks/1.6-fabijan/research/zou47-audit-0158.json](../../tasks/1.6-fabijan/research/zou47-audit-0158.json)
- [tasks/1.6-fabijan/research/zou47-audit-0224.json](../../tasks/1.6-fabijan/research/zou47-audit-0224.json)
- [tasks/1.6-fabijan/research/zou47-audit-0244.json](../../tasks/1.6-fabijan/research/zou47-audit-0244.json)
- [tasks/1.6-fabijan/research/zou47-audit-0304.json](../../tasks/1.6-fabijan/research/zou47-audit-0304.json)
- [tasks/1.6-fabijan/research/zou47-audit-0333.json](../../tasks/1.6-fabijan/research/zou47-audit-0333.json)
- [tasks/1.6-fabijan/research/zou47-audit-0413.json](../../tasks/1.6-fabijan/research/zou47-audit-0413.json)
- [tasks/1.6-fabijan/research/zou47-audit-0517.json](../../tasks/1.6-fabijan/research/zou47-audit-0517.json)
- [tasks/1.6-fabijan/research/zou47-audit-0604.json](../../tasks/1.6-fabijan/research/zou47-audit-0604.json)
- [tasks/1.6-fabijan/research/zou47-audit-0620.json](../../tasks/1.6-fabijan/research/zou47-audit-0620.json)
- [tasks/1.6-fabijan/research/public-1217/evidence.json](../../tasks/1.6-fabijan/research/public-1217/evidence.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 05 | [Blocked or inconclusive](../../archive/swarm/karla-reports/reviews/05.md) | [Lessons](../../archive/swarm/karla-reports/lessons/05.md) · [Transfers](../../archive/swarm/karla-reports/transfers/05.md) · [Skills](../../archive/swarm/karla-reports/skills/05.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 2 | [Experiment](../../tasks/1.6-fabijan/research/experiments/1.6-r2.md) | [Ideas](../../tasks/1.6-fabijan/research/ideas/1.6-r2.md) · [Methods](../../tasks/1.6-fabijan/research/methods/1.6-r2.md) · [Papers](../../tasks/1.6-fabijan/research/papers/1.6-r2.md) · [Plans](../../tasks/1.6-fabijan/research/plans/1.6-r2.md) |
| 1 | [Experiment](../../tasks/1.6-fabijan/research/experiments/1.6.md) | [Ideas](../../tasks/1.6-fabijan/research/ideas/1.6.md) · [Methods](../../tasks/1.6-fabijan/research/methods/1.6.md) · [Papers](../../tasks/1.6-fabijan/research/papers/1.6.md) · [Plans](../../tasks/1.6-fabijan/research/plans/1.6.md) |

## Candidate methods, including untested ideas

[m-S2-13 · 86](../../archive/swarm/methods.jsonl#L86) · [m-S2-14 · 87](../../archive/swarm/methods.jsonl#L87) · [m-S2-16 · 89](../../archive/swarm/methods.jsonl#L89) · [m-S2-17 · 90](../../archive/swarm/methods.jsonl#L90) · [m-S2-18 · 91](../../archive/swarm/methods.jsonl#L91)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
