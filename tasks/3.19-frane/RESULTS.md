# 3.19 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

On 124 unused BSE pairs of the same 12 regions: frozen rule cuts error from 5.12 to 3.32 pp at 75% answered (cost 5.11 vs 12.26 M us for always slow; beats random p=0.037; reviewer-reported within-state p=0.237, not reproduced), but 17 of 93 accepted answers (18%) are wrong, FAILING our 5% safety limit (12/17 at 5 kV). A post-hoc baseline, slow at 5 kV and quick otherwise, scores 3.18 pp at 100% answered for 4.90 M us (24/124 wrong): the rule's edge is only that it abstains.

All 774 image/mask pairs in Zenodo 21931379 share 12 masks of the same 12 regions (one HCCI alloy): this tests new microscopes, voltages and detectors, NOT new samples. The rule passed coverage (75%, CI 54-94%) and beat random with the same slow count (4.78 pp, expected cost 4.96 M us; difference -1.46 pp, CI -2.88 to -0.34, region-exchange p=0.037; reviewer-reported within-state p=0.237, not reproduced). Safety FAILED: 17 of 93 accepted (18%, CI 9-29%) exceeded 5 pp (16/17 straight from the quick image, 12/17 at 5 kV). Training mean 14.17 pp. Post-hoc baseline, slow at 5 kV and quick otherwise: 3.18 pp, 100% answered, 24/124 wrong, 4.90 M us; without refusals the rule scores 3.82 pp. Why it failed: (1) gate slopes differ 12.9x between held-out specimens, so 30 of 31 refusals fall on AsCast; (2) at 5 kV all four networks predicted 0.0-1.8% carbide on three overviews with 21.8-26.5% reference, so disagreement stayed low and 20-26 pp errors were accepted. Post-hoc idea: BSE-vs-SE disagreement, AUC 0.82. Earlier 12-region check (next to this only): 1.68 pp, 10/12 accepted, 0 wrong. Fabijan rebuilt all 96 exposed region estimates; on 240 synthetic specimens wrong acceptance moved only 27.29% to 26.25%, control kept.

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
- [tasks/3.19-frane/solutions/frane/audit.py](../../tasks/3.19-frane/solutions/frane/audit.py)
- [tasks/3.19-frane/solutions/frane/notebooks/01_replay_and_audit.ipynb](../../tasks/3.19-frane/solutions/frane/notebooks/01_replay_and_audit.ipynb)
- [tasks/3.19-frane/solutions/frane/full_test/results/decision_trace_124.csv](../../tasks/3.19-frane/solutions/frane/full_test/results/decision_trace_124.csv)
- [tasks/3.19-frane/solutions/frane/full_test/results/per_specimen_macro.csv](../../tasks/3.19-frane/solutions/frane/full_test/results/per_specimen_macro.csv)
- [tasks/3.19-frane/solutions/frane/full_test/results/failure_diagnostics.json](../../tasks/3.19-frane/solutions/frane/full_test/results/failure_diagnostics.json)
- [tasks/3.19-frane/research/zou47-audit-0200.json](../../tasks/3.19-frane/research/zou47-audit-0200.json)
- [tasks/3.19-frane/research/zou47-audit-0224.json](../../tasks/3.19-frane/research/zou47-audit-0224.json)
- [tasks/3.19-frane/research/zou47-audit-0244.json](../../tasks/3.19-frane/research/zou47-audit-0244.json)
- [tasks/3.19-frane/research/zou47-audit-0304.json](../../tasks/3.19-frane/research/zou47-audit-0304.json)
- [tasks/3.19-frane/research/zou47-audit-0322.json](../../tasks/3.19-frane/research/zou47-audit-0322.json)
- [tasks/3.19-frane/research/zou47-audit-0346.json](../../tasks/3.19-frane/research/zou47-audit-0346.json)
- [tasks/3.19-frane/research/zou47-audit-0424.json](../../tasks/3.19-frane/research/zou47-audit-0424.json)
- [tasks/3.19-frane/research/zou47-audit-0510.json](../../tasks/3.19-frane/research/zou47-audit-0510.json)
- [tasks/3.19-frane/research/zou47-audit-0608.json](../../tasks/3.19-frane/research/zou47-audit-0608.json)
- [tasks/3.19-frane/research/zou47-audit-0658.json](../../tasks/3.19-frane/research/zou47-audit-0658.json)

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
