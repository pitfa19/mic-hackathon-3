# 1.25 · Locate defects from sparse STEM samples

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L416-L433) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Done** · [Fabijan](../../team/FABIJAN.md) · P1 · high effort · Negative

Find defects directly from sampled pixels and compare with reconstructing the image first.

[Baseline](../../tasks/1.25-fabijan/baseline) · [Solutions](../../tasks/1.25-fabijan/solutions) · [Data](../../tasks/1.25-fabijan/data) · [Research](../../tasks/1.25-fabijan/research) · [recon-a notes](../../shared/recon-a/BASELINE.md)

**Local evidence** · At 25% sampling, direct detection scored 0.8710 F1 versus 0.8719 for mask-aware reconstruction. No clear accuracy or speed gain.

Direct detection used measured values and their locations without filling gaps. Across 20 frames with three masks each, it produced 114 fewer false alarms but missed 103 more defects. Median time was 16.50 vs 15.79 ms on an RTX A6000. The paired 95% interval for the F1 difference was −0.0040 to +0.0019. This was a follow-up on previously scored frames with one training seed. Synthetic selective second-pass loss was 0.13158 versus 0.11567 for always running the second pass. Keep the always-on control for this comparison. Independent synthetic check. The trigger saved 20.96 ms but missed 471 defects against 436 with reconstruction always on. In a separate acquisition test, staggered lines increased loss at all six angles with both detectors. Independent synthetic check. The width rule reduced precision, recall and F1. Separately, adaptive peak counts reduced recall to 78.60% against 80.84% and 83.54% for fixed counts. Earlier latency checks failed. Independent synthetic check. The worst orientation was 45 degrees for every method. At that angle the loss rose from 0.20110 with 150 fixed candidates to 0.20299 with negative extrema. Independent synthetic check. Centroid matching found 3,108 targets versus 3,105 for always-on reconstruction. Replay passed, but the earlier timing failure still blocks promotion. Independent synthetic check. Agreement reranking increased worst-orientation loss from 0.21040 to 0.22121. The fixed prediction count rules out a tenfold gain on this panel. Independent synthetic check. Vector matching reproduced every centroid coordinate on 24 fields. F1 fell from 0.852151 for always to 0.851840. The mean runtime saving was inconclusive and width was faster. Independent synthetic check. With 20% sampling, conditional reranking found 1,427 matches at 45 degrees versus 1,453 for unchanged ranking. All methods were weakest there. Independent synthetic replay. Stable raised F1 from 0.85504 to 0.85927 but took 2.446 ms longer. In a separate fixed-count test, preserving distance reduced 45° misses from 341 to 337 with an inconclusive interval. Directional bracketing missed 366 of 1,780 defects at 45 degrees versus 370 with fixed ranking. The paired interval included zero. Synthetic replay. Exit improved mean F1 by 0.000824 against stable. The paired interval crossed zero and narrow-field accuracy fell. Synthetic hybrid ranking gained 77 pooled hits against fixed but increased 45-degree misses from 341 to 364. Directional had 335. Review 122 found 368 misses at 45 degrees versus 343 with fixed ranking. Review 121 found lower F1 and 4.64 ms more latency than exit.

Last review [13](../../archive/swarm/karla-reports/reviews/13.md) · negative.

## Scoring

Match detections within four pixels. Compare precision, recall, F1, localization error and runtime on identical sampling masks, grouping related images.

## Data and access

107 WSe₂ images and bounding-box labels. Train on frames 1–63, validate on 69–82 and evaluate on 88–107. Gaps separate the groups. No specimen IDs were available.

## Reproduction

Open solutions/direct/comparison.ipynb to recompute scores from frame counts and inspect failure cases. The README documents the frozen checkpoints and coordinate replay. All 720 cases were checked independently.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.25 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Repeat on unseen acquisition sequences with multiple training seeds and a predefined tolerance for accuracy loss.

## Delivery requirements

The notebook compares direct detection, two reconstruction networks and a classical control at 10%, 25% and 50% sampling. Local comparison complete. No official evaluation or submission.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
