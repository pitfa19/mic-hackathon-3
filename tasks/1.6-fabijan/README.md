# 1.6 · Align multiscale tomograms

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L98-L116) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Baseline

Locate each high-magnification tomogram inside a shared medium-resolution volume and measure alignment quality.

[Solutions](../../tasks/1.6-fabijan/solutions) · [Data](../../tasks/1.6-fabijan/data) · [Research](../../tasks/1.6-fabijan/research) · [registration notes](../../shared/registration/BASELINE.md) · [Shared registration](../../shared/registration/scripts/rfi_match.py)

**Local evidence** · Only 33/150 medium planes in the historical projection test. No verified 3D result.

On 12 held-out synthetic translations, refinement cut mean error from 0.06052 to 0.01154 medium voxels. The 5.24× pooled gain includes 46.02× on clean cases, 4.63× at 10% noise and 3.68× at 30%. One validation case regressed and no held-out case did. The noise calculation bounds root mean square error under model assumptions. It cannot prove a lower limit on mean distance. The best image correlation and structural similarity came from different depths in a truncated volume. None of the 14 high volumes provides independent evidence about a second medium specimen. Synthetic replay recovered all 48 poses. Each comparison with the two closest controls rested on two groups out of 24, with uncertainty reaching zero gain. Independent synthetic off-grid replay reduced mean corner error from 5.869 to 0.201 voxels across 72 volumes. The candidate searched more angles. Real registration remains unverified. Independent synthetic check. Angular refinement cut corner error by 28.6% against grid search. All three methods missed the same five corrupted translations. Independent synthetic check. Voting reduced translation misses from seven to six. Evidence for an improvement was inconclusive. Independent synthetic check. Forward ranking corrected seven of ten corrupted translation misses. One remaining error grew from 9.994 to 16.016. The paired interval still included zero. Independent synthetic check. Refinement recovered all five shifts missed by sweep. Every true shift was available on replay. Five of six earlier misses lacked the true proposal, and the first panel lost one correct shift. On synthetic replay, gradient proposals lost one corrupted translation. Six intensity proposals retained lower mean error. Plane voting changed 71 of 144 shortlists but never won. All three wrong translations had a correct alternative on the list.

Last review [05](../../archive/swarm/karla-reports/reviews/05.md) · blocked or inconclusive.

## Scoring

The RFI notebook transforms the lower-resolution volume before projecting three central bands. Revision 07daee43 uses 11, 10 and 11 planes despite the brief specifying three groups of ten.

## Data and access

The medium and high archives passed earlier publisher MD5 checks. The new scan checked receipt sizes and timestamps and matched all 110,118 MRC file lengths to their headers. The medium grid is 1122×1122×150 at 40 Å and 14 high grids are 552×552×68 at 11 Å. Zero origins supply no placement link.

## Reproduction

The historical projection test uses python3 scripts/rfi_match.py 1.6 from registration with local MRC files. It cannot reproduce the full 3D scorer. The complete medium volume is under data/et_med_full and a truncated 33-plane copy under data/et_med. Average each error series in research/public-1217/evidence.json separately for validation and holdout.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.6 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Confirm the scorer’s exact bands and exclude their full resampling footprint from fitting.
2. Fit a physical-scale transform for ts_007 inside the complete ts_014 volume and compare it with a displaced control.
3. Keep the synthetic translation measure separate from the historical truncated projection test and from real 3D accuracy.

## Delivery requirements

Supply transforms, aligned images or volumes, per-pair quality and reliability estimates. Disclose dependence on the common medium.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
