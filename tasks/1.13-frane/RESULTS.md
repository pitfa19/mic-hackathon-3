# 1.13 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Real maps with a known recipe (10 maps, 7 independent samples): ours names the right count on 7 maps (5 of 7 samples), the trivial rule Otsu on adhesion, always 2, on 9 (6 of 7). All 3 misses are block copolymers answered confident 1. A post-hoc not sure 1-2 rule (set after seeing one locked map) cut confident wrong answers on 144 new simulated maps from 25 to 11, but turned 20 of 20 correct one-material gradient maps into not sure.

Locked scoring of 20 maps is unchanged and never repeated. Simulator is circular (materials built from the measured features). Locked simulations 8 of 8 exact; 120 fresh maps 119. Harder simulators: 12 % contrast 2 of 10 exact with 6 confident wrong; tip wear 4 of 10. On 144 new maps the locked answer is right 80, unsure 39, confident wrong 25; version 2 right 60, unsure 73, confident wrong 11. SBS-PS map: 2 regions, boundary uncertainty above 0.5 on 1 percent of pixels. Cross-scan ARI 0.959 on one development pair. Earlier results kept: four clusters, silhouette 0.577 and direction ARI 0.397; rank scaling reduced both to 0.214 and 0.164. One-sided clipping also lost on both criteria. A separate two-cluster smoothing experiment reached ARI 0.540 but sacrificed separation. Different cluster counts prevent a direct comparison. Edge weighting improved direction agreement in all six replay blocks. Agreement between directions does not establish material identity. Fabijan's audits, independent local replay (synthetic diagnostic): plain spatial clustering beat boundary adaptation on all 12 maps. Independent synthetic check: alignment increased shifted agreement from 0.364 to 0.783 but failed the cluster separation requirement. No independent review of the final version beyond one review whose fixes are included.

Last review [04](../../archive/swarm/karla-reports/reviews/04.md) · negative.

## Sources for this handover

[Baseline](../../tasks/1.13-frane/baseline) · [Solutions](../../tasks/1.13-frane/solutions) · [Research](../../tasks/1.13-frane/research) · [nanosurf notes](../../shared/nanosurf/BASELINE.md)

