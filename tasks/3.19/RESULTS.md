# 3.19 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Frane’s rule accepted 10/12. Error 1.68 percentage points, zero wrong accepts, 3.91M cost per region.

Always low scored 2.40 points with one wrong accept. Always high scored 1.62 at 10.91M cost and full coverage. Models excluded the test specimen, but the decision rule was chosen after seeing errors. One region drives much of the benefit.

Last review [02](../../swarm/karla-reports/reviews/02.md) · blocked or inconclusive.

## Sources for this handover

[dl4em code](../../dl4em) · [Baseline](../../dl4em/BASELINE.md) · [Frane’s stop319](../../agents-f1/stop319)

- [dl4em/BASELINE.md](../../dl4em/BASELINE.md)
- [agents-f1/stop319/README.md](../../agents-f1/stop319/README.md)
- [agents-f1/stop319/policy.py](../../agents-f1/stop319/policy.py)
- [agents-f1/stop319/policy.json](../../agents-f1/stop319/policy.json)
- [agents-f1/stop319/roi_results.csv](../../agents-f1/stop319/roi_results.csv)
- [swarm/results.jsonl](../../swarm/results.jsonl)
- [swarm/karla-reports/experiments/3.19-r2.md](../../swarm/karla-reports/experiments/3.19-r2.md)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 02 | [Blocked or inconclusive](../../swarm/karla-reports/reviews/02.md) | [Lessons](../../swarm/karla-reports/lessons/02.md) · [Transfers](../../swarm/karla-reports/transfers/02.md) · [Skills](../../swarm/karla-reports/skills/02.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 2 | [Experiment](../../swarm/karla-reports/experiments/3.19-r2.md) | [Ideas](../../swarm/karla-reports/ideas/3.19-r2.md) · [Methods](../../swarm/karla-reports/methods/3.19-r2.md) · [Papers](../../swarm/karla-reports/papers/3.19-r2.md) · [Plans](../../swarm/karla-reports/plans/3.19-r2.md) |
| 1 | [Experiment](../../swarm/karla-reports/experiments/3.19.md) | [Ideas](../../swarm/karla-reports/ideas/3.19.md) · [Methods](../../swarm/karla-reports/methods/3.19.md) · [Papers](../../swarm/karla-reports/papers/3.19.md) · [Plans](../../swarm/karla-reports/plans/3.19.md) |

[Recovery · 3.19-2.md](../../swarm/karla-reports/recovery/3.19-2.md)

## Original result rows

[ens4_always_low · 121](../../swarm/results.jsonl#L121) · [ens4_always_high · 122](../../swarm/results.jsonl#L122) · [ens4_sequential_gate · 123](../../swarm/results.jsonl#L123)

## Candidate methods, including untested ideas

[m-S6-01 · 41](../../swarm/methods.jsonl#L41) · [m-S6-02 · 42](../../swarm/methods.jsonl#L42) · [m-S6-03 · 43](../../swarm/methods.jsonl#L43) · [m-S6-04 · 44](../../swarm/methods.jsonl#L44) · [m-S6-05 · 45](../../swarm/methods.jsonl#L45) · [m-S6-06 · 46](../../swarm/methods.jsonl#L46) · [m-S6-07 · 47](../../swarm/methods.jsonl#L47) · [m-S6-20 · 60](../../swarm/methods.jsonl#L60) · [m-S4-02 · 62](../../swarm/methods.jsonl#L62) · [m-S4-12 · 72](../../swarm/methods.jsonl#L72) · [m-P7L-01 · 110](../../swarm/methods.jsonl#L110) · [m-P7L-02 · 111](../../swarm/methods.jsonl#L111) · [m-P7L-03 · 112](../../swarm/methods.jsonl#L112) · [m-P7L-04 · 113](../../swarm/methods.jsonl#L113) · [m-P7L-05 · 114](../../swarm/methods.jsonl#L114) · [m-P7L-06 · 115](../../swarm/methods.jsonl#L115) · [m-P7L-07 · 116](../../swarm/methods.jsonl#L116) · [m-P7L-08 · 117](../../swarm/methods.jsonl#L117) · [m-P7L-09 · 118](../../swarm/methods.jsonl#L118) · [m-P1L-02 · 162](../../swarm/methods.jsonl#L162)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
