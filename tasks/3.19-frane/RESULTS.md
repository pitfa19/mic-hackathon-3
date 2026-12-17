# 3.19 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Frane’s rule accepted 10/12. Error 1.68 percentage points, zero wrong accepts, 3.91M cost per region.

Always low scored 2.40 points with one wrong accept. Always high scored 1.62 at 10.91M cost and full coverage. Models excluded the test specimen, but the decision rule was chosen after seeing errors. One region drives much of the benefit. On 240 synthetic specimens, wrong acceptance fell from 27.29% to 26.25% at equal cost and coverage. The earlier panel was inconclusive and shared bias worsened. Retain the control. Synthetic covariance correction tied the simpler estimator at 3,622 wrong accepts in 6,400. Separately, independent reconstruction matched all 96 exposed region estimates. At full coverage on 12 regions the low BSE hard estimate had 2.397 percentage points of error with one wrong stop. The two-view blend reached 2.333 with two wrong stops at double acquisition cost. Keep low BSE. Independent synthetic check. Switching based on disagreement added 435 wrong accepts against always applying correction. This experiment uses generated specimens. Independent synthetic check. Always correcting reduced wrong accepts to 3,217 of 6,400 but increased absolute error under persistent offsets. Independent synthetic check. Capping raised wrong accepts from 2,901 to 3,238 of 6,400 compared with always correcting. The increase was 50 for persistent offsets and 287 for partial offsets. Shared draws left 200 independent blocks. Independent synthetic check. At matched cost and full coverage, using the exact simulated level and offset distributions reduced wrong accepts from 3,187 to 1,842 of 6,400. The reduction was 21.02 percentage points with a paired 95% interval of 17.25 to 24.84 across 200 blocks. The required distribution limits are unavailable from a single observation. Transfer remains unverified. Independent synthetic replay. At full coverage and equal cost, the level estimator made 2,486 wrong accepts in 6,400 cases against 3,250 with constant correction. Broader assumptions lowered mean absolute error from 5.617 to 5.065 points but increased wrong accepts to 2,641. On 6,400 synthetic regions, widening bounds prevented 253 errors under partial retention and added 254 under persistent bias. Wrong accepts rose from 2,431 to 2,432 at equal cost and coverage. Switching cut synthetic wrong accepts from 2,249 to 2,216/6,400. Partial bias saw 63 recoveries and 18 new errors. Persistent bias added 12 errors and recovered none. Willow avoided 131 errors overall but added 53 net persistent errors. The paired interval includes zero.

Last review [02](../../archive/swarm/karla-reports/reviews/02.md) · blocked or inconclusive.

## Sources for this handover

[Solutions](../../tasks/3.19-frane/solutions) · [Research](../../tasks/3.19-frane/research) · [Frane](../../tasks/3.19-frane/solutions/frane) · [dl4em notes](../../shared/dl4em/BASELINE.md)

