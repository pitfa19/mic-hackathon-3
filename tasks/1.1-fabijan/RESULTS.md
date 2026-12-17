# 1.1 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

663/664 frames had at least 20 candidate spots on the laptop. Indexing remains untested.

The detector found 127,788 spots. That says little about whether each frame has the correct axis assignment. The detector also checks saturation at 255 on 32-bit images. On 144 distinguishable synthetic frames the selected aspect fit made eight mistakes, least squares made 49 and the penalized switch made four. The switch also made fewer mistakes on the earlier two panels. Original diffraction frames remain unavailable. Independent local replay (synthetic diagnostic). Indexing errors fell from 81 to 54, but aligned distortion still regressed. Independent synthetic check. Shared calibration made 13 errors in 480 distinguishable synthetic frames against 46 for disk fitting. All 96 ambiguous frames retained half loss. Independent synthetic check. Partial pooling made 91 wrong choices in 1,920 frame conditions, against 247 for full sharing and 332 for separate disk fits. At zero drift full sharing won by one. Independent synthetic check. Partial pooling made 163 branch errors across 1,912 distinguishable conditions, versus 328 for disk and 391 for full pooling. At the largest calibration jump it made 33 errors near the boundary versus 21 for disk. Independent synthetic replay. Detecting calibration jumps cut wrong branches from 189 to 119 of 1,916 compared with partial pooling. The paired reduction was 3.65 percentage points, with a 95% interval of 2.47 to 4.91. Eighteen individual cases regressed. Independent synthetic replay. Two changes reduced errors from 227 to 114 in 1,916 distinguishable observations. The no-change control rose from 11 to 12 errors in 479, failing the frozen requirement. Synthetic replay. Switch made 370 errors against 515 for partial and 358 for unconditional two. All 58 replay checks passed. Earlier directional vetoes stand. In 3,346 distinguishable synthetic observations, fitting a separate final calibration made 308 errors versus 489 for partial and 300 for two. Three placebo checks and two independent-direction checks failed.

Last review [34](../../archive/swarm/karla-reports/reviews/34.md) · blocked or inconclusive.

## Sources for this handover

[Baseline](../../tasks/1.1-fabijan/baseline) · [Data](../../tasks/1.1-fabijan/data) · [Research](../../tasks/1.1-fabijan/research) · [data-access-a notes](../../shared/data-access-a/BASELINE.md)

- [shared/data-access-a/BASELINE.md](../../shared/data-access-a/BASELINE.md)
- [tasks/1.1-fabijan/baseline/peaks11.py](../../tasks/1.1-fabijan/baseline/peaks11.py)
- [tasks/1.1-fabijan/data/d11/data/AspirinData/datainfo.txt](../../tasks/1.1-fabijan/data/d11/data/AspirinData/datainfo.txt)
- [archive/swarm/ACCESS.md](../../archive/swarm/ACCESS.md)
- [tasks/1.1-fabijan/research/experiments/1.1-r2.md](../../tasks/1.1-fabijan/research/experiments/1.1-r2.md)
- [archive/swarm/karla-reports/reviews/34.md](../../archive/swarm/karla-reports/reviews/34.md)
- [tasks/1.1-fabijan/research/zou47-audit-0200.json](../../tasks/1.1-fabijan/research/zou47-audit-0200.json)
- [tasks/1.1-fabijan/research/zou47-audit-0235.json](../../tasks/1.1-fabijan/research/zou47-audit-0235.json)
- [tasks/1.1-fabijan/research/zou47-audit-0251.json](../../tasks/1.1-fabijan/research/zou47-audit-0251.json)
- [tasks/1.1-fabijan/research/zou47-audit-0316.json](../../tasks/1.1-fabijan/research/zou47-audit-0316.json)
- [tasks/1.1-fabijan/research/zou47-audit-0346.json](../../tasks/1.1-fabijan/research/zou47-audit-0346.json)
- [tasks/1.1-fabijan/research/zou47-audit-0417.json](../../tasks/1.1-fabijan/research/zou47-audit-0417.json)
- [tasks/1.1-fabijan/research/zou47-audit-0454.json](../../tasks/1.1-fabijan/research/zou47-audit-0454.json)
- [tasks/1.1-fabijan/research/zou47-audit-0539.json](../../tasks/1.1-fabijan/research/zou47-audit-0539.json)
- [tasks/1.1-fabijan/research/zou47-audit-0641.json](../../tasks/1.1-fabijan/research/zou47-audit-0641.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 34 | [Blocked or inconclusive](../../archive/swarm/karla-reports/reviews/34.md) | [Lessons](../../archive/swarm/karla-reports/lessons/34.md) · [Transfers](../../archive/swarm/karla-reports/transfers/34.md) · [Skills](../../archive/swarm/karla-reports/skills/34.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 2 | [Experiment](../../tasks/1.1-fabijan/research/experiments/1.1-r2.md) | [Plans](../../tasks/1.1-fabijan/research/plans/1.1-r2.md) |
| 1 | [Experiment](../../tasks/1.1-fabijan/research/experiments/1.1.md) | [Ideas](../../tasks/1.1-fabijan/research/ideas/1.1.md) · [Methods](../../tasks/1.1-fabijan/research/methods/1.1.md) · [Papers](../../tasks/1.1-fabijan/research/papers/1.1.md) · [Plans](../../tasks/1.1-fabijan/research/plans/1.1.md) |

[Recovery · 1.1-2.md](../../tasks/1.1-fabijan/research/recovery/1.1-2.md)

## Candidate methods, including untested ideas

[m-P9L-38 · 144](../../archive/swarm/methods.jsonl#L144) · [m-P9L-39 · 145](../../archive/swarm/methods.jsonl#L145)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
