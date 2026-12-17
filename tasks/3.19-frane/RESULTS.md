# 3.19 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

On 124 unused BSE pairs of the same 12 regions: frozen rule cuts error from 5.12 to 3.32 pp at 75% answered (cost 5.11 vs 12.26 M us for always slow; beats random p=0.037), but 18% wrong accepts (17/93) FAILS our 5% safety limit (12/17 at 5 kV). Earlier 12-region Helios NanoLab 10 kV check: 1.68 pp, 10/12 answered, 0 wrong of 10.

All 774 image/mask pairs in Zenodo 21931379 share 12 masks of the same 12 regions (3 states of one HCCI alloy), so this tests new microscopes, voltages and detectors, NOT new samples. Frozen rule passed coverage (75%, CI 54-94%) and beat equal-cost random (4.78 pp, diff -1.46 pp, CI -2.88 to -0.34, region-exchange p=0.037; within-state -1.24 pp), at under half the cost of always slow (5.11 vs 12.26 M us, always slow MAE 2.83 pp, 17% wrong). Safety FAILED: 17 of 93 accepted (18%, CI 9-29%) exceeded 5 pp error (16/17 accepted straight from quick image; 12/17 at 5 kV; 8/17 on VEGA3). Post-hoc, excluding 5 kV and VEGA3 left 2/44 wrong (5%, 1.82 pp). Familiarity (S7) barely hit AUC 0.71 for quick error above 3 pp (p=0.008), fell to 0.62 without the 3 regions that inspired it (disagreement 0.81), scored 0.60 for errors above 5 pp, missed 5 kV, and failed to help the rule (version F unchanged; version C cut coverage to 60%, raised cost 32% and wrong share to 20%). Reference masks were not systematically too wide (mean -2.82 pp, 2/12 positive). Exploratory SE (128 pairs): 1.58 pp, 69% answered, 3/88 wrong; InLens (105 pairs): 3.48 pp, 11/71 wrong. Earlier 12-region Helios NanoLab 10 kV check (next to this): 1.68 pp state-avg, 10/12 accepted, 0 wrong, cost 3.91 vs 10.91 M us (starter baselines 14.26-20.97 pp).

Last review [02](../../archive/swarm/karla-reports/reviews/02.md) · blocked or inconclusive.

## Sources for this handover

[Solutions](../../tasks/3.19-frane/solutions) · [Research](../../tasks/3.19-frane/research) · [Frane](../../tasks/3.19-frane/solutions/frane) · [dl4em notes](../../shared/dl4em/BASELINE.md)

- [tasks/3.19-frane/solutions/frane/README.md](../../tasks/3.19-frane/solutions/frane/README.md)
- [tasks/3.19-frane/solutions/frane/reproduce.py](../../tasks/3.19-frane/solutions/frane/reproduce.py)
- [tasks/3.19-frane/solutions/frane/full_test/PLAN.md](../../tasks/3.19-frane/solutions/frane/full_test/PLAN.md)
- [tasks/3.19-frane/solutions/frane/full_test/PLAN_sha1.txt](../../tasks/3.19-frane/solutions/frane/full_test/PLAN_sha1.txt)
- [tasks/3.19-frane/solutions/frane/full_test/results/summary.json](../../tasks/3.19-frane/solutions/frane/full_test/results/summary.json)
- [tasks/3.19-frane/solutions/frane/full_test/results/per_image.json](../../tasks/3.19-frane/solutions/frane/full_test/results/per_image.json)
- [tasks/3.19-frane/solutions/frane/full_test/results/maskdiag.json](../../tasks/3.19-frane/solutions/frane/full_test/results/maskdiag.json)
- [tasks/3.19-frane/solutions/frane/policy.py](../../tasks/3.19-frane/solutions/frane/policy.py)
- [tasks/3.19-frane/solutions/frane/policy.json](../../tasks/3.19-frane/solutions/frane/policy.json)
- [tasks/3.19-frane/solutions/frane/roi_results.csv](../../tasks/3.19-frane/solutions/frane/roi_results.csv)
- [shared/dl4em/BASELINE.md](../../shared/dl4em/BASELINE.md)
- [archive/swarm/results.jsonl](../../archive/swarm/results.jsonl)
- [tasks/3.19-frane/research/experiments/3.19-r2.md](../../tasks/3.19-frane/research/experiments/3.19-r2.md)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 02 | [Blocked or inconclusive](../../archive/swarm/karla-reports/reviews/02.md) | [Lessons](../../archive/swarm/karla-reports/lessons/02.md) · [Transfers](../../archive/swarm/karla-reports/transfers/02.md) · [Skills](../../archive/swarm/karla-reports/skills/02.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 2 | [Experiment](../../tasks/3.19-frane/research/experiments/3.19-r2.md) | [Ideas](../../tasks/3.19-frane/research/ideas/3.19-r2.md) · [Methods](../../tasks/3.19-frane/research/methods/3.19-r2.md) · [Papers](../../tasks/3.19-frane/research/papers/3.19-r2.md) · [Plans](../../tasks/3.19-frane/research/plans/3.19-r2.md) |
| 1 | [Experiment](../../tasks/3.19-frane/research/experiments/3.19.md) | [Ideas](../../tasks/3.19-frane/research/ideas/3.19.md) · [Methods](../../tasks/3.19-frane/research/methods/3.19.md) · [Papers](../../tasks/3.19-frane/research/papers/3.19.md) · [Plans](../../tasks/3.19-frane/research/plans/3.19.md) |

[Recovery · 3.19-2.md](../../tasks/3.19-frane/research/recovery/3.19-2.md)

## Original result rows

[ens4_always_low · 121](../../archive/swarm/results.jsonl#L121) · [ens4_always_high · 122](../../archive/swarm/results.jsonl#L122) · [ens4_sequential_gate · 123](../../archive/swarm/results.jsonl#L123)

## Candidate methods, including untested ideas

[m-S6-01 · 41](../../archive/swarm/methods.jsonl#L41) · [m-S6-02 · 42](../../archive/swarm/methods.jsonl#L42) · [m-S6-03 · 43](../../archive/swarm/methods.jsonl#L43) · [m-S6-04 · 44](../../archive/swarm/methods.jsonl#L44) · [m-S6-05 · 45](../../archive/swarm/methods.jsonl#L45) · [m-S6-06 · 46](../../archive/swarm/methods.jsonl#L46) · [m-S6-07 · 47](../../archive/swarm/methods.jsonl#L47) · [m-S6-20 · 60](../../archive/swarm/methods.jsonl#L60) · [m-S4-02 · 62](../../archive/swarm/methods.jsonl#L62) · [m-S4-12 · 72](../../archive/swarm/methods.jsonl#L72) · [m-P7L-01 · 110](../../archive/swarm/methods.jsonl#L110) · [m-P7L-02 · 111](../../archive/swarm/methods.jsonl#L111) · [m-P7L-03 · 112](../../archive/swarm/methods.jsonl#L112) · [m-P7L-04 · 113](../../archive/swarm/methods.jsonl#L113) · [m-P7L-05 · 114](../../archive/swarm/methods.jsonl#L114) · [m-P7L-06 · 115](../../archive/swarm/methods.jsonl#L115) · [m-P7L-07 · 116](../../archive/swarm/methods.jsonl#L116) · [m-P7L-08 · 117](../../archive/swarm/methods.jsonl#L117) · [m-P7L-09 · 118](../../archive/swarm/methods.jsonl#L118) · [m-P1L-02 · 162](../../archive/swarm/methods.jsonl#L162)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
