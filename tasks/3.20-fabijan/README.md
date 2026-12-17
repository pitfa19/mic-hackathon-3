# 3.20 · Reliable holographic phase measurements

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L897-L911) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Negative

Estimate phase and gradients from electron holograms and decide when additional observations help.

[Solutions](../../tasks/3.20-fabijan/solutions) · [Research](../../tasks/3.20-fabijan/research) · [dl4em notes](../../shared/dl4em/BASELINE.md)

**Local evidence** · Gradient policy accepted 0/6 synthetic scenes. Vacuum error rose from 0.00930 to 0.02293 rad.

Gradient disagreement picked the same two weak fringes as the simpler rule. Rejecting everything gives no usable measurements. The separate vacuum diagnostic favored the zero predictor over spatial prediction. On 96 synthetic groups with bias bounded by 0.08 rad, interval loss fell from 0.25963 to 0.21889. Worst bounded coverage was 95.34%. With the stress condition included, loss rose from 0.41668 to 0.47854. Under stress alone, coverage fell from 24.43% to 3.50%. The bias bound needs independent support. A second replay on 960 synthetic groups reduced interval loss from 0.26150 to 0.22230 under the same bounded model. Pooled coverage was 97.03%, but one high-visibility frame among seven weak frames gave 93.13% at the bias and noise limits. The two leading methods differed in interval width while their phase and gradient errors matched to numerical precision. A later synthetic calibration check increased mixed-visibility coverage from 93.14% to 95.07%. Main coverage fell from 97.03% to 96.81%. Coverage was only 4.89% at excessive bias. The result assumes independent Gaussian noise. Independent synthetic replays. Block intervals covered 97.02% overall and 91.67% under mixed visibility, below the 94% requirement. The veto raised reset errors from 305 to 366 of 720 and tied at 437 under common bias. The variance bound raised worst in-range coverage from 89.95% to 96.03% at 4.12% higher loss. Common noise and excess bias reduced coverage to 76.71% and 10.14%. All three changes failed their checks. At 60% retention, a known-zero calibration pair cut wrong accepts from 453 to 47 of 720 under common bias and from 363 to 47 after reset against pooling. Gradient error rose 19.61%. Withhold this change. Spatial calibration cut wrong accepts from 64 to 51 of 720 retained against pair replacement, but gradient error rose from 0.015498 to 0.016668 rad. Pooling had lower gradient error at 0.012911 rad. Minimum coverage increased from 90.58% to 95.43%. Wider intervals raised loss from 0.23097 to 0.23608, a 2.21% regression. Phase and gradient estimates stayed fixed. With independently reset references, sharing calibration caused 275 wrong accepts versus 60 for local calibration among 720 retained cases. Coverage fell to 47.5% under spatial mismatch. Independent synthetic check. Endpoint interpolation cut wrong accepts from 44 to seven of 720 on replay. Earlier flat and ramp results were inconclusive. The reference layout and gradient calculation changed together.

Last review [24](../../archive/swarm/karla-reports/reviews/24.md) · negative.

## Scoring

Compare phase and gradient errors, interval coverage and width, false accepts and accepted fraction at matched resolution. Charge both object and reference frames.

## Data and access

The holography starter generates repeat acquisitions for six scenes per split. Public experimental pairs are single observations. The starter needs a separate local checkout. Karla verified the minus reference and object DM4 stacks against their published MD5 values. This verifies file integrity only.

## Reproduction

Compare the saved validation rows in review 24 with the dl4em baseline. Inspect the counting and linear vacuum rows separately in the third experiment. The upstream demo package is absent from main.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.20 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Measure whether disagreement predicts error after matching fringe quality.
2. Compare a fixed frame budget against adaptive allocation at nonzero coverage.
3. Test sensitivity to reference drift separately from object noise.

## Delivery requirements

Provide a notebook, confidence overlays and replay traces. Keep synthetic truth separate from experimental diagnostics.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
