# 1.3 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Chronological GPT choices, 57/210 → 81/210 correct (27.1% → 38.6%).

Adding patch descriptors and distances to prior visits cut mean log loss from 2.196 to 1.979. All three GPT traces improved over baseline, but the additional distance benefit depends on one trace. Random folds leak future history. On 32 synthetic traces, shortening the history reduced error from 0.6406 to 0.6386. The paired interval included no gain. Keep the full history. On new synthetic traces the switch missed seven more choices out of 3,840 than decay. At 80% coverage both had 65.85% selective error. Keep decay. Independent synthetic check. Reset reduced error from 70.73% to 68.54% but worsened confidence calibration. Independent synthetic check. Calibration preserved all 3,840 top choices but raised confident errors from 32 to 60. Independent synthetic check. The written confidence ceiling was 0.695, but the code applied 0.70. Five replay predictions exceeded the written limit. At equal coverage, the capped method made 1,941 errors in 3,072 accepted predictions versus 1,939 for reset. Retain reset. Independent synthetic check. Reversal respected the 0.695 cap and preserved all 3,840 reset picks. Squared loss increased from 0.202440 to 0.203235 and accepted misses rose from 1,893 to 1,900. Independent synthetic replay. Removing the shock term preserved all 3,840 top choices and kept confidence within 0.695. Accepted misses fell from 1,961 to 1,948 of 3,072 against reset. Squared and logarithmic losses worsened. Synthetic replay preserved all 3,840 top choices. Zero retained 2,020 errors among 3,072 accepted predictions, four more than reset. Squared confidence loss also rose. Synthetic replay tied reset at 1,978 misses among 3,072 retained choices. History worsened both retained confidence losses, although full-panel log loss improved. Review 125 checked both saved panels. Slope preserved all 7,680 top choices but retained 13 more errors.

Last review [10](../../archive/swarm/karla-reports/reviews/10.md) · local gain. Credit applies only to the replayed comparison.

## Sources for this handover

[Baseline](../../tasks/1.3-lovro/baseline) · [Solutions](../../tasks/1.3-lovro/solutions) · [Research](../../tasks/1.3-lovro/research) · [Lovro](../../tasks/1.3-lovro/solutions/lovro) · [llm-ml notes](../../shared/llm-ml/BASELINE.md)

