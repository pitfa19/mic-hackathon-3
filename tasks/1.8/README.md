# 1.8 · Rank segmentation quality

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L139-L158) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · Unassigned · P0 · medium effort · Replayed gain

Rank competing segmentation masks without labels at prediction time and flag suspicious regions for inspection.

**Local evidence** · 73/169 → 83/169 correct on public lamella images. Unseen set unscored.

Ranking by clusters of differing pixels gained 49 hits and lost 39 against variance. The paired test gave p = 0.337. The selected pair excluded the answer 65 times and ranking missed another 21.

Last review [01](../../swarm/karla-reports/reviews/01.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

Pick the proofread mask out of four on each published SEM image. Save predictions before joining the key. Report top-choice accuracy and check invariance to candidate order.

## Data and access

The 1.07 GB lamella archive contains 169 labelled development cases. Organizers retain a second 169. The 47 cryoET and 20 CT volumes are separate benchmarks with few labels.

## Reproduction

From bio-seg with local data, run python3 -I scripts/lamella_baseline.py dl_lamella for the 73-hit control. Review 01 documents the 83-hit rule and 4,056 candidate permutations.

[bio-seg code](../../bio-seg) · [Baseline](../../bio-seg/BASELINE.md)

## Next tests after restart

1. Measure how often each proposal set contains the proofread mask before tuning its ranking.
2. Compare directional edit evidence against symmetric differences using old and new rankings at equal cost.
3. Report recovered and lost cases by batch, rerun permutation checks and freeze before any independent test.

## Delivery requirements

Provide full rankings, local error maps and a review priority rule. State exactly which 2D and 3D collections were evaluated.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
