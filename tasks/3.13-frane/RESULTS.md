# 3.13 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Frane 0.934 on seeds 201–210 (48/50), 0.905 on 1–3. Earlier speed gain independently replayed.

Frane’s logs supersede the general F1 progress note. Particle detection and raster counting each missed one of ten new seeds. Earlier autofocus stayed faster on extra seeds but one fewer pass reversed the score gain. That independent replay covers only the earlier method. The example scored 0.193 on its own seeds. On synthetic one-pixel artifacts, clipping cut failures from 43 to one in 160 scenes. Neighbor support cut failures from 76 to zero in 320 mixed scenes. Only overcounts failed. These cases do not test localization errors or larger artifacts. Synthetic fallback reduced failures from 142 to 55 across 400 scenes. All 55 remaining failures were overcounts on adjacent bright artifacts. The public harness averages all five tasks even when a subset is requested. Missing skills count as zero. A run exception passes an empty result to the checker. The evaluate function has no explicit timeout. Independent local replay (Synthetic reversal and variable backlash). State reset rescued 40 cases and broke 45. The timed deficit increased from 0.135136 to 0.138392. The 30-second limit belongs to this fixture. Independent synthetic check. A surrounding ring cut overcounts from 42 to 23 but raised undercounts from 14 to 25 and missed particles from 818 to 821. Withhold it. Independent synthetic check. Fitting two peaks reduced failures to 24 of 400 against 50 for ring filtering and 72 for fallback. Undercounts rose to 21 against 13 for fallback. Withhold the fit. Independent synthetic check. Joint failures fell from 24 to 22 in 400 scenes. The paired 95% interval for the change spanned −1.75 to +0.50 percentage points. Undercounts rose from 17 to 19, failing the guard. Independent synthetic check. Outer filtering reduced joint failures from 20 to 14 in 400 scenes versus supported, with one overcount each. It had 13 undercounts versus 11 for fallback, failing the count safeguard. Excluding peak centers raised synthetic failures from 13 to 16/400 through close-pair undercounts, removing ten extras and 15 true matches. Synthetic replay had 18 failures in 400 versus 16 for full. Opposite views added two close-pair undercounts and repaired none. Missed close particles rose from 280 to 316. Synthetic anchoring raised failures from 17 to 30/400. All 14 new failures involved close pairs. One case recovered. Review 125 found four more missed peaks without new undercount cases.

Last review [01](../../archive/swarm/karla-reports/reviews/01.md) · local gain. Credit applies only to the replayed comparison.

## Sources for this handover

[Solutions](../../tasks/3.13-frane/solutions) · [Results](../../tasks/3.13-frane/results) · [Research](../../tasks/3.13-frane/research) · [Frane](../../tasks/3.13-frane/solutions/frane) · [Lovro](../../tasks/3.13-frane/solutions/lovro) · [mlm3-agents notes](../../shared/mlm3-agents/BASELINE.md)

- [shared/mlm3-agents/BASELINE.md](../../shared/mlm3-agents/BASELINE.md)
- [tasks/3.13-frane/solutions/frane/README.md](../../tasks/3.13-frane/solutions/frane/README.md)
- [tasks/3.13-frane/solutions/frane/factory.py](../../tasks/3.13-frane/solutions/frane/factory.py)
- [tasks/3.13-frane/solutions/frane/logs/default_seeds.txt](../../tasks/3.13-frane/solutions/frane/logs/default_seeds.txt)
- [tasks/3.13-frane/solutions/frane/logs/heldout_201_210.txt](../../tasks/3.13-frane/solutions/frane/logs/heldout_201_210.txt)
- [archive/swarm/results.jsonl](../../archive/swarm/results.jsonl)
- [archive/swarm/karla-reports/reviews/01.md](../../archive/swarm/karla-reports/reviews/01.md)
- [tasks/3.13-frane/solutions/frane/skills/result.json](../../tasks/3.13-frane/solutions/frane/skills/result.json)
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
