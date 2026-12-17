# 1.8 · Rank segmentation quality

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L139-L158) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P0 · medium effort · Replayed gain

Score and rank all candidate segmentations within each image or volume using information available at prediction time. Flag probable errors and prioritize expert review.

[Baseline](../../tasks/1.8-fabijan/baseline) · [Solutions](../../tasks/1.8-fabijan/solutions) · [Data](../../tasks/1.8-fabijan/data) · [Research](../../tasks/1.8-fabijan/research) · [bio-seg notes](../../shared/bio-seg/BASELINE.md)

**Local evidence** · Public 2D SEM only: 73/169 baseline, 83/169 independently replayed and 86/169 in a later development run. No verified real 3D rankings or hidden-set score.

The mini produced four-way rankings and an inspection viewer. A risk queue surfaced 23 mistaken choices in 34 reviews versus 17.30 expected at random on the same exposed 2D cases. Actual corrections and time savings remain unmeasured. Two-box and 34-case review settings, evaluation caps, synthetic targets and the later aggregate-only scope were historical run choices. See the input audit for hosts, evidence and organizer clarifications.

[Current restart brief](../../tasks/1.8-fabijan/RESTART.md) · Pre-restart review [01](../../archive/swarm/karla-reports/reviews/01.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

Evaluate proofread first-choice accuracy on the public SEM set. On 3D cases with a released reference, compare the predicted order with measured mask quality per volume. Report labeled coverage and keep organizer-held performance open. Supervised training on released labels is permitted for all three datasets.

## Data and access

Karla holds the extracted 169-image SEM dataset with four masks per image, index CSVs and public key. The organizers hold a further 169 SEM cases for judging. Both 3D archives are on Karla. Vesicle cryoET has 47 volumes, 376 predictions and five references. Placenta CT has 20 volumes, 200 predictions and two references. See the input audit for paths and verification.

## Reproduction

From bio-seg with local data, run python3 -I scripts/lamella_baseline.py dl_lamella for the 73-hit control. Review 01 documents the 83-hit rule and 4,056 candidate permutations.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.8 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Review the draft brief before launching on Karla with Astra 6.2 High Fast. Cover both 3D releases first, then the 2D release, using organizer data only.

## Delivery requirements

Provide per-case quality scores and complete rankings, potential error locations and expert-review priorities. Export 3D candidate filenames best first within each ROI in CSV with the single header file.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
