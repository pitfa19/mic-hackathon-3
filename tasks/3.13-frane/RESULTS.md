# 3.13 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Simulator only. Submitted skills 0.942, 25 of 25 runs on seeds 701–705, counting 14 of 14 on 701–714, organisers’ scorer. Three of five skills are the factory’s alone; an outside AI agent changed find_particles and rewrote raster_count.

Limits: lacey carbon 0 of 6, no tiling and stitching, fitted size factors and contrast limit. A colleague’s recipe was in one work order; three label lines were by hand. Older versions, never quoted as submitted: stored camera axes 25/25 and 0.946 (seeds 601–605), 36/36 on 401–428 (factory 19/36); first factory run 0.905 (seeds 1–3), 0.934 (201–210). Earlier records, kept: that run missed one of ten new seeds each for particle detection and raster counting. Earlier autofocus stayed faster on extra seeds but one fewer pass reversed the score gain (earlier method only). The example scored 0.193 on its own seeds. On synthetic one-pixel artifacts, clipping cut failures from 43 to one in 160 scenes and neighbor support from 76 to zero in 320; only overcounts failed; localization errors and larger artifacts untested. Fallback cut failures from 142 to 55 in 400 scenes, all overcounts on adjacent bright artifacts. The public harness averages all five tasks even for a subset, scores missing skills zero, passes an empty result after an exception and has no explicit timeout. Independent local replay (reversal, variable backlash): state reset rescued 40 cases, broke 45; timed deficit 0.135136 to 0.138392; the 30-second limit belongs to this fixture. Independent synthetic checks: ring cut overcounts 42 to 23 but raised undercounts 14 to 25 and missed particles 818 to 821 (withhold). Two-peak fit: 24 failures of 400 against 50 (ring) and 72 (fallback), undercounts 21 against 13 (withhold). Joint: failures 24 to 22 of 400 (interval −1.75 to +0.50 points), undercounts 17 to 19, failing the guard. Outer filter: 20 to 14 versus supported, undercounts 13 against 11, failing the safeguard. Excluding peak centers: failures 13 to 16 of 400 (removed ten extras, 15 true matches). Replay 18 against 16 for full; opposite views added two close-pair undercounts, missed close particles 280 to 316. Anchoring: failures 17 to 30 of 400, all 14 new ones close pairs, one recovered. Review 125 found four more missed peaks without new undercount cases.

Last review [01](../../archive/swarm/karla-reports/reviews/01.md) · local gain. Credit applies only to the replayed comparison.

## Sources for this handover

[Solutions](../../tasks/3.13-frane/solutions) · [Results](../../tasks/3.13-frane/results) · [Research](../../tasks/3.13-frane/research) · [Frane](../../tasks/3.13-frane/solutions/frane) · [Lovro](../../tasks/3.13-frane/solutions/lovro) · [mlm3-agents notes](../../shared/mlm3-agents/BASELINE.md)

