# 3.18 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Lovro’s fenced hexagon 176/200 vs graph planner 166/200 and greedy 136/200 on paired simulations

Lovro reports 190/200 trimer and 189/200 hexagon completions. His planner learns a rejection rate and ignores the reward, so clarify how it satisfies the reinforcement learning requirement. A separate local exposure policy trailed the planner 41/48 to 43/48.

Last review [20](../../swarm/karla-reports/reviews/20.md) · negative.

## Sources for this handover

[gyms-data code](../../gyms-data) · [Baseline](../../gyms-data/BASELINE.md) · [Lovro’s t3.18](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/t3.18)

- [gyms-data/BASELINE.md](../../gyms-data/BASELINE.md)
- [gyms-data/p8_atom.py](../../gyms-data/p8_atom.py)
- [swarm/results.jsonl](../../swarm/results.jsonl)
- [swarm/karla-reports/experiments/3.18-r2.md](../../swarm/karla-reports/experiments/3.18-r2.md)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 20 | [Negative](../../swarm/karla-reports/reviews/20.md) | [Lessons](../../swarm/karla-reports/lessons/20.md) · [Transfers](../../swarm/karla-reports/transfers/20.md) · [Skills](../../swarm/karla-reports/skills/20.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 2 | [Experiment](../../swarm/karla-reports/experiments/3.18-r2.md) | [Ideas](../../swarm/karla-reports/ideas/3.18-r2.md) · [Methods](../../swarm/karla-reports/methods/3.18-r2.md) · [Papers](../../swarm/karla-reports/papers/3.18-r2.md) · [Plans](../../swarm/karla-reports/plans/3.18-r2.md) |
| 1 | [Experiment](../../swarm/karla-reports/experiments/3.18.md) | [Ideas](../../swarm/karla-reports/ideas/3.18.md) · [Methods](../../swarm/karla-reports/methods/3.18.md) · [Papers](../../swarm/karla-reports/papers/3.18.md) · [Plans](../../swarm/karla-reports/plans/3.18.md) |

[Recovery · 3.18-2.md](../../swarm/karla-reports/recovery/3.18-2.md)

## Original result rows

[baseline-shaped · 53](../../swarm/results.jsonl#L53) · [baseline-sparse · 54](../../swarm/results.jsonl#L54) · [baseline-exposure · 55](../../swarm/results.jsonl#L55) · [baseline-random · 56](../../swarm/results.jsonl#L56) · [baseline-greedy · 57](../../swarm/results.jsonl#L57) · [baseline-dose_aware · 58](../../swarm/results.jsonl#L58) · [m-P8L-04 · 59](../../swarm/results.jsonl#L59) · [m-P8L-04 · 60](../../swarm/results.jsonl#L60)

## Candidate methods, including untested ideas

[m-P8L-04 · 150](../../swarm/methods.jsonl#L150) · [m-P8b-01 · 153](../../swarm/methods.jsonl#L153) · [m-P8b-02 · 154](../../swarm/methods.jsonl#L154) · [m-P8b-03 · 155](../../swarm/methods.jsonl#L155)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
