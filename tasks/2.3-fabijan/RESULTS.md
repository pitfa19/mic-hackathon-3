# 2.3 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Weighted near hits rose from 110/120 to 114/120 on 60 public cases. Hard exact hits fell 15 → 13.

Profiled correlation gained two medium hits. Hard near hits stayed at 18/20. Only four near-hit decisions changed and the paired test gave p = 0.625. The result is sensitive to the development sample. Independent local replay (synthetic diagnostic). An extra exact match left weighted error unchanged at 8.333%. Independent synthetic check. Joint fitting cut weighted misses from 26 to 17 of 72 but lost the exact match for hard case 14. The guard failed. Independent synthetic check. Alignment reduced weighted offset misses from 41 to 28 of 72 on replay. Earlier exact-match regressions still block adoption. On precomputed spectra with simulated offsets, the veto tied alignment at 54 weighted misses out of 192 and lost five exact matches without recovering any. Independent replay on precomputed spectra. Shared shift and alignment both recovered 43 of 96 exact codes. Weighted offset misses rose from 66 to 68 of 144. Only 59_2_high changed near-match status. On exposed spectra, alternate columns tied alignment at 73 weighted misses and lost one hard exact match against scale. On exposed development spectra, reserved-column fitting reduced exact matches from 41 to 21 of 96. Weighted offset misses rose from 66 to 79 of 144. On exposed spectra, review 123 cut weighted offset misses from 44 to 40 versus alignment. Four exact matches were lost against scale, vetoing the earlier pass.

Last review [25](../../archive/swarm/karla-reports/reviews/25.md) · local gain. Credit applies only to the replayed comparison.

## Sources for this handover

[Baseline](../../tasks/2.3-fabijan/baseline) · [Solutions](../../tasks/2.3-fabijan/solutions) · [Data](../../tasks/2.3-fabijan/data) · [Research](../../tasks/2.3-fabijan/research) · [llm-ml notes](../../shared/llm-ml/BASELINE.md)

- [shared/llm-ml/BASELINE.md](../../shared/llm-ml/BASELINE.md)
- [tasks/2.3-fabijan/baseline/t23_run_baseline.py](../../tasks/2.3-fabijan/baseline/t23_run_baseline.py)
- [tasks/2.3-fabijan/research/recovery/2.3-2.md](../../tasks/2.3-fabijan/research/recovery/2.3-2.md)
- [archive/swarm/karla-reports/reviews/25.md](../../archive/swarm/karla-reports/reviews/25.md)
- [tasks/2.3-fabijan/research/experiments/2.3-r4.md](../../tasks/2.3-fabijan/research/experiments/2.3-r4.md)
- [tasks/2.3-fabijan/research/zou47-audit-0235.json](../../tasks/2.3-fabijan/research/zou47-audit-0235.json)
- [tasks/2.3-fabijan/research/zou47-audit-0257.json](../../tasks/2.3-fabijan/research/zou47-audit-0257.json)
- [tasks/2.3-fabijan/research/zou47-audit-0328.json](../../tasks/2.3-fabijan/research/zou47-audit-0328.json)
- [tasks/2.3-fabijan/research/zou47-audit-0401.json](../../tasks/2.3-fabijan/research/zou47-audit-0401.json)
- [tasks/2.3-fabijan/research/zou47-audit-0435.json](../../tasks/2.3-fabijan/research/zou47-audit-0435.json)
- [tasks/2.3-fabijan/research/zou47-audit-0517.json](../../tasks/2.3-fabijan/research/zou47-audit-0517.json)
- [tasks/2.3-fabijan/research/zou47-audit-0604.json](../../tasks/2.3-fabijan/research/zou47-audit-0604.json)
- [tasks/2.3-fabijan/research/zou47-audit-0652.json](../../tasks/2.3-fabijan/research/zou47-audit-0652.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 02 | [Blocked or inconclusive](../../archive/swarm/karla-reports/reviews/02.md) | [Lessons](../../archive/swarm/karla-reports/lessons/02.md) · [Transfers](../../archive/swarm/karla-reports/transfers/02.md) · [Skills](../../archive/swarm/karla-reports/skills/02.md) |
| 25 | [Local gain](../../archive/swarm/karla-reports/reviews/25.md) | [Lessons](../../archive/swarm/karla-reports/lessons/25.md) · [Transfers](../../archive/swarm/karla-reports/transfers/25.md) · [Skills](../../archive/swarm/karla-reports/skills/25.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 4 | [Experiment](../../tasks/2.3-fabijan/research/experiments/2.3-r4.md) | [Ideas](../../tasks/2.3-fabijan/research/ideas/2.3-r4.md) · [Methods](../../tasks/2.3-fabijan/research/methods/2.3-r4.md) · [Papers](../../tasks/2.3-fabijan/research/papers/2.3-r4.md) · [Plans](../../tasks/2.3-fabijan/research/plans/2.3-r4.md) |
| 3 | [Experiment](../../tasks/2.3-fabijan/research/experiments/2.3-r3.md) | [Ideas](../../tasks/2.3-fabijan/research/ideas/2.3-r3.md) · [Methods](../../tasks/2.3-fabijan/research/methods/2.3-r3.md) · [Papers](../../tasks/2.3-fabijan/research/papers/2.3-r3.md) · [Plans](../../tasks/2.3-fabijan/research/plans/2.3-r3.md) |
| 2 | [Experiment](../../tasks/2.3-fabijan/research/experiments/2.3-r2.md) | [Ideas](../../tasks/2.3-fabijan/research/ideas/2.3-r2.md) · [Methods](../../tasks/2.3-fabijan/research/methods/2.3-r2.md) · [Papers](../../tasks/2.3-fabijan/research/papers/2.3-r2.md) · [Plans](../../tasks/2.3-fabijan/research/plans/2.3-r2.md) |
| 1 | [Experiment](../../tasks/2.3-fabijan/research/experiments/2.3.md) | [Ideas](../../tasks/2.3-fabijan/research/ideas/2.3.md) · [Methods](../../tasks/2.3-fabijan/research/methods/2.3.md) · [Papers](../../tasks/2.3-fabijan/research/papers/2.3.md) · [Plans](../../tasks/2.3-fabijan/research/plans/2.3.md) |

[Recovery · 2.3-2.md](../../tasks/2.3-fabijan/research/recovery/2.3-2.md)

[Recovery · 2.3-3.md](../../tasks/2.3-fabijan/research/recovery/2.3-3.md)

## Original result rows

[m-S5-00 · 5](../../archive/swarm/results.jsonl#L5)

## Candidate methods, including untested ideas

[m-S5-00 · 96](../../archive/swarm/methods.jsonl#L96) · [m-S5-01 · 97](../../archive/swarm/methods.jsonl#L97) · [m-S5-02 · 98](../../archive/swarm/methods.jsonl#L98) · [m-S5-03 · 99](../../archive/swarm/methods.jsonl#L99) · [m-S5-13 · 109](../../archive/swarm/methods.jsonl#L109)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
