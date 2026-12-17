# 1.8 · Rank segmentation quality

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L139-L158) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P0 · medium effort · Replayed gain

Rank competing segmentation masks without labels at prediction time and flag suspicious regions for inspection.

[Baseline](../../tasks/1.8-fabijan/baseline) · [Solutions](../../tasks/1.8-fabijan/solutions) · [Data](../../tasks/1.8-fabijan/data) · [Research](../../tasks/1.8-fabijan/research) · [bio-seg notes](../../shared/bio-seg/BASELINE.md)

**Local evidence** · 73/169 → 83/169 correct on public lamella images. Unseen set unscored.

Ranking by clusters of differing pixels gained 49 hits and lost 39 against variance. The paired test gave p = 0.337. The selected pair excluded the answer 65 times and ranking missed another 21. In a separate review-window test on 75 public frames, the vote model captured 17,061 differing pixels versus 16,009 for disagreement alone. Both touched the same 39 frames. One of three batches contributed 827 of the 1,052 extra pixels. Actual corrections were not measured. Independent local replay (synthetic diagnostic). Batch selection reduced unreviewed pixel errors by 6.15% against C0 and passed the safeguards. Independent synthetic check. Batch selection reached errors in 337 of 384 frames against 342 for the per-frame method. It missed more frames on all three panels. Independent synthetic check. Remaining errors fell by 7.34% overall, but frames without injected patches lost 2.59 pixels per frame on average. The paired 95% interval was 1.01 to 4.51 extra errors. Independent synthetic replay. Region selection missed 10 of 1,066 nonempty cases versus 11 for residual selection. It missed a new case where residual captured all 144 wrong pixels. None of six conditions showed a statistically reliable adjusted gain. Synthetic replay recovered one of 19 residual misses. All 18 remaining misses involved 12 by 12 injections. Anchoring missed five cases recovered by the region rule. Weak preserved every nonempty region hit, but missed one injected patch touched by region. The one-box minimum of 240.82 uncaptured pixels exceeds the tenfold target of 98.32.

Last review [01](../../archive/swarm/karla-reports/reviews/01.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

Pick the proofread mask out of four on each published SEM image. Save predictions before joining the key. Report top-choice accuracy and check invariance to candidate order.

## Data and access

The 1.07 GB lamella archive contains 169 labelled development cases. Organizers retain a second 169. The 47 cryoET and 20 CT volumes are separate benchmarks with few labels.

## Reproduction

From bio-seg with local data, run python3 -I scripts/lamella_baseline.py dl_lamella for the 73-hit control. Review 01 documents the 83-hit rule and 4,056 candidate permutations.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.8 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Measure how often each proposal set contains the proofread mask before tuning its ranking.
2. Compare directional edit evidence against symmetric differences using old and new rankings at equal cost.
3. Report recovered and lost cases by batch, rerun permutation checks and freeze before any independent test.

## Delivery requirements

Provide full rankings, local error maps and a review priority rule. State exactly which 2D and 3D collections were evaluated.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