- [shared/mlm3-agents/BASELINE.md](../../shared/mlm3-agents/BASELINE.md)
- [archive/swarm/results.jsonl](../../archive/swarm/results.jsonl)
- [archive/swarm/karla-reports/reviews/01.md](../../archive/swarm/karla-reports/reviews/01.md)
- [tasks/3.13-frane/research/zou47-audit-0200.json](../../tasks/3.13-frane/research/zou47-audit-0200.json)
- [tasks/3.13-frane/research/zou47-audit-0224.json](../../tasks/3.13-frane/research/zou47-audit-0224.json)
- [tasks/3.13-frane/research/zou47-audit-0235.json](../../tasks/3.13-frane/research/zou47-audit-0235.json)
- [tasks/3.13-frane/research/zou47-audit-0244.json](../../tasks/3.13-frane/research/zou47-audit-0244.json)
- [tasks/3.13-frane/research/zou47-audit-0304.json](../../tasks/3.13-frane/research/zou47-audit-0304.json)
- [tasks/3.13-frane/research/zou47-audit-0322.json](../../tasks/3.13-frane/research/zou47-audit-0322.json)
- [tasks/3.13-frane/research/zou47-audit-0346.json](../../tasks/3.13-frane/research/zou47-audit-0346.json)
- [tasks/3.13-frane/research/zou47-audit-0424.json](../../tasks/3.13-frane/research/zou47-audit-0424.json)
- [tasks/3.13-frane/research/zou47-audit-0510.json](../../tasks/3.13-frane/research/zou47-audit-0510.json)
- [tasks/3.13-frane/research/zou47-audit-0608.json](../../tasks/3.13-frane/research/zou47-audit-0608.json)
- [tasks/3.13-frane/research/zou47-audit-0658.json](../../tasks/3.13-frane/research/zou47-audit-0658.json)
- [tasks/3.13-frane/solutions/frane/README.md](../../tasks/3.13-frane/solutions/frane/README.md)
- [tasks/3.13-frane/solutions/frane/REPORT.md](../../tasks/3.13-frane/solutions/frane/REPORT.md)
- [tasks/3.13-frane/solutions/frane/HISTORY.md](../../tasks/3.13-frane/solutions/frane/HISTORY.md)
- [tasks/3.13-frane/solutions/frane/factory/factory.py](../../tasks/3.13-frane/solutions/frane/factory/factory.py)
- [tasks/3.13-frane/solutions/frane/factory/logs/default_seeds.txt](../../tasks/3.13-frane/solutions/frane/factory/logs/default_seeds.txt)
- [tasks/3.13-frane/solutions/frane/factory/logs/heldout_201_210.txt](../../tasks/3.13-frane/solutions/frane/factory/logs/heldout_201_210.txt)
- [tasks/3.13-frane/solutions/frane/results/acceptance_verdict.txt](../../tasks/3.13-frane/solutions/frane/results/acceptance_verdict.txt)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 01 | [Local gain](../../archive/swarm/karla-reports/reviews/01.md) | [Lessons](../../archive/swarm/karla-reports/lessons/01.md) · [Transfers](../../archive/swarm/karla-reports/transfers/01.md) · [Skills](../../archive/swarm/karla-reports/skills/01.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 3 | [Experiment](../../tasks/3.13-frane/research/experiments/3.13-r3.md) | [Ideas](../../tasks/3.13-frane/research/ideas/3.13-r3.md) · [Methods](../../tasks/3.13-frane/research/methods/3.13-r3.md) · [Papers](../../tasks/3.13-frane/research/papers/3.13-r3.md) · [Plans](../../tasks/3.13-frane/research/plans/3.13-r3.md) |
| 2 | [Experiment](../../tasks/3.13-frane/research/experiments/3.13-r2.md) | [Ideas](../../tasks/3.13-frane/research/ideas/3.13-r2.md) · [Methods](../../tasks/3.13-frane/research/methods/3.13-r2.md) · [Papers](../../tasks/3.13-frane/research/papers/3.13-r2.md) · [Plans](../../tasks/3.13-frane/research/plans/3.13-r2.md) |
| 1 | [Experiment](../../tasks/3.13-frane/research/experiments/3.13.md) | [Ideas](../../tasks/3.13-frane/research/ideas/3.13.md) · [Methods](../../tasks/3.13-frane/research/methods/3.13.md) · [Papers](../../tasks/3.13-frane/research/papers/3.13.md) · [Plans](../../tasks/3.13-frane/research/plans/3.13.md) |

## Original result rows

[factory313_default · 124](../../archive/swarm/results.jsonl#L124) · [factory313_heldout · 125](../../archive/swarm/results.jsonl#L125)

## Candidate methods, including untested ideas

[m-S3-01 · 22](../../archive/swarm/methods.jsonl#L22) · [m-S3-02 · 23](../../archive/swarm/methods.jsonl#L23) · [m-S3-03 · 24](../../archive/swarm/methods.jsonl#L24) · [m-S3-04 · 25](../../archive/swarm/methods.jsonl#L25) · [m-S3-05 · 26](../../archive/swarm/methods.jsonl#L26) · [m-S3-06 · 27](../../archive/swarm/methods.jsonl#L27) · [m-S3-07 · 28](../../archive/swarm/methods.jsonl#L28) · [m-S3-11 · 32](../../archive/swarm/methods.jsonl#L32) · [m-S3-12 · 33](../../archive/swarm/methods.jsonl#L33) · [m-S3-17 · 38](../../archive/swarm/methods.jsonl#L38) · [m-S3-19 · 40](../../archive/swarm/methods.jsonl#L40) · [m-S4-10 · 70](../../archive/swarm/methods.jsonl#L70) · [m-S4-13 · 73](../../archive/swarm/methods.jsonl#L73)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
