# 1.6 · Align multiscale tomograms

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L98-L116) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Baseline

Locate each high-magnification tomogram inside a shared medium-resolution volume and measure alignment quality.

[Solutions](../../tasks/1.6-fabijan/solutions) · [Data](../../tasks/1.6-fabijan/data) · [Research](../../tasks/1.6-fabijan/research) · [registration notes](../../shared/registration/BASELINE.md) · [Shared registration](../../shared/registration/scripts/rfi_match.py)

**Local evidence** · One real high volume was compared against 33 of 150 medium planes in a historical projection test. No verified real 3D placement or organizer score for the 14 volumes.

The strongest correlation and structural similarity favored different medium depths in the partial test. Later 5.24-fold translation gains came from synthetic data. The mini validator passed 674 of 674 fresh fixture checks. Metadata-only scope, synthetic targets and start limits were historical team choices. Earlier evidence remains in the linked audit records.

[Current restart brief](../../tasks/1.6-fabijan/RESTART.md) · Pre-restart review [05](../../archive/swarm/karla-reports/reviews/05.md) · blocked or inconclusive.

## Scoring

The RFI notebook transforms the lower-resolution volume before projecting three central bands. Revision 07daee43 uses 11, 10 and 11 planes despite the brief specifying three groups of ten.

## Data and access

The organizer lists one low, one medium and 14 high reconstructions in two families. Karla holds the IsoNet medium and high archives, 64.33 GB combined, previously verified against publisher checksums. The full IsoNet low and WARP archives were not located in the Karla project inventory. The medium grid is 1122 by 1122 by 150 at 40 angstroms. The 14 high grids are 552 by 552 by 68 at 11 angstroms.

## Reproduction

The historical projection test uses python3 scripts/rfi_match.py 1.6 from registration with local MRC files. It cannot reproduce the full 3D scorer. The complete medium volume is under data/et_med_full and a truncated 33-plane copy under data/et_med. Average each error series in research/public-1217/evidence.json separately for validation and holdout.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.6 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Fetch the two remaining organizer archives and verify their checksums on Karla.
2. Attempt all 14 high-to-medium registrations, replay transforms and show the strongest and weakest candidates with displaced controls.
3. Check WARP and the medium-to-low link. Deliver a status and evidence for each case, including unresolved placements.

## Delivery requirements

Supply transforms, aligned images or volumes, per-pair quality and reliability estimates. Disclose dependence on the common medium.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
