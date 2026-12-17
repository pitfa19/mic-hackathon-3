# 1.2 · Fill missing scan lines

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L16-L34) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md) · [Worker brief](RESTART.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P0 · medium effort · Replayed gain

Reconstruct missing SICM measurements, quantify uncertainty and compare fixed and adaptive line selection on real sequences.

[Baseline](../../tasks/1.2-fabijan/baseline) · [Solutions](../../tasks/1.2-fabijan/solutions) · [Results](../../tasks/1.2-fabijan/results) · [Data](../../tasks/1.2-fabijan/data) · [Research](../../tasks/1.2-fabijan/research) · [recon-a notes](../../shared/recon-a/BASELINE.md)

**Local evidence** · Karla reproduced the full-archive linear baseline of 37.88 dB on 590 images at 25% random missing rows. The first review reports development results separately on 144 images and reserves 123 images by acquisition.

On 31 frames in eight historically exposed sequences at 75% measured rows, adaptive scheduling raised error by 2.65% with local reconstruction and lowered it by 14.14% with temporal reconstruction. The earlier smoothing gain on 24 images came with worse texture. The 250 ms cutoff, synthetic targets and run caps applied to earlier experiments.

[Current restart brief](../../tasks/1.2-fabijan/RESTART.md) · Pre-restart review [01](../../archive/swarm/karla-reports/reviews/01.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

Measure error, peak signal-to-noise ratio (PSNR), structural similarity and correlation on missing pixels. Preserve measured pixels and check calibration, texture and scan cost.

## Data and access

Karla holds the complete organizer release, 590 image entries in Zenodo 24306933. Use the organizer starter kit and its masks. Group related acquisitions across splits and identify duplicates. RESTART.md records the archive path and checksum.

## Reproduction

For the full-archive baseline, average the 590 per-image scores in results/fill12/psnr_lin25_all.json. For the historical schedule comparisons, inspect review-1.2/audit.json in the mini execution-20261217T1059Z run. Use the organizer evaluator for the restart.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.2 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Use the first development review and compare fixed and adaptive schedules at equal scan cost.
2. Evaluate uncertainty and previous-frame reconstruction on grouped acquisitions.
3. Replay the frozen package on held-out acquisitions.

## Delivery requirements

Provide runnable software, reconstructed images, uncertainty maps, a next-frame policy, held-out acquisition results and scan-cost curves from the organizer SICM release.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
