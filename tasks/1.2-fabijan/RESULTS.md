# 1.2 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

25% missing rows, 41.31 → 41.71 dB on 24 SICM frames. Texture fidelity fell.

Two-scale lag estimation with thinned training took 345 and 334 ms including calibration on synthetic long gaps. A faster version took 260 and 248 ms but failed error and interval checks. Neither met the full 250 ms rule. Horizontal smoothing improved PSNR on all 24 frames but worsened spectrum error on every frame at both dropout rates. Eighteen frames share one series. The separate 39.70 dB baseline used another draw. Regression alone gave lower loss on 14 of 16 fresh synthetic fields, averaging 0.001136 versus 0.001244 for coherent reconstruction. The third comparator failed verification after saving its rows. Independent synthetic check. Ridge reduced pooled error by 11.52% against coherent reconstruction and won 15 of 16 scenes. Independent synthetic check. Direction-specific calibration reduced the mean coverage gap from 3.21% to 2.05% with identical predictions. Earlier verification failed on start 506. Saved measurements were independently checked without repeating that start. Independent synthetic check. Lag correction increased normalized squared error at both missing-row rates. Every reversing scene worsened. All 16 zero-lag predictions matched parity. Independent synthetic check. Direct sampling lowered normalized error by 4.39% versus strata. It won all eight reversing scenes at both rates. The comparison with the original ridge control remains open. A saved audit matched 12 receipts and 48 input hashes on exposed synthetic panels. Direct reduced error against ridge by 47.7%, 52.2% and 53.3%. Missing prediction and interval arrays prevented pixel-level verification. Synthetic replay. Direct reduced missing-pixel mean squared error by 4.13% against strata. All eight reversing scenes improved. Review 121 found 1.6% lower error than strata, but 445 ms including calibration exceeded the 250 ms budget.

Last review [01](../../archive/swarm/karla-reports/reviews/01.md) · local gain. Credit applies only to the replayed comparison.

## Sources for this handover

[Baseline](../../tasks/1.2-fabijan/baseline) · [Solutions](../../tasks/1.2-fabijan/solutions) · [Results](../../tasks/1.2-fabijan/results) · [Data](../../tasks/1.2-fabijan/data) · [Research](../../tasks/1.2-fabijan/research) · [recon-a notes](../../shared/recon-a/BASELINE.md)

