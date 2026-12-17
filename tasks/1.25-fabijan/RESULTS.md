# 1.25 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

At 25% sampling, direct detection scored 0.8710 F1 versus 0.8719 for mask-aware reconstruction. No clear accuracy or speed gain.

Direct detection used measured values and their locations without filling gaps. Across 20 frames with three masks each, it produced 114 fewer false alarms but missed 103 more defects. Median time was 16.50 vs 15.79 ms on an RTX A6000. The paired 95% interval for the F1 difference was −0.0040 to +0.0019. This was a follow-up on previously scored frames with one training seed. Synthetic selective second-pass loss was 0.13158 versus 0.11567 for always running the second pass. Keep the always-on control for this comparison. Independent synthetic check. The trigger saved 20.96 ms but missed 471 defects against 436 with reconstruction always on. In a separate acquisition test, staggered lines increased loss at all six angles with both detectors. Independent synthetic check. The width rule reduced precision, recall and F1. Separately, adaptive peak counts reduced recall to 78.60% against 80.84% and 83.54% for fixed counts. Earlier latency checks failed. Independent synthetic check. The worst orientation was 45 degrees for every method. At that angle the loss rose from 0.20110 with 150 fixed candidates to 0.20299 with negative extrema. Independent synthetic check. Centroid matching found 3,108 targets versus 3,105 for always-on reconstruction. Replay passed, but the earlier timing failure still blocks promotion. Independent synthetic check. Agreement reranking increased worst-orientation loss from 0.21040 to 0.22121. The fixed prediction count rules out a tenfold gain on this panel. Independent synthetic check. Vector matching reproduced every centroid coordinate on 24 fields. F1 fell from 0.852151 for always to 0.851840. The mean runtime saving was inconclusive and width was faster. Independent synthetic check. With 20% sampling, conditional reranking found 1,427 matches at 45 degrees versus 1,453 for unchanged ranking. All methods were weakest there. Independent synthetic replay. Stable raised F1 from 0.85504 to 0.85927 but took 2.446 ms longer. In a separate fixed-count test, preserving distance reduced 45° misses from 341 to 337 with an inconclusive interval. Directional bracketing missed 366 of 1,780 defects at 45 degrees versus 370 with fixed ranking. The paired interval included zero. Synthetic replay. Exit improved mean F1 by 0.000824 against stable. The paired interval crossed zero and narrow-field accuracy fell. Synthetic hybrid ranking gained 77 pooled hits against fixed but increased 45-degree misses from 341 to 364. Directional had 335. Review 122 found 368 misses at 45 degrees versus 343 with fixed ranking. Review 121 found lower F1 and 4.64 ms more latency than exit.

Last review [13](../../archive/swarm/karla-reports/reviews/13.md) · negative.

## Sources for this handover

[Baseline](../../tasks/1.25-fabijan/baseline) · [Solutions](../../tasks/1.25-fabijan/solutions) · [Data](../../tasks/1.25-fabijan/data) · [Research](../../tasks/1.25-fabijan/research) · [recon-a notes](../../shared/recon-a/BASELINE.md)

