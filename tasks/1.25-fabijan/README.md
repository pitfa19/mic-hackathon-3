# 1.25 · Locate defects from sparse STEM samples

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L416-L433) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P1 · high effort · Negative

Find defects directly from sampled pixels and compare with reconstructing the image first.

[Baseline](../../tasks/1.25-fabijan/baseline) · [Solutions](../../tasks/1.25-fabijan/solutions) · [Data](../../tasks/1.25-fabijan/data) · [Research](../../tasks/1.25-fabijan/research) · [recon-a notes](../../shared/recon-a/BASELINE.md)

**Local evidence** · At 25% sampling F1 fell from 0.415 to 0.407. At 10% it rose from 0.127 to 0.206.

The primary 25% test added 163 hits and 913 false positives. At 10% the gain repeated on extra cases. A later filter raised 25% F1 from 0.421 to 0.427 against unweighted detection but increased mean location error and removed 40 true hits.

Last review [13](../../archive/swarm/karla-reports/reviews/13.md) · negative.

## Scoring

Match detections within four pixels. Compare precision, recall, F1, localization error and runtime on identical sampling masks, grouping related images.

## Data and access

The EMSeek WSe₂ subset has 107 images and labels, about 93 MB. The reviewed panel used 40 images plus ten extra. Sequence identities are unavailable.

## Reproduction

With a complete local subset, the historical recon-a baseline is `python3 scripts/defect125.py data125/atomic_defects/WSe2`. It uses eight processes. Review 13 gives the matched panel and counts for the later comparison.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.25 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Recover candidate sites missed by both methods at fixed sampling cost.
2. Compare with interpolation and unweighted detection on the same masks without increasing location error.
3. Check the low-sampling gain on separate sequences and include reconstruction time.

## Delivery requirements

Provide a notebook with sampling masks, direct and reconstruction results, timing, localization and failure examples.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
