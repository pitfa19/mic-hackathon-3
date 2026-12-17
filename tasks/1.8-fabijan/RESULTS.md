# 1.8 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

73/169 → 83/169 correct on public lamella images. Unseen set unscored.

Ranking by clusters of differing pixels gained 49 hits and lost 39 against variance. The paired test gave p = 0.337. The selected pair excluded the answer 65 times and ranking missed another 21. In a separate review-window test on 75 public frames, the vote model captured 17,061 differing pixels versus 16,009 for disagreement alone. Both touched the same 39 frames. One of three batches contributed 827 of the 1,052 extra pixels. Actual corrections were not measured. Independent local replay (synthetic diagnostic). Batch selection reduced unreviewed pixel errors by 6.15% against C0 and passed the safeguards. Independent synthetic check. Batch selection reached errors in 337 of 384 frames against 342 for the per-frame method. It missed more frames on all three panels. Independent synthetic check. Remaining errors fell by 7.34% overall, but frames without injected patches lost 2.59 pixels per frame on average. The paired 95% interval was 1.01 to 4.51 extra errors. Independent synthetic replay. Region selection missed 10 of 1,066 nonempty cases versus 11 for residual selection. It missed a new case where residual captured all 144 wrong pixels. None of six conditions showed a statistically reliable adjusted gain. Synthetic replay recovered one of 19 residual misses. All 18 remaining misses involved 12 by 12 injections. Anchoring missed five cases recovered by the region rule. Weak preserved every nonempty region hit, but missed one injected patch touched by region. The one-box minimum of 240.82 uncaptured pixels exceeds the tenfold target of 98.32.

Last review [01](../../archive/swarm/karla-reports/reviews/01.md) · local gain. Credit applies only to the replayed comparison.

## Sources for this handover

[Baseline](../../tasks/1.8-fabijan/baseline) · [Solutions](../../tasks/1.8-fabijan/solutions) · [Data](../../tasks/1.8-fabijan/data) · [Research](../../tasks/1.8-fabijan/research) · [bio-seg notes](../../shared/bio-seg/BASELINE.md)

- [shared/bio-seg/BASELINE.md](../../shared/bio-seg/BASELINE.md)
- [tasks/1.8-fabijan/baseline/scripts/lamella_baseline.py](../../tasks/1.8-fabijan/baseline/scripts/lamella_baseline.py)
- [archive/swarm/karla-reports/reviews/01.md](../../archive/swarm/karla-reports/reviews/01.md)
- [tasks/1.8-fabijan/research/experiments/1.8-r2.md](../../tasks/1.8-fabijan/research/experiments/1.8-r2.md)
- [tasks/1.8-fabijan/research/experiments/1.8-r3.md](../../tasks/1.8-fabijan/research/experiments/1.8-r3.md)
- [tasks/1.8-fabijan/research/zou47-confirmation.json](../../tasks/1.8-fabijan/research/zou47-confirmation.json)
- [tasks/1.8-fabijan/research/zou47-audit-0235.json](../../tasks/1.8-fabijan/research/zou47-audit-0235.json)
- [tasks/1.8-fabijan/research/zou47-audit-0257.json](../../tasks/1.8-fabijan/research/zou47-audit-0257.json)
- [tasks/1.8-fabijan/research/zou47-audit-0333.json](../../tasks/1.8-fabijan/research/zou47-audit-0333.json)
- [tasks/1.8-fabijan/research/zou47-audit-0417.json](../../tasks/1.8-fabijan/research/zou47-audit-0417.json)
- [tasks/1.8-fabijan/research/zou47-audit-0508.json](../../tasks/1.8-fabijan/research/zou47-audit-0508.json)
- [tasks/1.8-fabijan/research/zou47-audit-0624.json](../../tasks/1.8-fabijan/research/zou47-audit-0624.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 01 | [Local gain](../../archive/swarm/karla-reports/reviews/01.md) | [Lessons](../../archive/swarm/karla-reports/lessons/01.md) · [Transfers](../../archive/swarm/karla-reports/transfers/01.md) · [Skills](../../archive/swarm/karla-reports/skills/01.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 4 | No report | [Ideas](../../tasks/1.8-fabijan/research/ideas/1.8-r4.md) · [Papers](../../tasks/1.8-fabijan/research/papers/1.8-r4.md) · [Plans](../../tasks/1.8-fabijan/research/plans/1.8-r4.md) |
| 3 | [Experiment](../../tasks/1.8-fabijan/research/experiments/1.8-r3.md) | [Ideas](../../tasks/1.8-fabijan/research/ideas/1.8-r3.md) · [Methods](../../tasks/1.8-fabijan/research/methods/1.8-r3.md) · [Papers](../../tasks/1.8-fabijan/research/papers/1.8-r3.md) · [Plans](../../tasks/1.8-fabijan/research/plans/1.8-r3.md) |
| 2 | [Experiment](../../tasks/1.8-fabijan/research/experiments/1.8-r2.md) | [Ideas](../../tasks/1.8-fabijan/research/ideas/1.8-r2.md) · [Methods](../../tasks/1.8-fabijan/research/methods/1.8-r2.md) · [Papers](../../tasks/1.8-fabijan/research/papers/1.8-r2.md) · [Plans](../../tasks/1.8-fabijan/research/plans/1.8-r2.md) |
| 1 | [Experiment](../../tasks/1.8-fabijan/research/experiments/1.8.md) | [Ideas](../../tasks/1.8-fabijan/research/ideas/1.8.md) · [Methods](../../tasks/1.8-fabijan/research/methods/1.8.md) · [Papers](../../tasks/1.8-fabijan/research/papers/1.8.md) · [Plans](../../tasks/1.8-fabijan/research/plans/1.8.md) |

[Recovery · 1.8-2.md](../../tasks/1.8-fabijan/research/recovery/1.8-2.md)

## Original result rows

[baseline-class_intensity_homog · 19](../../archive/swarm/results.jsonl#L19)

## Candidate methods, including untested ideas

[m-S4-02 · 62](../../archive/swarm/methods.jsonl#L62) · [m-S4-05 · 65](../../archive/swarm/methods.jsonl#L65) · [m-S4-12 · 72](../../archive/swarm/methods.jsonl#L72) · [m-S2-01 · 74](../../archive/swarm/methods.jsonl#L74) · [m-S2-02 · 75](../../archive/swarm/methods.jsonl#L75) · [m-S2-03 · 76](../../archive/swarm/methods.jsonl#L76) · [m-S2-04 · 77](../../archive/swarm/methods.jsonl#L77) · [m-S2-05 · 78](../../archive/swarm/methods.jsonl#L78) · [m-S2-06 · 79](../../archive/swarm/methods.jsonl#L79) · [m-S2-11 · 84](../../archive/swarm/methods.jsonl#L84) · [m-S2-13 · 86](../../archive/swarm/methods.jsonl#L86)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
