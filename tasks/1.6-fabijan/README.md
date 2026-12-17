# 1.6 · Align multiscale tomograms

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L98-L116) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md) · [Worker brief](RESTART.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Preliminary

Locate each high-magnification tomogram inside a shared medium-resolution volume and measure alignment quality.

[Solutions](../../tasks/1.6-fabijan/solutions) · [Data](../../tasks/1.6-fabijan/data) · [Research](../../tasks/1.6-fabijan/research) · [registration notes](../../shared/registration/BASELINE.md) · [Shared registration](../../shared/registration/scripts/rfi_match.py)

**Local evidence** · All 14 high-to-medium placements were attempted on Karla and their published RFI evaluator scores reproduced exactly. The worker classified 12 as supported, TS008 as partial and TS006 as unresolved.

Mean native SSIM was 0.07908 for the proposals, 0.06987 for the fixed baseline and 0.09924 for competing locations. Competitors won on SSIM in 11 of 14 cases while WARP correlation favored the proposal over both controls in 13 of 14. The four difficult cases averaged 0.06090 versus 0.06108 for the baseline. TS008 had 28.4% overlap and TS006 had 35.4%. Medium-to-low refinements disagreed by 275 nm in depth. Earlier metadata-only scope, synthetic targets and start limits were internal.

[Current restart brief](../../tasks/1.6-fabijan/RESTART.md) · Pre-restart review [05](../../archive/swarm/karla-reports/reviews/05.md) · blocked or inconclusive.

## Scoring

The RFI notebook transforms the lower-resolution volume before projecting three central bands. Revision 07daee43 uses 11, 10 and 11 planes despite the brief specifying three groups of ten.

## Data and access

All four organizer archives on Karla passed the publisher MD5 checks, including the low and WARP releases. The high-to-medium results and cross-reconstruction checks cover all 14 high volumes.

## Reproduction

On Karla use REPORT.md, results.csv, saved transforms and replay files in multiscale-registration. All 421 manifest entries verified and two builds of task-1.6-registration.tar.gz were byte-identical.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.6 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Follow-up acknowledged on Karla CPU with personal Codex Astra 6.2 High Fast. Compare competing TS006 placements on held-back landmarks and replay all 14 scans. Return the first review to Fabijan.

## Delivery requirements

Private delivery bundle includes transforms, per-volume scores, controls, review views and a replay for both scales. No external submission recorded.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
