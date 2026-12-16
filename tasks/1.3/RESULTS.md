# 1.3 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Chronological GPT choices, 57/210 → 81/210 correct (27.1% → 38.6%).

Adding patch descriptors and distances to prior visits cut mean log loss from 2.196 to 1.979. All three GPT traces improved over baseline, but the additional distance benefit depends on one trace. Random folds leak future history.

Last review [10](../../swarm/karla-reports/reviews/10.md) · local gain. Credit applies only to the replayed comparison.

## Sources for this handover

[llm-ml code](../../llm-ml) · [Baseline](../../llm-ml/BASELINE.md) · [Lovro’s 1.3](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/1.3)

- [llm-ml/BASELINE.md](../../llm-ml/BASELINE.md)
- [llm-ml/t13/llm_decision_making.ipynb](../../llm-ml/t13/llm_decision_making.ipynb)
- [llm-ml/t13_baseline.py](../../llm-ml/t13_baseline.py)
- [swarm/karla-reports/reviews/10.md](../../swarm/karla-reports/reviews/10.md)
- [swarm/karla-reports/experiments/1.3-r3.md](../../swarm/karla-reports/experiments/1.3-r3.md)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 10 | [Local gain](../../swarm/karla-reports/reviews/10.md) | [Lessons](../../swarm/karla-reports/lessons/10.md) · [Transfers](../../swarm/karla-reports/transfers/10.md) · [Skills](../../swarm/karla-reports/skills/10.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 3 | [Experiment](../../swarm/karla-reports/experiments/1.3-r3.md) | [Ideas](../../swarm/karla-reports/ideas/1.3-r3.md) · [Methods](../../swarm/karla-reports/methods/1.3-r3.md) · [Papers](../../swarm/karla-reports/papers/1.3-r3.md) · [Plans](../../swarm/karla-reports/plans/1.3-r3.md) |
| 2 | [Experiment](../../swarm/karla-reports/experiments/1.3-r2.md) | [Ideas](../../swarm/karla-reports/ideas/1.3-r2.md) · [Methods](../../swarm/karla-reports/methods/1.3-r2.md) · [Papers](../../swarm/karla-reports/papers/1.3-r2.md) · [Plans](../../swarm/karla-reports/plans/1.3-r2.md) |
| 1 | [Experiment](../../swarm/karla-reports/experiments/1.3.md) | [Ideas](../../swarm/karla-reports/ideas/1.3.md) · [Methods](../../swarm/karla-reports/methods/1.3.md) · [Papers](../../swarm/karla-reports/papers/1.3.md) · [Plans](../../swarm/karla-reports/plans/1.3.md) |

[Recovery · 1.3-2.md](../../swarm/karla-reports/recovery/1.3-2.md)

## Candidate methods, including untested ideas

[m-S4-01 · 61](../../swarm/methods.jsonl#L61) · [m-S4-02 · 62](../../swarm/methods.jsonl#L62) · [m-S4-03 · 63](../../swarm/methods.jsonl#L63) · [m-S4-04 · 64](../../swarm/methods.jsonl#L64) · [m-S4-05 · 65](../../swarm/methods.jsonl#L65) · [m-S4-06 · 66](../../swarm/methods.jsonl#L66) · [m-S4-07 · 67](../../swarm/methods.jsonl#L67) · [m-S4-08 · 68](../../swarm/methods.jsonl#L68) · [m-S4-09 · 69](../../swarm/methods.jsonl#L69) · [m-S4-10 · 70](../../swarm/methods.jsonl#L70) · [m-S4-11 · 71](../../swarm/methods.jsonl#L71) · [m-S4-12 · 72](../../swarm/methods.jsonl#L72) · [m-S4-13 · 73](../../swarm/methods.jsonl#L73) · [m-P6L-01 · 170](../../swarm/methods.jsonl#L170) · [m-P6L-02 · 171](../../swarm/methods.jsonl#L171) · [m-P6L-03 · 172](../../swarm/methods.jsonl#L172) · [m-P6L-04 · 173](../../swarm/methods.jsonl#L173) · [m-P6L-05 · 174](../../swarm/methods.jsonl#L174) · [m-P6L-06 · 175](../../swarm/methods.jsonl#L175) · [m-P6L-07 · 176](../../swarm/methods.jsonl#L176) · [m-P6L-08 · 177](../../swarm/methods.jsonl#L177) · [m-P6L-09 · 178](../../swarm/methods.jsonl#L178) · [m-P6L-10 · 179](../../swarm/methods.jsonl#L179)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
