# 1.7 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

2/3 planar slabs matched by both magnitude and displaced controls. No verified 3D registration.

The original missed all three and the orientation method chose slab 11 every time. A displaced control can retrieve the correct identity with the wrong location, so the apparent gain is inconclusive. On 56 synthetic translations, mean landmark error fell from 0.795 to 0.066 voxels with local orientation matching. Removing one influential volume reduced the gain from 12.09× to 8.62×. A shortened method achieved 6.88× on a separate panel. Physical alignment remains unverified. On synthetic mixed rotations, affine registration lowered landmark error from 0.977 to 0.655 voxels against the strongest control. Its 449 ms mean exceeded the 400 ms limit. Independent synthetic check. Folding achieved 28.27 times lower mean distance than affine on this panel. Both controls failed on the same four mixed pairs. Folding lost in each nonmixed regime and failed projection checks on earlier panels. Withhold it. Independent synthetic check. Two updates lowered mean landmark error to 0.0514 voxels but increased error on still and tilted pairs. A single rejected mixed pair dominated the gain against affine. No physical alignment claim. Independent synthetic check. Rigid alignment reduced mean landmark error from 0.056464 to 0.054299 voxels against two updates. On tilted pairs its mean error was 0.040790 versus 0.037860 for affine, failing the tilt requirement. Independent synthetic check. Mean error fell from 0.05595 to 0.05346 voxels versus rigid alignment. The paired 95% interval for the reduction was 0.00085 to 0.00449 voxels. All 24 mixed cases tied. Zero false accepts in five unrelated pairs still allows a one-sided 95% upper rate of 45.1%. Independent synthetic replay. Boundary reduced error from 0.053848 to 0.046915 voxels and rejected all 60 nulls. The earlier tilt regression of 0.000075 voxels still blocks promotion. Synthetic replay. Residual shrinkage increased mixed and pooled error. Keep boundary weighting. Review 121 rejected all 60 nulls. The update left all 24 mixed rotations unchanged.

Last review [06](../../archive/swarm/karla-reports/reviews/06.md) · blocked or inconclusive.

## Sources for this handover

[Baseline](../../tasks/1.7-fabijan/baseline) · [Solutions](../../tasks/1.7-fabijan/solutions) · [Data](../../tasks/1.7-fabijan/data) · [Research](../../tasks/1.7-fabijan/research) · [registration notes](../../shared/registration/BASELINE.md) · [Shared registration](../../shared/registration/scripts/rfi_match.py)

- [shared/registration/BASELINE.md](../../shared/registration/BASELINE.md)
- [shared/registration/scripts/rfi_match.py](../../shared/registration/scripts/rfi_match.py)
- [tasks/1.7-fabijan/research/recovery/1.7-2.md](../../tasks/1.7-fabijan/research/recovery/1.7-2.md)
- [tasks/1.7-fabijan/research/experiments/1.7-r2.md](../../tasks/1.7-fabijan/research/experiments/1.7-r2.md)
- [tasks/1.7-fabijan/research/methods/1.7-r3.md](../../tasks/1.7-fabijan/research/methods/1.7-r3.md)
- [archive/swarm/karla-reports/Selection.md](../../archive/swarm/karla-reports/Selection.md)
- [tools/public_inputs.json](../../tools/public_inputs.json)
- [tools/verify_input.py](../../tools/verify_input.py)
- [tasks/1.7-fabijan/research/zou47-reconstruction.json](../../tasks/1.7-fabijan/research/zou47-reconstruction.json)
- [tasks/1.7-fabijan/research/zou47-audit-0224.json](../../tasks/1.7-fabijan/research/zou47-audit-0224.json)
- [tasks/1.7-fabijan/research/zou47-audit-0244.json](../../tasks/1.7-fabijan/research/zou47-audit-0244.json)
- [tasks/1.7-fabijan/research/zou47-audit-0304.json](../../tasks/1.7-fabijan/research/zou47-audit-0304.json)
- [tasks/1.7-fabijan/research/zou47-audit-0333.json](../../tasks/1.7-fabijan/research/zou47-audit-0333.json)
- [tasks/1.7-fabijan/research/zou47-audit-0405.json](../../tasks/1.7-fabijan/research/zou47-audit-0405.json)
- [tasks/1.7-fabijan/research/zou47-audit-0444.json](../../tasks/1.7-fabijan/research/zou47-audit-0444.json)
- [tasks/1.7-fabijan/research/zou47-audit-0539.json](../../tasks/1.7-fabijan/research/zou47-audit-0539.json)
- [tasks/1.7-fabijan/research/zou47-audit-0652.json](../../tasks/1.7-fabijan/research/zou47-audit-0652.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 06 | [Blocked or inconclusive](../../archive/swarm/karla-reports/reviews/06.md) | [Lessons](../../archive/swarm/karla-reports/lessons/06.md) · [Transfers](../../archive/swarm/karla-reports/transfers/06.md) · [Skills](../../archive/swarm/karla-reports/skills/06.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 3 | No report | [Ideas](../../tasks/1.7-fabijan/research/ideas/1.7-r3.md) · [Methods](../../tasks/1.7-fabijan/research/methods/1.7-r3.md) · [Papers](../../tasks/1.7-fabijan/research/papers/1.7-r3.md) · [Plans](../../tasks/1.7-fabijan/research/plans/1.7-r3.md) |
| 2 | [Experiment](../../tasks/1.7-fabijan/research/experiments/1.7-r2.md) | [Ideas](../../tasks/1.7-fabijan/research/ideas/1.7-r2.md) · [Methods](../../tasks/1.7-fabijan/research/methods/1.7-r2.md) · [Papers](../../tasks/1.7-fabijan/research/papers/1.7-r2.md) · [Plans](../../tasks/1.7-fabijan/research/plans/1.7-r2.md) |
| 1 | [Experiment](../../tasks/1.7-fabijan/research/experiments/1.7.md) | [Ideas](../../tasks/1.7-fabijan/research/ideas/1.7.md) · [Methods](../../tasks/1.7-fabijan/research/methods/1.7.md) · [Papers](../../tasks/1.7-fabijan/research/papers/1.7.md) · [Plans](../../tasks/1.7-fabijan/research/plans/1.7.md) |

[Recovery · 1.7-2.md](../../tasks/1.7-fabijan/research/recovery/1.7-2.md)

## Candidate methods, including untested ideas

[m-S2-14 · 87](../../archive/swarm/methods.jsonl#L87) · [m-S2-15 · 88](../../archive/swarm/methods.jsonl#L88) · [m-S2-16 · 89](../../archive/swarm/methods.jsonl#L89) · [m-S2-17 · 90](../../archive/swarm/methods.jsonl#L90) · [m-S2-18 · 91](../../archive/swarm/methods.jsonl#L91)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
