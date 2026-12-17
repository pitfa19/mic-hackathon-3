# 3.6 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Verified public diameter error 1.141 → 0.867 nm using zero images. Improved 21 of 25 cases.

A lognormal distribution centered on the catalyst diameter reduced mean error 24%. Image-based methods did poorly on specificity checks. One shared training image matched 24 of 25 outcomes of a stronger image control, so the apparent gain may be unrelated to the specimen. Synthetic diameter distribution error fell from 0.213 to 0.110 nm. Paired edges won four of 12 fields. Overlap drove the average gain and isolated rods were tied. Multiscale edges lost to both controls on synthetic replay. Mean diameter error was 1.240 nm against 1.166 for paired edges. Two synthetic targets repeated across panels. The touching-rod test reduced diameter distribution error from 0.671602 to 0.442586 nm with one repeated target. A separate acquisition test reduced error from 0.719550 to 0.633768 nm against the prior. Exchanging measurements across matched recipes gave 0.738238 nm. Keep the two experiments separate. On unequal touching rods, fitted ends gave 0.683 nm error against 0.519 nm for the prior. In a separate test, reliability fallback worsened isolated profiles at all three checkpoints. Separate lengths reduced overall diameter error from 0.66116 to 0.36600 nm against shared lengths. Touching cases improved from 0.97418 to 0.08873 nm. Fully nested cases remained worse than the prior. Four fields reused earlier target values. Separate acquisition tests raised errors from 0.61138 to 0.65475 nm with weighting and 0.58933 to 0.59164 nm with symmetry filtering (uncertain). At matched initialization, separate lengths reduced error from 0.34808 to 0.32155 nm. Touching gains (0.42243 to 0.34285 nm) and short-side gains (0.62237 to 0.61761 nm) were uncertain. Bilateral and uninformative-profile checks failed. Touching error fell from 0.533638 to 0.091991 nm, indistinguishable from flank initialization at 0.094943. Separately, measuring a second height helped bilateral contacts but harmed isolated rods at every checkpoint. Two fits cut touching-rod time from 241 to 159 ms. Span took 96 ms with uncertain accuracy difference. Two heights found 555/680 shallow and 0/674 deep contacts, hurting isolated accuracy. Both later methods missed 701/701 deep contacts. Rejection worsened error from 0.6264 to 0.6322 nm. Skipping redundant fits preserved all 24 predictions and cut touching time from 183 to 114 ms. Missing shared-length control 3460 blocks confirmation. Review 122 found worse unrelated profiles at every prefix.

Last review [11](../../archive/swarm/karla-reports/reviews/11.md) · local gain. Credit applies only to the replayed comparison.

## Sources for this handover

[Baseline](../../tasks/3.6-frane/baseline) · [Research](../../tasks/3.6-frane/research) · [sem-agents notes](../../shared/sem-agents/BASELINE.md)

- [shared/sem-agents/BASELINE.md](../../shared/sem-agents/BASELINE.md)
- [tasks/3.6-frane/baseline/scripts/tem36_example.py](../../tasks/3.6-frane/baseline/scripts/tem36_example.py)
- [tasks/3.6-frane/research/experiments/3.6.md](../../tasks/3.6-frane/research/experiments/3.6.md)
- [archive/swarm/karla-reports/reviews/11.md](../../archive/swarm/karla-reports/reviews/11.md)
- [tasks/3.6-frane/research/experiments/3.6-r3.md](../../tasks/3.6-frane/research/experiments/3.6-r3.md)
- [tasks/3.6-frane/research/zou47-audit-0158.json](../../tasks/3.6-frane/research/zou47-audit-0158.json)
- [tasks/3.6-frane/research/zou47-audit-0224.json](../../tasks/3.6-frane/research/zou47-audit-0224.json)
- [tasks/3.6-frane/research/zou47-audit-0244.json](../../tasks/3.6-frane/research/zou47-audit-0244.json)
- [tasks/3.6-frane/research/zou47-audit-0304.json](../../tasks/3.6-frane/research/zou47-audit-0304.json)
- [tasks/3.6-frane/research/zou47-audit-0328.json](../../tasks/3.6-frane/research/zou47-audit-0328.json)
- [tasks/3.6-frane/research/zou47-audit-0346.json](../../tasks/3.6-frane/research/zou47-audit-0346.json)
- [tasks/3.6-frane/research/zou47-audit-0357.json](../../tasks/3.6-frane/research/zou47-audit-0357.json)
- [tasks/3.6-frane/research/zou47-audit-0413.json](../../tasks/3.6-frane/research/zou47-audit-0413.json)
- [tasks/3.6-frane/research/zou47-audit-0444.json](../../tasks/3.6-frane/research/zou47-audit-0444.json)
- [tasks/3.6-frane/research/zou47-audit-0517.json](../../tasks/3.6-frane/research/zou47-audit-0517.json)
- [tasks/3.6-frane/research/zou47-audit-0526.json](../../tasks/3.6-frane/research/zou47-audit-0526.json)
- [tasks/3.6-frane/research/zou47-audit-0604.json](../../tasks/3.6-frane/research/zou47-audit-0604.json)
- [tasks/3.6-frane/research/zou47-audit-0616.json](../../tasks/3.6-frane/research/zou47-audit-0616.json)
- [tasks/3.6-frane/research/zou47-audit-0646.json](../../tasks/3.6-frane/research/zou47-audit-0646.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 11 | [Local gain](../../archive/swarm/karla-reports/reviews/11.md) | [Lessons](../../archive/swarm/karla-reports/lessons/11.md) · [Transfers](../../archive/swarm/karla-reports/transfers/11.md) · [Skills](../../archive/swarm/karla-reports/skills/11.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 3 | [Experiment](../../tasks/3.6-frane/research/experiments/3.6-r3.md) | [Ideas](../../tasks/3.6-frane/research/ideas/3.6-r3.md) · [Methods](../../tasks/3.6-frane/research/methods/3.6-r3.md) · [Papers](../../tasks/3.6-frane/research/papers/3.6-r3.md) · [Plans](../../tasks/3.6-frane/research/plans/3.6-r3.md) |
| 2 | [Experiment](../../tasks/3.6-frane/research/experiments/3.6-r2.md) | [Ideas](../../tasks/3.6-frane/research/ideas/3.6-r2.md) · [Methods](../../tasks/3.6-frane/research/methods/3.6-r2.md) · [Papers](../../tasks/3.6-frane/research/papers/3.6-r2.md) · [Plans](../../tasks/3.6-frane/research/plans/3.6-r2.md) |
| 1 | [Experiment](../../tasks/3.6-frane/research/experiments/3.6.md) | [Ideas](../../tasks/3.6-frane/research/ideas/3.6.md) · [Methods](../../tasks/3.6-frane/research/methods/3.6.md) · [Papers](../../tasks/3.6-frane/research/papers/3.6.md) · [Plans](../../tasks/3.6-frane/research/plans/3.6.md) |

[Recovery · 3.6-2.md](../../tasks/3.6-frane/research/recovery/3.6-2.md)

## Candidate methods, including untested ideas

[m-S3-16 · 37](../../archive/swarm/methods.jsonl#L37) · [m-S3-17 · 38](../../archive/swarm/methods.jsonl#L38)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