- [shared/dl4em/BASELINE.md](../../shared/dl4em/BASELINE.md)
- [tasks/3.19-frane/solutions/frane/README.md](../../tasks/3.19-frane/solutions/frane/README.md)
- [tasks/3.19-frane/solutions/frane/policy.py](../../tasks/3.19-frane/solutions/frane/policy.py)
- [tasks/3.19-frane/solutions/frane/policy.json](../../tasks/3.19-frane/solutions/frane/policy.json)
- [tasks/3.19-frane/solutions/frane/roi_results.csv](../../tasks/3.19-frane/solutions/frane/roi_results.csv)
- [archive/swarm/results.jsonl](../../archive/swarm/results.jsonl)
- [tasks/3.19-frane/research/experiments/3.19-r2.md](../../tasks/3.19-frane/research/experiments/3.19-r2.md)
- [tasks/3.19-frane/research/zou47-audit-0200.json](../../tasks/3.19-frane/research/zou47-audit-0200.json)
- [tasks/3.19-frane/research/zou47-audit-0224.json](../../tasks/3.19-frane/research/zou47-audit-0224.json)
- [tasks/3.19-frane/research/zou47-audit-0244.json](../../tasks/3.19-frane/research/zou47-audit-0244.json)
- [tasks/3.19-frane/research/zou47-audit-0304.json](../../tasks/3.19-frane/research/zou47-audit-0304.json)
- [tasks/3.19-frane/research/zou47-audit-0322.json](../../tasks/3.19-frane/research/zou47-audit-0322.json)
- [tasks/3.19-frane/research/zou47-audit-0346.json](../../tasks/3.19-frane/research/zou47-audit-0346.json)
- [tasks/3.19-frane/research/zou47-audit-0424.json](../../tasks/3.19-frane/research/zou47-audit-0424.json)
- [tasks/3.19-frane/research/zou47-audit-0510.json](../../tasks/3.19-frane/research/zou47-audit-0510.json)
- [tasks/3.19-frane/research/zou47-audit-0608.json](../../tasks/3.19-frane/research/zou47-audit-0608.json)
- [tasks/3.19-frane/research/zou47-audit-0658.json](../../tasks/3.19-frane/research/zou47-audit-0658.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 02 | [Blocked or inconclusive](../../archive/swarm/karla-reports/reviews/02.md) | [Lessons](../../archive/swarm/karla-reports/lessons/02.md) · [Transfers](../../archive/swarm/karla-reports/transfers/02.md) · [Skills](../../archive/swarm/karla-reports/skills/02.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 2 | [Experiment](../../tasks/3.19-frane/research/experiments/3.19-r2.md) | [Ideas](../../tasks/3.19-frane/research/ideas/3.19-r2.md) · [Methods](../../tasks/3.19-frane/research/methods/3.19-r2.md) · [Papers](../../tasks/3.19-frane/research/papers/3.19-r2.md) · [Plans](../../tasks/3.19-frane/research/plans/3.19-r2.md) |
| 1 | [Experiment](../../tasks/3.19-frane/research/experiments/3.19.md) | [Ideas](../../tasks/3.19-frane/research/ideas/3.19.md) · [Methods](../../tasks/3.19-frane/research/methods/3.19.md) · [Papers](../../tasks/3.19-frane/research/papers/3.19.md) · [Plans](../../tasks/3.19-frane/research/plans/3.19.md) |

[Recovery · 3.19-2.md](../../tasks/3.19-frane/research/recovery/3.19-2.md)

## Original result rows

[ens4_always_low · 121](../../archive/swarm/results.jsonl#L121) · [ens4_always_high · 122](../../archive/swarm/results.jsonl#L122) · [ens4_sequential_gate · 123](../../archive/swarm/results.jsonl#L123)

## Candidate methods, including untested ideas

[m-S6-01 · 41](../../archive/swarm/methods.jsonl#L41) · [m-S6-02 · 42](../../archive/swarm/methods.jsonl#L42) · [m-S6-03 · 43](../../archive/swarm/methods.jsonl#L43) · [m-S6-04 · 44](../../archive/swarm/methods.jsonl#L44) · [m-S6-05 · 45](../../archive/swarm/methods.jsonl#L45) · [m-S6-06 · 46](../../archive/swarm/methods.jsonl#L46) · [m-S6-07 · 47](../../archive/swarm/methods.jsonl#L47) · [m-S6-20 · 60](../../archive/swarm/methods.jsonl#L60) · [m-S4-02 · 62](../../archive/swarm/methods.jsonl#L62) · [m-S4-12 · 72](../../archive/swarm/methods.jsonl#L72) · [m-P7L-01 · 110](../../archive/swarm/methods.jsonl#L110) · [m-P7L-02 · 111](../../archive/swarm/methods.jsonl#L111) · [m-P7L-03 · 112](../../archive/swarm/methods.jsonl#L112) · [m-P7L-04 · 113](../../archive/swarm/methods.jsonl#L113) · [m-P7L-05 · 114](../../archive/swarm/methods.jsonl#L114) · [m-P7L-06 · 115](../../archive/swarm/methods.jsonl#L115) · [m-P7L-07 · 116](../../archive/swarm/methods.jsonl#L116) · [m-P7L-08 · 117](../../archive/swarm/methods.jsonl#L117) · [m-P7L-09 · 118](../../archive/swarm/methods.jsonl#L118) · [m-P1L-02 · 162](../../archive/swarm/methods.jsonl#L162)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
