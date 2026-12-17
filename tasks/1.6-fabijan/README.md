# 1.6 · Align multiscale tomograms

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L98-L116) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md) · [Worker brief](RESTART.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Baseline

Locate each high-magnification tomogram inside a shared medium-resolution volume and measure alignment quality.

[Solutions](../../tasks/1.6-fabijan/solutions) · [Data](../../tasks/1.6-fabijan/data) · [Research](../../tasks/1.6-fabijan/research) · [registration notes](../../shared/registration/BASELINE.md) · [Shared registration](../../shared/registration/scripts/rfi_match.py)

**Local evidence** · Karla searched and independently replayed all 14 high-to-medium proposals. Its results table labels 12 supported, one partial and one unresolved under the worker’s tests.

The strongest correlation and structural similarity favored different medium depths in the partial test. Later 5.24-fold translation gains came from synthetic data. The mini validator passed 674 of 674 fresh fixture checks. Metadata-only scope, synthetic targets and start limits were historical team choices. Earlier evidence remains in the linked audit records.

[Current restart brief](../../tasks/1.6-fabijan/RESTART.md) · Pre-restart review [05](../../archive/swarm/karla-reports/reviews/05.md) · blocked or inconclusive.

## Scoring

The RFI notebook transforms the lower-resolution volume before projecting three central bands. Revision 07daee43 uses 11, 10 and 11 planes despite the brief specifying three groups of ten.

## Data and access

All four organizer archives on Karla passed the publisher MD5 checks, including the low and WARP releases. The high-to-medium results and cross-reconstruction checks cover all 14 high volumes.

## Reproduction

Use the Karla multiscale-registration project, PROGRESS.md, METHODS.md, results.csv, saved transforms and replay directory. The old 33-plane projection and synthetic tests are historical.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.6 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Review the 12 supported, one partial and one unresolved high-to-medium placements.
2. Reconcile the WARP checks and medium-to-low evidence, with controls and coordinate conventions.
3. Deliver transforms, replay and per-case limitations for both scales.

## Delivery requirements

Supply transforms, aligned images or volumes, per-pair quality and reliability estimates. Disclose dependence on the common medium.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