- [tasks/1.25-fabijan/solutions/direct/README.md](../../tasks/1.25-fabijan/solutions/direct/README.md)
- [tasks/1.25-fabijan/solutions/direct/comparison.ipynb](../../tasks/1.25-fabijan/solutions/direct/comparison.ipynb)
- [tasks/1.25-fabijan/solutions/direct/protocol.md](../../tasks/1.25-fabijan/solutions/direct/protocol.md)
- [tasks/1.25-fabijan/solutions/direct/summary.json](../../tasks/1.25-fabijan/solutions/direct/summary.json)
- [tasks/1.25-fabijan/solutions/direct/paired.json](../../tasks/1.25-fabijan/solutions/direct/paired.json)
- [tasks/1.25-fabijan/solutions/direct/frames.csv](../../tasks/1.25-fabijan/solutions/direct/frames.csv)
- [tasks/1.25-fabijan/solutions/direct/diagnostics.json](../../tasks/1.25-fabijan/solutions/direct/diagnostics.json)
- [tasks/1.25-fabijan/solutions/masked/README.md](../../tasks/1.25-fabijan/solutions/masked/README.md)
- [tasks/1.25-fabijan/solutions/masked/comparison.ipynb](../../tasks/1.25-fabijan/solutions/masked/comparison.ipynb)
- [tasks/1.25-fabijan/solutions/masked/evidence/summary.json](../../tasks/1.25-fabijan/solutions/masked/evidence/summary.json)
- [tasks/1.25-fabijan/solutions/masked/evidence/paired.json](../../tasks/1.25-fabijan/solutions/masked/evidence/paired.json)
- [tasks/1.25-fabijan/solutions/masked/evidence/coverage.json](../../tasks/1.25-fabijan/solutions/masked/evidence/coverage.json)
- [shared/recon-a/BASELINE.md](../../shared/recon-a/BASELINE.md)
- [tasks/1.25-fabijan/baseline/scripts/defect125.py](../../tasks/1.25-fabijan/baseline/scripts/defect125.py)
- [archive/swarm/karla-reports/reviews/13.md](../../archive/swarm/karla-reports/reviews/13.md)
- [tasks/1.25-fabijan/research/experiments/1.25-r2.md](../../tasks/1.25-fabijan/research/experiments/1.25-r2.md)
- [tasks/1.25-fabijan/research/experiments/1.25-r3.md](../../tasks/1.25-fabijan/research/experiments/1.25-r3.md)
- [tasks/1.25-fabijan/research/zou47-audit-0224.json](../../tasks/1.25-fabijan/research/zou47-audit-0224.json)
- [tasks/1.25-fabijan/research/zou47-audit-0244.json](../../tasks/1.25-fabijan/research/zou47-audit-0244.json)
- [tasks/1.25-fabijan/research/zou47-audit-0304.json](../../tasks/1.25-fabijan/research/zou47-audit-0304.json)
- [tasks/1.25-fabijan/research/zou47-audit-0328.json](../../tasks/1.25-fabijan/research/zou47-audit-0328.json)
- [tasks/1.25-fabijan/research/zou47-audit-0333.json](../../tasks/1.25-fabijan/research/zou47-audit-0333.json)
- [tasks/1.25-fabijan/research/zou47-audit-0346.json](../../tasks/1.25-fabijan/research/zou47-audit-0346.json)
- [tasks/1.25-fabijan/research/zou47-audit-0405.json](../../tasks/1.25-fabijan/research/zou47-audit-0405.json)
- [tasks/1.25-fabijan/research/zou47-audit-0413.json](../../tasks/1.25-fabijan/research/zou47-audit-0413.json)
- [tasks/1.25-fabijan/research/zou47-audit-0444.json](../../tasks/1.25-fabijan/research/zou47-audit-0444.json)
- [tasks/1.25-fabijan/research/zou47-audit-0526.json](../../tasks/1.25-fabijan/research/zou47-audit-0526.json)
- [tasks/1.25-fabijan/research/zou47-audit-0539.json](../../tasks/1.25-fabijan/research/zou47-audit-0539.json)
- [tasks/1.25-fabijan/research/zou47-audit-0604.json](../../tasks/1.25-fabijan/research/zou47-audit-0604.json)
- [tasks/1.25-fabijan/research/zou47-audit-0646.json](../../tasks/1.25-fabijan/research/zou47-audit-0646.json)
- [tasks/1.25-fabijan/research/zou47-audit-0652.json](../../tasks/1.25-fabijan/research/zou47-audit-0652.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 13 | [Negative](../../archive/swarm/karla-reports/reviews/13.md) | [Lessons](../../archive/swarm/karla-reports/lessons/13.md) · [Transfers](../../archive/swarm/karla-reports/transfers/13.md) · [Skills](../../archive/swarm/karla-reports/skills/13.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 3 | [Experiment](../../tasks/1.25-fabijan/research/experiments/1.25-r3.md) | [Ideas](../../tasks/1.25-fabijan/research/ideas/1.25-r3.md) · [Methods](../../tasks/1.25-fabijan/research/methods/1.25-r3.md) · [Papers](../../tasks/1.25-fabijan/research/papers/1.25-r3.md) · [Plans](../../tasks/1.25-fabijan/research/plans/1.25-r3.md) |
| 2 | [Experiment](../../tasks/1.25-fabijan/research/experiments/1.25-r2.md) | [Ideas](../../tasks/1.25-fabijan/research/ideas/1.25-r2.md) · [Methods](../../tasks/1.25-fabijan/research/methods/1.25-r2.md) · [Papers](../../tasks/1.25-fabijan/research/papers/1.25-r2.md) · [Plans](../../tasks/1.25-fabijan/research/plans/1.25-r2.md) |
| 1 | [Experiment](../../tasks/1.25-fabijan/research/experiments/1.25.md) | [Ideas](../../tasks/1.25-fabijan/research/ideas/1.25.md) · [Methods](../../tasks/1.25-fabijan/research/methods/1.25.md) · [Papers](../../tasks/1.25-fabijan/research/papers/1.25.md) · [Plans](../../tasks/1.25-fabijan/research/plans/1.25.md) |

[Recovery · 1.25-2.md](../../tasks/1.25-fabijan/research/recovery/1.25-2.md)

## Candidate methods, including untested ideas

[m-S1-01 · 1](../../archive/swarm/methods.jsonl#L1) · [m-S1-02 · 2](../../archive/swarm/methods.jsonl#L2) · [m-S1-04 · 4](../../archive/swarm/methods.jsonl#L4) · [m-S1-05 · 5](../../archive/swarm/methods.jsonl#L5) · [m-S1-12 · 12](../../archive/swarm/methods.jsonl#L12) · [m-S1-13 · 13](../../archive/swarm/methods.jsonl#L13) · [m-S1-15 · 15](../../archive/swarm/methods.jsonl#L15) · [m-S1-20 · 20](../../archive/swarm/methods.jsonl#L20) · [m-P1L-06 · 166](../../archive/swarm/methods.jsonl#L166) · [m-P1L-08 · 168](../../archive/swarm/methods.jsonl#L168)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
