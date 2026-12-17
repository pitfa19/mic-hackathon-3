# 1.5 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Static curvature led at 108.19 RMSE vs 116.89 with early timing features on 420 optical pixels.

Adding timing features hurt overall despite 216 individual wins. The final spatial block drove the largest loss. The historical positive fit used a shift chosen across the whole field and interpolated targets. In a separate test, affine registration lowered synthetic error from 45.03 to 39.81 but raised final-strip RMSE from 80.88 to 86.30 on 70 previously exposed optical centers. This exceeded the 5% regression limit. Keep the bandwise reference for this comparison. Local alignment reduced synthetic error from 38.046 to 31.818 against bandwise alignment across 24 scenes. Error increased 1.51% on hidden edge jumps. This comparison does not change the measured optical baseline. Independent synthetic check. Shrinkage reduced hidden-jump error from 55.915 to 52.580. Uniform-motion error rose 5.37% against bands, exceeding the 5% allowance. Withhold shrinkage. Independent synthetic check. The 3.75% cap passed all guards and reduced error from 29.491 to 29.193 against local alignment. The 7.5% cap reached 28.949 but exceeded the earlier uniform-motion limit. Start 509 remains a failed verification with independently checked measurements. Independent synthetic check. Adaptive brightness reduced hidden-jump error from 50.55 to 50.19 versus the 7.5% cap, but pooled error rose from 30.47 to 30.71. The cap won 17 of 24 scenes. Independent synthetic check. Strip correction lost to both fixed caps. Its pooled loss exceeded the stronger cap by 0.540 and its jump loss by 2.177. Independent synthetic replay. Hedge reduced error from 31.4328 to 31.2593. Uniform error rose 2.07% against bands on replay, within the 5% allowance. Both earlier panels exceeded it. Synthetic replay. Pooling won 19 of 24 scenes against hedge, reducing final-strip root mean squared error from 32.7303 to 32.4189. In review 121, 29 vetoes changed none of the 72 predictions against pooling.

Last review [26](../../archive/swarm/karla-reports/reviews/26.md) · negative.

## Sources for this handover

[Baseline](../../tasks/1.5-fabijan/baseline) · [Solutions](../../tasks/1.5-fabijan/solutions) · [Data](../../tasks/1.5-fabijan/data) · [Research](../../tasks/1.5-fabijan/research) · [registration notes](../../shared/registration/BASELINE.md)

- [shared/registration/BASELINE.md](../../shared/registration/BASELINE.md)
- [tasks/1.5-fabijan/baseline/scripts/uw_baseline.py](../../tasks/1.5-fabijan/baseline/scripts/uw_baseline.py)
- [archive/swarm/karla-reports/reviews/26.md](../../archive/swarm/karla-reports/reviews/26.md)
- [tasks/1.5-fabijan/research/experiments/1.5-r2.md](../../tasks/1.5-fabijan/research/experiments/1.5-r2.md)
- [tasks/1.5-fabijan/research/experiments/1.5-r3.md](../../tasks/1.5-fabijan/research/experiments/1.5-r3.md)
- [tasks/1.5-fabijan/solutions/scripts/pl15.py](../../tasks/1.5-fabijan/solutions/scripts/pl15.py)
- [tools/public_inputs.json](../../tools/public_inputs.json)
- [tools/verify_input.py](../../tools/verify_input.py)
- [tasks/1.5-fabijan/research/zou47-reconstruction.json](../../tasks/1.5-fabijan/research/zou47-reconstruction.json)
- [tasks/1.5-fabijan/research/zou47-audit-0224.json](../../tasks/1.5-fabijan/research/zou47-audit-0224.json)
- [tasks/1.5-fabijan/research/zou47-audit-0244.json](../../tasks/1.5-fabijan/research/zou47-audit-0244.json)
- [tasks/1.5-fabijan/research/zou47-audit-0304.json](../../tasks/1.5-fabijan/research/zou47-audit-0304.json)
- [tasks/1.5-fabijan/research/zou47-audit-0333.json](../../tasks/1.5-fabijan/research/zou47-audit-0333.json)
- [tasks/1.5-fabijan/research/zou47-audit-0405.json](../../tasks/1.5-fabijan/research/zou47-audit-0405.json)
- [tasks/1.5-fabijan/research/zou47-audit-0444.json](../../tasks/1.5-fabijan/research/zou47-audit-0444.json)
- [tasks/1.5-fabijan/research/zou47-audit-0539.json](../../tasks/1.5-fabijan/research/zou47-audit-0539.json)
- [tasks/1.5-fabijan/research/zou47-audit-0652.json](../../tasks/1.5-fabijan/research/zou47-audit-0652.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 26 | [Negative](../../archive/swarm/karla-reports/reviews/26.md) | [Lessons](../../archive/swarm/karla-reports/lessons/26.md) · [Transfers](../../archive/swarm/karla-reports/transfers/26.md) · [Skills](../../archive/swarm/karla-reports/skills/26.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 3 | [Experiment](../../tasks/1.5-fabijan/research/experiments/1.5-r3.md) | [Ideas](../../tasks/1.5-fabijan/research/ideas/1.5-r3.md) · [Methods](../../tasks/1.5-fabijan/research/methods/1.5-r3.md) · [Papers](../../tasks/1.5-fabijan/research/papers/1.5-r3.md) · [Plans](../../tasks/1.5-fabijan/research/plans/1.5-r3.md) |
| 2 | [Experiment](../../tasks/1.5-fabijan/research/experiments/1.5-r2.md) | [Ideas](../../tasks/1.5-fabijan/research/ideas/1.5-r2.md) · [Methods](../../tasks/1.5-fabijan/research/methods/1.5-r2.md) · [Papers](../../tasks/1.5-fabijan/research/papers/1.5-r2.md) · [Plans](../../tasks/1.5-fabijan/research/plans/1.5-r2.md) |
| 1 | [Experiment](../../tasks/1.5-fabijan/research/experiments/1.5.md) | [Ideas](../../tasks/1.5-fabijan/research/ideas/1.5.md) · [Methods](../../tasks/1.5-fabijan/research/methods/1.5.md) · [Papers](../../tasks/1.5-fabijan/research/papers/1.5.md) · [Plans](../../tasks/1.5-fabijan/research/plans/1.5.md) |

[Recovery · 1.5-2.md](../../tasks/1.5-fabijan/research/recovery/1.5-2.md)

## Candidate methods, including untested ideas

[m-S1-02 · 2](../../archive/swarm/methods.jsonl#L2) · [m-S1-06 · 6](../../archive/swarm/methods.jsonl#L6) · [m-S1-08 · 8](../../archive/swarm/methods.jsonl#L8) · [m-S1-09 · 9](../../archive/swarm/methods.jsonl#L9) · [m-S1-10 · 10](../../archive/swarm/methods.jsonl#L10) · [m-S1-11 · 11](../../archive/swarm/methods.jsonl#L11) · [m-P1L-02 · 162](../../archive/swarm/methods.jsonl#L162) · [m-P1L-07 · 167](../../archive/swarm/methods.jsonl#L167)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
