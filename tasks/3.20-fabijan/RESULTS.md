# 3.20 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Gradient policy accepted 0/6 synthetic scenes. Vacuum error rose from 0.00930 to 0.02293 rad.

Gradient disagreement picked the same two weak fringes as the simpler rule. Rejecting everything gives no usable measurements. The separate vacuum diagnostic favored the zero predictor over spatial prediction. On 96 synthetic groups with bias bounded by 0.08 rad, interval loss fell from 0.25963 to 0.21889. Worst bounded coverage was 95.34%. With the stress condition included, loss rose from 0.41668 to 0.47854. Under stress alone, coverage fell from 24.43% to 3.50%. The bias bound needs independent support. A second replay on 960 synthetic groups reduced interval loss from 0.26150 to 0.22230 under the same bounded model. Pooled coverage was 97.03%, but one high-visibility frame among seven weak frames gave 93.13% at the bias and noise limits. Calibration improved mixed-visibility coverage from 93.14% to 95.07% in a later synthetic check. Main coverage fell from 97.03% to 96.81%. Coverage was only 4.89% at excessive bias. The result assumes independent Gaussian noise. Independent synthetic replays. Block intervals covered 97.02% overall and 91.67% under mixed visibility, below the 94% requirement. The veto raised reset errors from 305 to 366 of 720 and tied at 437 under common bias. The variance bound raised worst in-range coverage from 89.95% to 96.03% at 4.12% higher loss. Common noise and excess bias reduced coverage to 76.71% and 10.14%. All three changes failed their checks. At 60% retention, zero calibration cut wrong accepts from 453 to 47 of 720 under common bias and from 363 to 47 after reset. Gradient error rose 19.61%. Spatial calibration cut errors 64 to 51, worsening gradients 7.5%. Widening improved coverage 90.58% to 95.43% at 2.21% higher loss. Mismatched references raised wrong accepts from 60 to 275/720 at 47.5% coverage. Joint reference and gradient changes cut replay errors from 44 to 7/720 despite inconclusive development. Widening preserved 4,480 centers but raised loss and missed 94% coverage at 93.46%. At matched shrinkage, interpolation missed 169/360 curved targets versus 29 locally. Coverage passed with five narrower intervals and higher loss. Midpoint cut errors from 63 to 25/720 but covered 91.67% off-center. Counting identical drift once, four references lost 51/720 versus midpoint 31 and local 45. No interval narrowed across 4,480 rows. All 225 wider primary intervals increased loss. Protected coverage reached 95.11% versus 76.17% under common noise. Review 122 counted 41 quadratic errors versus 24 local.

Last review [24](../../archive/swarm/karla-reports/reviews/24.md) · negative.

## Sources for this handover

[Solutions](../../tasks/3.20-fabijan/solutions) · [Research](../../tasks/3.20-fabijan/research) · [dl4em notes](../../shared/dl4em/BASELINE.md)

