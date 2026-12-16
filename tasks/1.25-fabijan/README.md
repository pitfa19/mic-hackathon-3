# 1.25 · Locate defects from sparse STEM samples

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L416-L433) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P1 · high effort · Negative

Find defects directly from sampled pixels and compare with reconstructing the image first.

[Baseline](../../tasks/1.25-fabijan/baseline) · [Solutions](../../tasks/1.25-fabijan/solutions) · [Data](../../tasks/1.25-fabijan/data) · [Research](../../tasks/1.25-fabijan/research) · [recon-a notes](../../shared/recon-a/BASELINE.md)

**Local evidence** · At 25% sampling, adding the sampling mask improved F1 from 0.8450 to 0.8719. Both networks reconstructed missing pixels.

On 20 held-out frames with three masks each, the mask-aware model found 304 more targets and made 152 fewer false detections. Mean localization error improved from 0.497 to 0.488 px. The earlier negative test used a different panel. Acquisition independence is unknown.

Last review [13](../../archive/swarm/karla-reports/reviews/13.md) · negative.

## Scoring

Match detections within four pixels. Compare precision, recall, F1, localization error and runtime on identical sampling masks, grouping related images.

## Data and access

107 WSe₂ images and bounding-box labels. Train on frames 1–63, validate on 69–82 and evaluate on 88–107. Gaps separate the groups. No specimen IDs were available.

## Reproduction

Follow solutions/masked/README.md for the two reconstruction controls. The coordinate replay checked all 540 cases including the classical baseline.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.25 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Compare a direct detector using only measured intensities and the binary mask with the strongest reconstruction control on identical masks.

## Delivery requirements

Provide a notebook with sampling masks, direct and reconstruction results, timing, localization and failure examples.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