- [shared/llm-ml/BASELINE.md](../../shared/llm-ml/BASELINE.md)
- [tasks/1.3-lovro/baseline/t13/llm_decision_making.ipynb](../../tasks/1.3-lovro/baseline/t13/llm_decision_making.ipynb)
- [tasks/1.3-lovro/baseline/t13_baseline.py](../../tasks/1.3-lovro/baseline/t13_baseline.py)
- [archive/swarm/karla-reports/reviews/10.md](../../archive/swarm/karla-reports/reviews/10.md)
- [tasks/1.3-lovro/research/experiments/1.3-r3.md](../../tasks/1.3-lovro/research/experiments/1.3-r3.md)
- [tasks/1.3-lovro/research/zou47-audit-0200.json](../../tasks/1.3-lovro/research/zou47-audit-0200.json)
- [tasks/1.3-lovro/research/zou47-audit-0224.json](../../tasks/1.3-lovro/research/zou47-audit-0224.json)
- [tasks/1.3-lovro/research/zou47-audit-0244.json](../../tasks/1.3-lovro/research/zou47-audit-0244.json)
- [tasks/1.3-lovro/research/zou47-audit-0304.json](../../tasks/1.3-lovro/research/zou47-audit-0304.json)
- [tasks/1.3-lovro/research/zou47-audit-0322.json](../../tasks/1.3-lovro/research/zou47-audit-0322.json)
- [tasks/1.3-lovro/research/zou47-audit-0346.json](../../tasks/1.3-lovro/research/zou47-audit-0346.json)
- [tasks/1.3-lovro/research/zou47-audit-0424.json](../../tasks/1.3-lovro/research/zou47-audit-0424.json)
- [tasks/1.3-lovro/research/zou47-audit-0510.json](../../tasks/1.3-lovro/research/zou47-audit-0510.json)
- [tasks/1.3-lovro/research/zou47-audit-0608.json](../../tasks/1.3-lovro/research/zou47-audit-0608.json)
- [tasks/1.3-lovro/research/zou47-audit-0658.json](../../tasks/1.3-lovro/research/zou47-audit-0658.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 10 | [Local gain](../../archive/swarm/karla-reports/reviews/10.md) | [Lessons](../../archive/swarm/karla-reports/lessons/10.md) · [Transfers](../../archive/swarm/karla-reports/transfers/10.md) · [Skills](../../archive/swarm/karla-reports/skills/10.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 3 | [Experiment](../../tasks/1.3-lovro/research/experiments/1.3-r3.md) | [Ideas](../../tasks/1.3-lovro/research/ideas/1.3-r3.md) · [Methods](../../tasks/1.3-lovro/research/methods/1.3-r3.md) · [Papers](../../tasks/1.3-lovro/research/papers/1.3-r3.md) · [Plans](../../tasks/1.3-lovro/research/plans/1.3-r3.md) |
| 2 | [Experiment](../../tasks/1.3-lovro/research/experiments/1.3-r2.md) | [Ideas](../../tasks/1.3-lovro/research/ideas/1.3-r2.md) · [Methods](../../tasks/1.3-lovro/research/methods/1.3-r2.md) · [Papers](../../tasks/1.3-lovro/research/papers/1.3-r2.md) · [Plans](../../tasks/1.3-lovro/research/plans/1.3-r2.md) |
| 1 | [Experiment](../../tasks/1.3-lovro/research/experiments/1.3.md) | [Ideas](../../tasks/1.3-lovro/research/ideas/1.3.md) · [Methods](../../tasks/1.3-lovro/research/methods/1.3.md) · [Papers](../../tasks/1.3-lovro/research/papers/1.3.md) · [Plans](../../tasks/1.3-lovro/research/plans/1.3.md) |

[Recovery · 1.3-2.md](../../tasks/1.3-lovro/research/recovery/1.3-2.md)

## Candidate methods, including untested ideas

[m-S4-01 · 61](../../archive/swarm/methods.jsonl#L61) · [m-S4-02 · 62](../../archive/swarm/methods.jsonl#L62) · [m-S4-03 · 63](../../archive/swarm/methods.jsonl#L63) · [m-S4-04 · 64](../../archive/swarm/methods.jsonl#L64) · [m-S4-05 · 65](../../archive/swarm/methods.jsonl#L65) · [m-S4-06 · 66](../../archive/swarm/methods.jsonl#L66) · [m-S4-07 · 67](../../archive/swarm/methods.jsonl#L67) · [m-S4-08 · 68](../../archive/swarm/methods.jsonl#L68) · [m-S4-09 · 69](../../archive/swarm/methods.jsonl#L69) · [m-S4-10 · 70](../../archive/swarm/methods.jsonl#L70) · [m-S4-11 · 71](../../archive/swarm/methods.jsonl#L71) · [m-S4-12 · 72](../../archive/swarm/methods.jsonl#L72) · [m-S4-13 · 73](../../archive/swarm/methods.jsonl#L73) · [m-P6L-01 · 170](../../archive/swarm/methods.jsonl#L170) · [m-P6L-02 · 171](../../archive/swarm/methods.jsonl#L171) · [m-P6L-03 · 172](../../archive/swarm/methods.jsonl#L172) · [m-P6L-04 · 173](../../archive/swarm/methods.jsonl#L173) · [m-P6L-05 · 174](../../archive/swarm/methods.jsonl#L174) · [m-P6L-06 · 175](../../archive/swarm/methods.jsonl#L175) · [m-P6L-07 · 176](../../archive/swarm/methods.jsonl#L176) · [m-P6L-08 · 177](../../archive/swarm/methods.jsonl#L177) · [m-P6L-09 · 178](../../archive/swarm/methods.jsonl#L178) · [m-P6L-10 · 179](../../archive/swarm/methods.jsonl#L179)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
