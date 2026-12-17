# 1.6 · Align multiscale tomograms

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L98-L116) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Baseline

Locate each high-magnification tomogram inside a shared medium-resolution volume and measure alignment quality.

[Solutions](../../tasks/1.6-fabijan/solutions) · [Data](../../tasks/1.6-fabijan/data) · [Research](../../tasks/1.6-fabijan/research) · [registration notes](../../shared/registration/BASELINE.md) · [Shared registration](../../shared/registration/scripts/rfi_match.py)

**Local evidence** · Only 33/150 medium planes in the historical projection test. No verified 3D result.

The best image correlation and structural similarity came from different depths in a truncated volume. None of the 14 high volumes provides independent evidence about a second medium specimen. Synthetic replay recovered all 48 poses. Each comparison with the two closest controls rested on two groups out of 24, with uncertainty reaching zero gain. Independent synthetic off-grid replay reduced mean corner error from 5.869 to 0.201 voxels across 72 volumes. The candidate searched more angles. Real registration remains unverified. Independent synthetic check. Angular refinement cut corner error by 28.6% against grid search. All three methods missed the same five corrupted translations. Independent synthetic check. Voting reduced translation misses from seven to six. Evidence for an improvement was inconclusive. Independent synthetic check. Forward ranking corrected seven of ten corrupted translation misses. One remaining error grew from 9.994 to 16.016. The paired interval still included zero. Independent synthetic check. Refinement recovered all five shifts missed by sweep. Every true shift was available on replay. Five of six earlier misses lacked the true proposal, and the first panel lost one correct shift. On synthetic replay, gradient proposals lost one corrupted translation. Six intensity proposals retained lower mean error. Plane voting changed 71 of 144 shortlists but never won. All three wrong translations had a correct alternative on the list.

Last review [05](../../archive/swarm/karla-reports/reviews/05.md) · blocked or inconclusive.

## Scoring

The RFI notebook transforms the lower-resolution volume before projecting three central bands. Revision 07daee43 uses 11, 10 and 11 planes despite the brief specifying three groups of ten.

## Data and access

One pair is on Fabijan’s laptop under registration/data. High ts_007 is 552×552×68 at 11 Å and medium ts_014 is 1122×1122×150 at 40 Å. Both file sizes equal their header dimensions. Publisher checksums cover the archives only, so the extracted members are unchecked against them. The other 13 high volumes were absent from the laptop check. On Karla, the medium and high archives passed publisher MD5 checks at 23,231,356,370 and 41,101,255,760 bytes. The archive check did not inspect individual volumes.

## Reproduction

The historical projection test uses python3 scripts/rfi_match.py 1.6 from registration with local MRC files. It cannot reproduce the full 3D scorer. The complete medium volume is under data/et_med_full and a truncated 33-plane copy under data/et_med.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.6 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Confirm the scorer’s exact bands and exclude their full resampling footprint from fitting.
2. Fit a physical-scale transform for ts_007 inside the complete ts_014 volume and compare it with a displaced control.
3. Check the verified archives against the expected member list before evaluating individual volumes within the storage cap.

## Delivery requirements

Supply transforms, aligned images or volumes, per-pair quality and reliability estimates. Disclose dependence on the common medium.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
