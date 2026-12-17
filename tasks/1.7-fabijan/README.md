# 1.7 · Align X-ray and electron volumes

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L118-L137) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P1 · high effort · Preliminary

Find corresponding regions in cryogenic X-ray and electron tomograms and align them in three dimensions.

[Baseline](../../tasks/1.7-fabijan/baseline) · [Solutions](../../tasks/1.7-fabijan/solutions) · [Data](../../tasks/1.7-fabijan/data) · [Research](../../tasks/1.7-fabijan/research) · [registration notes](../../shared/registration/BASELINE.md) · [Shared registration](../../shared/registration/scripts/rfi_match.py)

**Local evidence** · 2/3 planar slabs matched by both magnitude and displaced controls. No verified 3D registration.

All 51 electron volume lengths match their headers at 7.76 Å. Slabs 10, 11 and 15 have 10, 23 and 18 entries. Position 023 has matching CRC32, compressed and uncompressed lengths in slabs 11 and 15. Treat it as a possible duplicate pending byte comparison. Physical pairing is still open. The original missed all three and the orientation method chose slab 11 every time. A displaced control can retrieve the correct identity with the wrong location, so the apparent gain is inconclusive. On 56 synthetic translations, mean landmark error fell from 0.795 to 0.066 voxels with local orientation matching. Removing one influential volume reduced the gain from 12.09× to 8.62×. A shortened method achieved 6.88× on a separate panel. Physical alignment remains unverified. On synthetic mixed rotations, affine registration lowered landmark error from 0.977 to 0.655 voxels against the strongest control. Its 449 ms mean exceeded the 400 ms limit. Earlier synthetic comparisons are archived in research/public-1217/evidence.json. Boundary weighting reduced error from 0.053848 to 0.046915 voxels and rejected all 60 unrelated pairs. Its earlier tilt regression of 0.000075 voxels still blocks promotion. Residual shrinkage increased mixed and pooled error.

Last review [06](../../archive/swarm/karla-reports/reviews/06.md) · blocked or inconclusive.

## Scoring

Use transformed-volume structural similarity and absolute difference across three projected bands. Check physical alignment with independent landmarks. Slab identity alone is a weaker test.

## Data and access

Zenodo 25072419 supplied the three planar pairs. Its 3D-cryoSXT-Data.zip is listed at 55,528,476 bytes. The earlier verification report could not be confirmed on either server. The X-ray volume directories were empty and the download log recorded HTTP 403. The three electron tomography archives passed receipt size and timestamp checks.

## Reproduction

With the six planar inputs restored, run python3 scripts/rfi_match.py 1.7 from registration. Inspect the three predicted slab IDs and compare against the displaced control in the second experiment.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.7 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Locate the previously reported 3D X-ray archive and verify its checksum and the slab assignment of Position 023 before pairing volumes.
2. Establish corresponding landmarks or document the remaining validation gap.
3. Compare a 3D transform with a depth-order control, keeping all samples contributing to the 11/10/11 scored bands separate.

## Delivery requirements

Provide corresponding regions, 3D alignment transforms, quality and confidence. Include the planar failure case and original data attribution.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
