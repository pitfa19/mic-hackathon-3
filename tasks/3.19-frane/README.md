# 3.19 · When to stop SEM imaging

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L881-L895) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Frane](../../team/FRANE.md) · P0 · medium effort · Preliminary

Estimate carbide area fraction and decide whether to accept, request a second view or abstain.

[Solutions](../../tasks/3.19-frane/solutions) · [Research](../../tasks/3.19-frane/research) · [Frane](../../tasks/3.19-frane/solutions/frane) · [dl4em notes](../../shared/dl4em/BASELINE.md)

**Local evidence** · Frane’s rule accepted 10/12. Error 1.68 percentage points, zero wrong accepts, 3.91M cost per region.

Always low scored 2.40 points with one wrong accept. Always high scored 1.62 at 10.91M cost and full coverage. Models excluded the test specimen, but the decision rule was chosen after seeing errors. One region drives much of the benefit. On 240 synthetic specimens, wrong acceptance fell from 27.29% to 26.25% at equal cost and coverage. The earlier panel was inconclusive and shared bias worsened. Retain the control. Synthetic covariance correction tied the simpler estimator at 3,622 wrong accepts in 6,400. Separately, independent reconstruction matched all 96 exposed region estimates. At full coverage on 12 regions the low BSE hard estimate had 2.397 percentage points of error with one wrong stop. The two-view blend reached 2.333 with two wrong stops at double acquisition cost. Keep low BSE. Independent synthetic check. Switching based on disagreement added 435 wrong accepts against always applying correction. This experiment uses generated specimens. Independent synthetic check. Always correcting reduced wrong accepts to 3,217 of 6,400 but increased absolute error under persistent offsets. Independent synthetic check. Capping raised wrong accepts from 2,901 to 3,238 of 6,400 compared with always correcting. The increase was 50 for persistent offsets and 287 for partial offsets. Shared draws left 200 independent blocks. Independent synthetic check. At matched cost and full coverage, using the exact simulated level and offset distributions reduced wrong accepts from 3,187 to 1,842 of 6,400. The reduction was 21.02 percentage points with a paired 95% interval of 17.25 to 24.84 across 200 blocks. The required distribution limits are unavailable from a single observation. Transfer remains unverified. Independent synthetic replay. At full coverage and equal cost, the level estimator made 2,486 wrong accepts in 6,400 cases against 3,250 with constant correction. Broader assumptions lowered mean absolute error from 5.617 to 5.065 points but increased wrong accepts to 2,641. On 6,400 synthetic regions, widening bounds prevented 253 errors under partial retention and added 254 under persistent bias. Wrong accepts rose from 2,431 to 2,432 at equal cost and coverage. Switching cut synthetic wrong accepts from 2,249 to 2,216/6,400. Partial bias saw 63 recoveries and 18 new errors. Persistent bias added 12 errors and recovered none. Willow avoided 131 errors overall but added 53 net persistent errors. The paired interval includes zero.

Last review [02](../../archive/swarm/karla-reports/reviews/02.md) · blocked or inconclusive.

## Scoring

Measure absolute error on accepted regions within each specimen and average equally over specimens. Track coverage, wrong accepts above five percentage points and mean dwell cost over all regions. Compare with fixed acquisitions, random upgrades and the training mean.

## Data and access

The compact set has 48 views of 12 regions across three specimens, about 290 MiB. Frane’s stored predictions support a local policy replay. Karla’s staging check alone provides no score.

## Reproduction

In a scratch copy of agents-f1/stop319, python3 policy.py reads selection.csv and out/res_gpu*.json. Compare the resulting policy.json and roi_results.csv with the tracked copies.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.19 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Freeze the rule before any new specimen comparison.
2. Compare equal-cost choices per specimen against all random upgrade combinations.
3. Inspect confident errors shared by all four models and report both wrong-stop rates.

## Delivery requirements

Add an executable notebook and per-region decision traces. Disclose rule selection, approximate masks and the limits of three specimens.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
