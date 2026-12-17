# 2.7 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Simulation only: a contact- and tapping-mode AFM twin with a Python API, an offline page with a live force needle and 25 written checks and predictions: 19 pass, 6 fail. Two tests of diagnosing a bad scan from its images both failed.

Simulation only; nothing tested on a real instrument. The contact and tapping twin matched formulas written before the runs: contact lag error = slope x speed / gain within 3e-7, loop stability limit within 2 %, tip edge width within 3 % (contact) and 27 % (tapping), exact drift; the page equals the Python twin to 1e-13. 6 of 25 written items failed, the same 6 before and after bug fixes found by an independent review (kernel delay, Kp unit, noise, engagement; limits unchanged): tapping energy check (0.0126 vs 0.001 nN nm at the default 256 steps; 0.0009 with dt_per_period=1024, post hoc), branch classification 94.3 % vs 95 %, small-amplitude hysteresis, gain slope on a synthetic particle surface (-0.42), tapping force plateau, a wrong phase prediction, an adhesion trend. Both comparisons planned with Garcia and San Paulo (1999) failed; a finer rerun finds no steplike transition at 10, 30 or 60 nm, and an earlier 'match at 60 nm' was a cut chosen afterwards. Diagnosis failed twice, with the earlier code and not rerun: one scan 68.8 % (80 % needed), nothing wrong left alone 30 % (90 %); two scans on new surfaces 76.1 % (85 %), 43 % (90 %). Earlier replay and independent checks, kept: The correction lowered mean peak excess from 0.933 to 0.911 nN but raised mean height error from 0.034 to 0.059 nm. Each of ten seeds contributes three related observations. On four new synthetic surfaces, previous-row feedback reduced height error from 0.1250 to 0.0663 nm against equal-gain feedback. Mean peak force excess rose from 0.2404 to 0.2471 nN. The blend gave 0.0670 nm and 0.2391 nN. On nine synthetic surfaces, memory reduced height error from 0.09285 to 0.05041 nm versus slope. Two tilt settings increased peak force. Independent synthetic check. First-line prediction lost to memory on all eight seeds. Peak force rose on 12 of 16 tilt settings. Independent synthetic check. The bounded predictor produced no output after a connection timeout on charge 1761. No replay score is available for that arm. Identical histories on 24 smooth and jump pairs imply first-line and full-image error floors of 0.018512 and 0.005344 nm. Both exceed the tenfold targets.

Last review [22](../../archive/swarm/karla-reports/reviews/22.md) · negative.

## Sources for this handover

[Baseline](../../tasks/2.7-frane/baseline) · [Solutions](../../tasks/2.7-frane/solutions) · [Research](../../tasks/2.7-frane/research) · [physics-b notes](../../shared/physics-b/BASELINE.md)

- [tasks/2.7-frane/solutions/frane/README.md](../../tasks/2.7-frane/solutions/frane/README.md)
- [tasks/2.7-frane/solutions/frane/reproduce.py](../../tasks/2.7-frane/solutions/frane/reproduce.py)
- [tasks/2.7-frane/solutions/frane/results/summary_pass_fail.json](../../tasks/2.7-frane/solutions/frane/results/summary_pass_fail.json)
- [tasks/2.7-frane/solutions/frane/results/checks_tapping.json](../../tasks/2.7-frane/solutions/frane/results/checks_tapping.json)
- [tasks/2.7-frane/solutions/frane/results/checks_energy_posthoc.json](../../tasks/2.7-frane/solutions/frane/results/checks_energy_posthoc.json)
- [tasks/2.7-frane/solutions/frane/results/trends_contact.json](../../tasks/2.7-frane/solutions/frane/results/trends_contact.json)
- [tasks/2.7-frane/solutions/frane/results/trends_tapping.json](../../tasks/2.7-frane/solutions/frane/results/trends_tapping.json)
- [tasks/2.7-frane/solutions/frane/results/compare_literature.json](../../tasks/2.7-frane/solutions/frane/results/compare_literature.json)
- [tasks/2.7-frane/solutions/frane/diagnosis/README.md](../../tasks/2.7-frane/solutions/frane/diagnosis/README.md)
- [tasks/2.7-frane/solutions/frane/diagnosis/results/unseen_eval.json](../../tasks/2.7-frane/solutions/frane/diagnosis/results/unseen_eval.json)
- [tasks/2.7-frane/solutions/frane/diagnosis/results/active_eval.json](../../tasks/2.7-frane/solutions/frane/diagnosis/results/active_eval.json)
- [tasks/2.7-frane/solutions/frane/notebooks/01_afm_twin_cause_and_effect.ipynb](../../tasks/2.7-frane/solutions/frane/notebooks/01_afm_twin_cause_and_effect.ipynb)
- [shared/physics-b/BASELINE.md](../../shared/physics-b/BASELINE.md)
- [tasks/2.7-frane/baseline/src/t27_afm_twin.py](../../tasks/2.7-frane/baseline/src/t27_afm_twin.py)
- [archive/swarm/karla-reports/reviews/22.md](../../archive/swarm/karla-reports/reviews/22.md)
- [tasks/2.7-frane/research/experiments/2.7-r2.md](../../tasks/2.7-frane/research/experiments/2.7-r2.md)
- [tasks/2.7-frane/research/zou47-replay.json](../../tasks/2.7-frane/research/zou47-replay.json)
- [tasks/2.7-frane/research/zou47-audit-0224.json](../../tasks/2.7-frane/research/zou47-audit-0224.json)
- [tasks/2.7-frane/research/zou47-audit-0244.json](../../tasks/2.7-frane/research/zou47-audit-0244.json)
- [tasks/2.7-frane/research/zou47-audit-0325.json](../../tasks/2.7-frane/research/zou47-audit-0325.json)
- [tasks/2.7-frane/research/zou47-audit-0401.json](../../tasks/2.7-frane/research/zou47-audit-0401.json)
- [tasks/2.7-frane/research/zou47-audit-0444.json](../../tasks/2.7-frane/research/zou47-audit-0444.json)
- [tasks/2.7-frane/research/zou47-audit-0539.json](../../tasks/2.7-frane/research/zou47-audit-0539.json)
- [tasks/2.7-frane/research/zou47-audit-0629.json](../../tasks/2.7-frane/research/zou47-audit-0629.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 22 | [Negative](../../archive/swarm/karla-reports/reviews/22.md) | [Lessons](../../archive/swarm/karla-reports/lessons/22.md) · [Transfers](../../archive/swarm/karla-reports/transfers/22.md) · [Skills](../../archive/swarm/karla-reports/skills/22.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 2 | [Experiment](../../tasks/2.7-frane/research/experiments/2.7-r2.md) | [Ideas](../../tasks/2.7-frane/research/ideas/2.7-r2.md) · [Methods](../../tasks/2.7-frane/research/methods/2.7-r2.md) · [Papers](../../tasks/2.7-frane/research/papers/2.7-r2.md) · [Plans](../../tasks/2.7-frane/research/plans/2.7-r2.md) |
| 1 | [Experiment](../../tasks/2.7-frane/research/experiments/2.7.md) | [Ideas](../../tasks/2.7-frane/research/ideas/2.7.md) · [Methods](../../tasks/2.7-frane/research/methods/2.7.md) · [Papers](../../tasks/2.7-frane/research/papers/2.7.md) · [Plans](../../tasks/2.7-frane/research/plans/2.7.md) |

[Recovery · 2.7-2.md](../../tasks/2.7-frane/research/recovery/2.7-2.md)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