- [shared/nanosurf/BASELINE.md](../../shared/nanosurf/BASELINE.md)
- [tasks/1.13-frane/baseline/t113_segment.py](../../tasks/1.13-frane/baseline/t113_segment.py)
- [tasks/1.13-frane/solutions/frane/README.md](../../tasks/1.13-frane/solutions/frane/README.md)
- [tasks/1.13-frane/solutions/frane/reproduce.py](../../tasks/1.13-frane/solutions/frane/reproduce.py)
- [tasks/1.13-frane/solutions/frane/v2/results/tables.md](../../tasks/1.13-frane/solutions/frane/v2/results/tables.md)
- [tasks/1.13-frane/solutions/frane/v2/results/tables.json](../../tasks/1.13-frane/solutions/frane/v2/results/tables.json)
- [tasks/1.13-frane/solutions/frane/v2/saved/inputs/final_results.json](../../tasks/1.13-frane/solutions/frane/v2/saved/inputs/final_results.json)
- [tasks/1.13-frane/solutions/frane/v2/saved/cross_scan.json](../../tasks/1.13-frane/solutions/frane/v2/saved/cross_scan.json)
- [tasks/1.13-frane/solutions/frane/frozen/frozen_hashes.txt](../../tasks/1.13-frane/solutions/frane/frozen/frozen_hashes.txt)
- [tasks/1.13-frane/solutions/p13_t113_stability.py](../../tasks/1.13-frane/solutions/p13_t113_stability.py)
- [archive/swarm/results.jsonl](../../archive/swarm/results.jsonl)
- [archive/swarm/karla-reports/reviews/04.md](../../archive/swarm/karla-reports/reviews/04.md)
- [tasks/1.13-frane/research/experiments/1.13-r3.md](../../tasks/1.13-frane/research/experiments/1.13-r3.md)
- [tasks/1.13-frane/research/zou47-audit-0224.json](../../tasks/1.13-frane/research/zou47-audit-0224.json)
- [tasks/1.13-frane/research/zou47-audit-0235.json](../../tasks/1.13-frane/research/zou47-audit-0235.json)
- [tasks/1.13-frane/research/zou47-audit-0304.json](../../tasks/1.13-frane/research/zou47-audit-0304.json)
- [tasks/1.13-frane/research/zou47-audit-0336.json](../../tasks/1.13-frane/research/zou47-audit-0336.json)
- [tasks/1.13-frane/research/zou47-audit-0411.json](../../tasks/1.13-frane/research/zou47-audit-0411.json)
- [tasks/1.13-frane/research/zou47-audit-0449.json](../../tasks/1.13-frane/research/zou47-audit-0449.json)
- [tasks/1.13-frane/research/zou47-audit-0539.json](../../tasks/1.13-frane/research/zou47-audit-0539.json)
- [tasks/1.13-frane/research/zou47-audit-0646.json](../../tasks/1.13-frane/research/zou47-audit-0646.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 03 | [Blocked or inconclusive](../../archive/swarm/karla-reports/reviews/03.md) | [Lessons](../../archive/swarm/karla-reports/lessons/03.md) · [Transfers](../../archive/swarm/karla-reports/transfers/03.md) · [Skills](../../archive/swarm/karla-reports/skills/03.md) |
| 04 | [Negative](../../archive/swarm/karla-reports/reviews/04.md) | [Lessons](../../archive/swarm/karla-reports/lessons/04.md) · [Transfers](../../archive/swarm/karla-reports/transfers/04.md) · [Skills](../../archive/swarm/karla-reports/skills/04.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 3 | [Experiment](../../tasks/1.13-frane/research/experiments/1.13-r3.md) | [Ideas](../../tasks/1.13-frane/research/ideas/1.13-r3.md) · [Methods](../../tasks/1.13-frane/research/methods/1.13-r3.md) · [Papers](../../tasks/1.13-frane/research/papers/1.13-r3.md) · [Plans](../../tasks/1.13-frane/research/plans/1.13-r3.md) |
| 2 | [Experiment](../../tasks/1.13-frane/research/experiments/1.13-r2.md) | [Ideas](../../tasks/1.13-frane/research/ideas/1.13-r2.md) · [Methods](../../tasks/1.13-frane/research/methods/1.13-r2.md) · [Papers](../../tasks/1.13-frane/research/papers/1.13-r2.md) · [Plans](../../tasks/1.13-frane/research/plans/1.13-r2.md) |
| 1 | [Experiment](../../tasks/1.13-frane/research/experiments/1.13.md) | [Ideas](../../tasks/1.13-frane/research/ideas/1.13.md) · [Methods](../../tasks/1.13-frane/research/methods/1.13.md) · [Papers](../../tasks/1.13-frane/research/papers/1.13.md) · [Plans](../../tasks/1.13-frane/research/plans/1.13.md) |

[Recovery · 1.13-3.md](../../tasks/1.13-frane/research/recovery/1.13-3.md)

## Original result rows

[baseline-repro · 77](../../archive/swarm/results.jsonl#L77) · [m-P13L-08 · 78](../../archive/swarm/results.jsonl#L78) · [m-P13L-08 · 79](../../archive/swarm/results.jsonl#L79) · [m-P13L-08 · 80](../../archive/swarm/results.jsonl#L80) · [m-P13L-08 · 81](../../archive/swarm/results.jsonl#L81) · [m-P13L-09 · 82](../../archive/swarm/results.jsonl#L82) · [m-P13L-09 · 83](../../archive/swarm/results.jsonl#L83) · [m-P13L-09 · 84](../../archive/swarm/results.jsonl#L84) · [m-P13L-10 · 85](../../archive/swarm/results.jsonl#L85)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