- [shared/dl4em/BASELINE.md](../../shared/dl4em/BASELINE.md)
- [tasks/3.20-fabijan/solutions/p7/holo_p7.py](../../tasks/3.20-fabijan/solutions/p7/holo_p7.py)
- [archive/swarm/karla-reports/reviews/24.md](../../archive/swarm/karla-reports/reviews/24.md)
- [tasks/3.20-fabijan/research/experiments/3.20-r2.md](../../tasks/3.20-fabijan/research/experiments/3.20-r2.md)
- [tasks/3.20-fabijan/research/experiments/3.20-r3.md](../../tasks/3.20-fabijan/research/experiments/3.20-r3.md)
- [tools/public_inputs.json](../../tools/public_inputs.json)
- [tools/verify_input.py](../../tools/verify_input.py)
- [tasks/3.20-fabijan/research/zou47-audit.json](../../tasks/3.20-fabijan/research/zou47-audit.json)
- [tasks/3.20-fabijan/research/zou47-replay.json](../../tasks/3.20-fabijan/research/zou47-replay.json)
- [tasks/3.20-fabijan/research/zou47-audit-0158.json](../../tasks/3.20-fabijan/research/zou47-audit-0158.json)
- [tasks/3.20-fabijan/research/zou47-audit-0235.json](../../tasks/3.20-fabijan/research/zou47-audit-0235.json)
- [tasks/3.20-fabijan/research/zou47-audit-0244.json](../../tasks/3.20-fabijan/research/zou47-audit-0244.json)
- [tasks/3.20-fabijan/research/zou47-audit-0257.json](../../tasks/3.20-fabijan/research/zou47-audit-0257.json)
- [tasks/3.20-fabijan/research/zou47-audit-0304.json](../../tasks/3.20-fabijan/research/zou47-audit-0304.json)
- [tasks/3.20-fabijan/research/zou47-audit-0328.json](../../tasks/3.20-fabijan/research/zou47-audit-0328.json)
- [tasks/3.20-fabijan/research/zou47-audit-0333.json](../../tasks/3.20-fabijan/research/zou47-audit-0333.json)
- [tasks/3.20-fabijan/research/zou47-audit-0346.json](../../tasks/3.20-fabijan/research/zou47-audit-0346.json)
- [tasks/3.20-fabijan/research/zou47-audit-0413.json](../../tasks/3.20-fabijan/research/zou47-audit-0413.json)
- [tasks/3.20-fabijan/research/zou47-audit-0417.json](../../tasks/3.20-fabijan/research/zou47-audit-0417.json)
- [tasks/3.20-fabijan/research/zou47-audit-0444.json](../../tasks/3.20-fabijan/research/zou47-audit-0444.json)
- [tasks/3.20-fabijan/research/zou47-audit-0508.json](../../tasks/3.20-fabijan/research/zou47-audit-0508.json)
- [tasks/3.20-fabijan/research/zou47-audit-0526.json](../../tasks/3.20-fabijan/research/zou47-audit-0526.json)
- [tasks/3.20-fabijan/research/zou47-audit-0604.json](../../tasks/3.20-fabijan/research/zou47-audit-0604.json)
- [tasks/3.20-fabijan/research/zou47-audit-0624.json](../../tasks/3.20-fabijan/research/zou47-audit-0624.json)
- [tasks/3.20-fabijan/research/zou47-audit-0646.json](../../tasks/3.20-fabijan/research/zou47-audit-0646.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 05 | [Blocked or inconclusive](../../archive/swarm/karla-reports/reviews/05.md) | [Lessons](../../archive/swarm/karla-reports/lessons/05.md) · [Transfers](../../archive/swarm/karla-reports/transfers/05.md) · [Skills](../../archive/swarm/karla-reports/skills/05.md) |
| 24 | [Negative](../../archive/swarm/karla-reports/reviews/24.md) | [Lessons](../../archive/swarm/karla-reports/lessons/24.md) · [Transfers](../../archive/swarm/karla-reports/transfers/24.md) · [Skills](../../archive/swarm/karla-reports/skills/24.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 3 | [Experiment](../../tasks/3.20-fabijan/research/experiments/3.20-r3.md) | [Ideas](../../tasks/3.20-fabijan/research/ideas/3.20-r3.md) · [Methods](../../tasks/3.20-fabijan/research/methods/3.20-r3.md) · [Papers](../../tasks/3.20-fabijan/research/papers/3.20-r3.md) · [Plans](../../tasks/3.20-fabijan/research/plans/3.20-r3.md) |
| 2 | [Experiment](../../tasks/3.20-fabijan/research/experiments/3.20-r2.md) | [Ideas](../../tasks/3.20-fabijan/research/ideas/3.20-r2.md) · [Methods](../../tasks/3.20-fabijan/research/methods/3.20-r2.md) · [Papers](../../tasks/3.20-fabijan/research/papers/3.20-r2.md) · [Plans](../../tasks/3.20-fabijan/research/plans/3.20-r2.md) |
| 1 | [Experiment](../../tasks/3.20-fabijan/research/experiments/3.20.md) | [Ideas](../../tasks/3.20-fabijan/research/ideas/3.20.md) · [Methods](../../tasks/3.20-fabijan/research/methods/3.20.md) · [Papers](../../tasks/3.20-fabijan/research/papers/3.20.md) · [Plans](../../tasks/3.20-fabijan/research/plans/3.20.md) |

[Recovery · 3.20-2.md](../../tasks/3.20-fabijan/research/recovery/3.20-2.md)

[Recovery · 3.20-3.md](../../tasks/3.20-fabijan/research/recovery/3.20-3.md)

## Candidate methods, including untested ideas

[m-S6-01 · 41](../../archive/swarm/methods.jsonl#L41) · [m-S6-02 · 42](../../archive/swarm/methods.jsonl#L42) · [m-S6-03 · 43](../../archive/swarm/methods.jsonl#L43) · [m-S6-07 · 47](../../archive/swarm/methods.jsonl#L47) · [m-S6-20 · 60](../../archive/swarm/methods.jsonl#L60) · [m-P7L-03 · 112](../../archive/swarm/methods.jsonl#L112) · [m-P7L-04 · 113](../../archive/swarm/methods.jsonl#L113) · [m-P7L-05 · 114](../../archive/swarm/methods.jsonl#L114) · [m-P7L-10 · 119](../../archive/swarm/methods.jsonl#L119)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
