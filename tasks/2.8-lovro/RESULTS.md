# 2.8 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Formula-grouped training split, 620 held-out rows. Mean lattice length error fell from 0.438 to 0.373 Å. Tight matches fell from 190 to 94. On Lovro's formula-grouped dev split (638 rows), the learned ranker got 172 tight matches (27.0%) against 155 for formula fusion, +17 with a paired interval of [1, 33].

Composition and image features improved the c axis from 0.811 to 0.490 Å but worsened both in-plane axes. The 0.1 Å test uses mean length error per row. It does not measure atom positions. The split held out 393 formulas with zero overlap. The original scorer selected the candidate as its own control. Explicit control selection corrected this without retraining or changing any recorded method error. This comparison uses question metadata, so image-only performance must be reported separately. See research/public-1217/evidence.json for the prior comparisons and limitations.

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
- [tasks/2.8-lovro/research/public-1217/evidence.json](../../tasks/2.8-lovro/research/public-1217/evidence.json)
- [tasks/2.8-lovro/research/public-1217/prep.py](../../tasks/2.8-lovro/research/public-1217/prep.py)
- [tasks/2.8-lovro/research/public-1217/model.py](../../tasks/2.8-lovro/research/public-1217/model.py)
- [tasks/2.8-lovro/research/public-1217/score.py](../../tasks/2.8-lovro/research/public-1217/score.py)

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
