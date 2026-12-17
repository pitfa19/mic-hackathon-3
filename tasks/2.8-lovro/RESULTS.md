# 2.8 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Historical lattice error 0.165 → 0.094 Å. Only 104/352 structures passed the 0.1 Å position check.

Formula-constrained retrieval improved lattice length but averaged 0.487 Å position error on 345 comparable structures. A learned ranker gained one position pass. Earlier exposure prevents a fresh validation claim. On 296 training-only queries in 185 formula groups, position failure fell from 76.35% to 65.20%. The targeted Fourier ranker alone reached 65.54%. Splitting lattice estimation mainly reduced lattice error, from 0.0978 to 0.0638 angstrom. The split excluded shared formulas. Independent local replay (training split only). Position failures fell from 185 to 173 with uncertain gain. The absolute position tolerance differs from structure matching with distance normalized by volume per atom to the one-third power. Training-only audit. Among 258 previously exposed training queries, 99 had no shortlisted structure below the 0.1 Å position threshold. All 187 nonmatches among 3,063 proposals counted as failures. This limits the current shortlist only. Training-library diagnostic. On 204 previously exposed training queries, geometry diversity left 85 failures versus 89 for set12. The paired interval reached zero. Each method had 71 species nonmatches among 2,371 options. No independent test-set claim. On 98 previously exposed training queries in 55 element sets, 50 template shortlists had no passing structure versus 52 for diversity and 54 for set12. The paired interval against diversity reached zero. All gains came on clean images. Independent synthetic replay. Protecting template choices failed 40 of 144 synthetic lists versus 39 for diversity and 43 for templates. Diversity supplied 385 passing options versus 148 for protection. The intervals include a tie. All real training groups had prior exposure. Independent synthetic replay. Passing proposals rose from 343 to 369 while coverage fell from 109 to 94 of 144 queries. Support lost 16 queries and gained one. All methods passed 56 first choices. Synthetic replay. Reserved and diverse lists covered 108 of 144 queries each. First choices were identical, with 57 passes. Ordered synthetic replay confirmed 137 swaps. Coverage fell from 106 to 105 of 144. All five methods kept the same 45 correct first choices.

Last review [09](../../archive/swarm/karla-reports/reviews/09.md) · blocked or inconclusive.

## Sources for this handover

[Baseline](../../tasks/2.8-lovro/baseline) · [Solutions](../../tasks/2.8-lovro/solutions) · [Data](../../tasks/2.8-lovro/data) · [Research](../../tasks/2.8-lovro/research) · [gyms-data notes](../../shared/gyms-data/BASELINE.md)

- [shared/gyms-data/BASELINE.md](../../shared/gyms-data/BASELINE.md)
- [shared/gyms-data/RESULTS.md](../../shared/gyms-data/RESULTS.md)
- [tasks/2.8-lovro/research/experiments/2.8-r2.md](../../tasks/2.8-lovro/research/experiments/2.8-r2.md)
- [archive/swarm/DEFERRED.md](../../archive/swarm/DEFERRED.md)
- [tools/public_inputs.json](../../tools/public_inputs.json)
- [tools/verify_input.py](../../tools/verify_input.py)
- [tasks/2.8-lovro/research/zou47-audit-0200.json](../../tasks/2.8-lovro/research/zou47-audit-0200.json)
- [tasks/2.8-lovro/research/zou47-audit-0235.json](../../tasks/2.8-lovro/research/zou47-audit-0235.json)
- [tasks/2.8-lovro/research/zou47-audit-0251.json](../../tasks/2.8-lovro/research/zou47-audit-0251.json)
- [tasks/2.8-lovro/research/zou47-audit-0316.json](../../tasks/2.8-lovro/research/zou47-audit-0316.json)
- [tasks/2.8-lovro/research/zou47-audit-0346.json](../../tasks/2.8-lovro/research/zou47-audit-0346.json)
- [tasks/2.8-lovro/research/zou47-audit-0417.json](../../tasks/2.8-lovro/research/zou47-audit-0417.json)
- [tasks/2.8-lovro/research/zou47-audit-0454.json](../../tasks/2.8-lovro/research/zou47-audit-0454.json)
- [tasks/2.8-lovro/research/zou47-audit-0539.json](../../tasks/2.8-lovro/research/zou47-audit-0539.json)
- [tasks/2.8-lovro/research/zou47-audit-0641.json](../../tasks/2.8-lovro/research/zou47-audit-0641.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 09 | [Blocked or inconclusive](../../archive/swarm/karla-reports/reviews/09.md) | [Lessons](../../archive/swarm/karla-reports/lessons/09.md) · [Transfers](../../archive/swarm/karla-reports/transfers/09.md) · [Skills](../../archive/swarm/karla-reports/skills/09.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 2 | [Experiment](../../tasks/2.8-lovro/research/experiments/2.8-r2.md) | [Plans](../../tasks/2.8-lovro/research/plans/2.8-r2.md) |
| 1 | [Experiment](../../tasks/2.8-lovro/research/experiments/2.8.md) | [Ideas](../../tasks/2.8-lovro/research/ideas/2.8.md) · [Methods](../../tasks/2.8-lovro/research/methods/2.8.md) · [Papers](../../tasks/2.8-lovro/research/papers/2.8.md) · [Plans](../../tasks/2.8-lovro/research/plans/2.8.md) |

[Recovery · 2.8-2.md](../../tasks/2.8-lovro/research/recovery/2.8-2.md)

## Original result rows

[baseline-mean · 65](../../archive/swarm/results.jsonl#L65) · [baseline-median · 66](../../archive/swarm/results.jsonl#L66) · [baseline-element · 67](../../archive/swarm/results.jsonl#L67) · [baseline-pixel1 · 68](../../archive/swarm/results.jsonl#L68) · [baseline-pixel5 · 69](../../archive/swarm/results.jsonl#L69) · [baseline-fft1 · 70](../../archive/swarm/results.jsonl#L70) · [m-P8L-06 · 76](../../archive/swarm/results.jsonl#L76) · [baseline-fft1 · 86](../../archive/swarm/results.jsonl#L86) · [baseline-fft1 · 87](../../archive/swarm/results.jsonl#L87) · [m-P8L-06 · 88](../../archive/swarm/results.jsonl#L88) · [m-P8L-06 · 89](../../archive/swarm/results.jsonl#L89) · [m-P8L-06 · 90](../../archive/swarm/results.jsonl#L90) · [m-P8L-06 · 91](../../archive/swarm/results.jsonl#L91)

## Candidate methods, including untested ideas

[m-S5-12 · 108](../../archive/swarm/methods.jsonl#L108) · [m-P8L-06 · 152](../../archive/swarm/methods.jsonl#L152) · [m-P8b-07 · 159](../../archive/swarm/methods.jsonl#L159) · [m-P8b-08 · 160](../../archive/swarm/methods.jsonl#L160) · [m-P1L-09 · 169](../../archive/swarm/methods.jsonl#L169)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