- [shared/recon-a/BASELINE.md](../../shared/recon-a/BASELINE.md)
- [shared/recon-a/RESULTS.md](../../shared/recon-a/RESULTS.md)
- [tasks/1.2-fabijan/results/run12/split12.json](../../tasks/1.2-fabijan/results/run12/split12.json)
- [tasks/1.2-fabijan/baseline/scripts/inpaint12.py](../../tasks/1.2-fabijan/baseline/scripts/inpaint12.py)
- [archive/swarm/karla-reports/reviews/01.md](../../archive/swarm/karla-reports/reviews/01.md)
- [tasks/1.2-fabijan/research/experiments/1.2-r3.md](../../tasks/1.2-fabijan/research/experiments/1.2-r3.md)
- [tasks/1.2-fabijan/solutions/fill12/run12.py](../../tasks/1.2-fabijan/solutions/fill12/run12.py)
- [tasks/1.2-fabijan/results/run12/m_linear25/run.json](../../tasks/1.2-fabijan/results/run12/m_linear25/run.json)
- [tasks/1.2-fabijan/research/zou47-audit-0224.json](../../tasks/1.2-fabijan/research/zou47-audit-0224.json)
- [tasks/1.2-fabijan/research/zou47-audit-0244.json](../../tasks/1.2-fabijan/research/zou47-audit-0244.json)
- [tasks/1.2-fabijan/research/zou47-audit-0304.json](../../tasks/1.2-fabijan/research/zou47-audit-0304.json)
- [tasks/1.2-fabijan/research/zou47-audit-0333.json](../../tasks/1.2-fabijan/research/zou47-audit-0333.json)
- [tasks/1.2-fabijan/research/zou47-audit-0405.json](../../tasks/1.2-fabijan/research/zou47-audit-0405.json)
- [tasks/1.2-fabijan/research/zou47-audit-0444.json](../../tasks/1.2-fabijan/research/zou47-audit-0444.json)
- [tasks/1.2-fabijan/research/zou47-audit-0539.json](../../tasks/1.2-fabijan/research/zou47-audit-0539.json)
- [tasks/1.2-fabijan/research/zou47-audit-0652.json](../../tasks/1.2-fabijan/research/zou47-audit-0652.json)
- [tasks/1.2-fabijan/research/morning-1217.json](../../tasks/1.2-fabijan/research/morning-1217.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 01 | [Local gain](../../archive/swarm/karla-reports/reviews/01.md) | [Lessons](../../archive/swarm/karla-reports/lessons/01.md) · [Transfers](../../archive/swarm/karla-reports/transfers/01.md) · [Skills](../../archive/swarm/karla-reports/skills/01.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 4 | No report | [Ideas](../../tasks/1.2-fabijan/research/ideas/1.2-r4.md) · [Papers](../../tasks/1.2-fabijan/research/papers/1.2-r4.md) · [Plans](../../tasks/1.2-fabijan/research/plans/1.2-r4.md) |
| 3 | [Experiment](../../tasks/1.2-fabijan/research/experiments/1.2-r3.md) | [Ideas](../../tasks/1.2-fabijan/research/ideas/1.2-r3.md) · [Methods](../../tasks/1.2-fabijan/research/methods/1.2-r3.md) · [Papers](../../tasks/1.2-fabijan/research/papers/1.2-r3.md) · [Plans](../../tasks/1.2-fabijan/research/plans/1.2-r3.md) |
| 2 | [Experiment](../../tasks/1.2-fabijan/research/experiments/1.2-r2.md) | [Ideas](../../tasks/1.2-fabijan/research/ideas/1.2-r2.md) · [Methods](../../tasks/1.2-fabijan/research/methods/1.2-r2.md) · [Papers](../../tasks/1.2-fabijan/research/papers/1.2-r2.md) · [Plans](../../tasks/1.2-fabijan/research/plans/1.2-r2.md) |
| 1 | [Experiment](../../tasks/1.2-fabijan/research/experiments/1.2.md) | [Ideas](../../tasks/1.2-fabijan/research/ideas/1.2.md) · [Methods](../../tasks/1.2-fabijan/research/methods/1.2.md) · [Papers](../../tasks/1.2-fabijan/research/papers/1.2.md) · [Plans](../../tasks/1.2-fabijan/research/plans/1.2.md) |

[Recovery · 1.2-2.md](../../tasks/1.2-fabijan/research/recovery/1.2-2.md)

## Original result rows

[baseline-repro-linear · 1](../../archive/swarm/results.jsonl#L1) · [m-S1-03 · 2](../../archive/swarm/results.jsonl#L2) · [m-S1-03+m-S1-02 · 3](../../archive/swarm/results.jsonl#L3)

## Candidate methods, including untested ideas

[m-S1-01 · 1](../../archive/swarm/methods.jsonl#L1) · [m-S1-02 · 2](../../archive/swarm/methods.jsonl#L2) · [m-S1-03 · 3](../../archive/swarm/methods.jsonl#L3) · [m-S1-04 · 4](../../archive/swarm/methods.jsonl#L4) · [m-S1-05 · 5](../../archive/swarm/methods.jsonl#L5) · [m-S1-06 · 6](../../archive/swarm/methods.jsonl#L6) · [m-S1-07 · 7](../../archive/swarm/methods.jsonl#L7) · [m-S1-08 · 8](../../archive/swarm/methods.jsonl#L8) · [m-S1-13 · 13](../../archive/swarm/methods.jsonl#L13) · [m-S1-14 · 14](../../archive/swarm/methods.jsonl#L14) · [m-S1-17 · 17](../../archive/swarm/methods.jsonl#L17) · [m-S1-18 · 18](../../archive/swarm/methods.jsonl#L18) · [m-S1-19 · 19](../../archive/swarm/methods.jsonl#L19) · [m-S1-20 · 20](../../archive/swarm/methods.jsonl#L20) · [m-S1-21 · 21](../../archive/swarm/methods.jsonl#L21) · [m-P1L-01 · 161](../../archive/swarm/methods.jsonl#L161) · [m-P1L-02 · 162](../../archive/swarm/methods.jsonl#L162) · [m-P1L-03 · 163](../../archive/swarm/methods.jsonl#L163) · [m-P1L-04 · 164](../../archive/swarm/methods.jsonl#L164) · [m-P1L-05 · 165](../../archive/swarm/methods.jsonl#L165) · [m-P1L-08 · 168](../../archive/swarm/methods.jsonl#L168)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
