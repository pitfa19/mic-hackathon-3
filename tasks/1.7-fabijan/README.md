# 1.7 · Align X-ray and electron volumes

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L118-L137) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P1 · high effort · Preliminary

Find corresponding regions in cryogenic X-ray and electron tomograms and align them in three dimensions.

[Baseline](../../tasks/1.7-fabijan/baseline) · [Solutions](../../tasks/1.7-fabijan/solutions) · [Data](../../tasks/1.7-fabijan/data) · [Research](../../tasks/1.7-fabijan/research) · [registration notes](../../shared/registration/BASELINE.md) · [Shared registration](../../shared/registration/scripts/rfi_match.py)

**Local evidence** · No verified 3D placement on organizer data. On three real 2D slab pairs the original matched 0/3. Both magnitude matching and a deliberately displaced control matched 2/3.

The first planar baseline ran on the M5 laptop, followed by planar comparisons on Karla and archive and fixture checks coordinated on the mini. The synthetic translation experiment reduced mean error from 0.795 to 0.066 voxels on 56 cases. Historical team plans restricted workers to headers, prohibited image decoding or downloads, capped starts and compute time, and used synthetic improvement targets and a 400 ms limit. Those restrictions belonged to individual runs. The organizers ask for real cross-modal 3D correspondence and quantified confidence.

[Current restart brief](../../tasks/1.7-fabijan/RESTART.md) · Pre-restart review [06](../../archive/swarm/karla-reports/reviews/06.md) · blocked or inconclusive.

## Scoring

The RFI starter applies a 3D transform, then compares projected central depth bands using structural similarity and absolute difference. Its example expects an affine matrix per higher-resolution volume. Report the quality and confidence of each placement. A correct slab label alone leaves its position and depth open.

## Data and access

All six organizer ZIPs from Zenodo 25072419, 25104872 and 25104929 are present on Karla. The public cache contains the three X-ray volumes, three X-ray mosaics and three electron search maps. All three of those ZIPs matched the publisher MD5 and passed a fresh ZIP integrity check. Slabs 10, 11 and 15 contain 10, 23 and 18 electron volume entries. Their current file sizes match the earlier verified transfer receipts. See data/karla-inventory.json for the six paths and checks. The old HTTP 403 concerned a download attempt and no longer describes data availability. Position 023 has identical SHA-256 in slabs 11 and 15. Preserve both archive entries and flag its physical slab assignment as unresolved.

## Reproduction

Use data/karla-inventory.json to locate the six archives. To replay only the archived planar baseline, run python3 scripts/rfi_match.py 1.7 from the registration folder with the six organizer TIFFs restored. The previous synthetic and inventory results remain linked under research.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.7 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Run real 3D placement on Karla for all distinct electron volumes and retain both archive paths for Position 023.
2. Show coverage across all three slabs and compare the strongest and most ambiguous placements with wrong-depth controls in three perpendicular views.
3. Deliver the entry-level results, confidence evidence, transforms and replay commands, including unresolved cases.

## Delivery requirements

Identify corresponding regions, provide reproducible 3D alignments and quantify quality and confidence on the organizer volumes.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
