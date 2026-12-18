# 2.4 · Recover microscope column geometry

[All tasks](../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L494-L506) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Lovro](../../team/LOVRO.md) · P1 · high effort · Replayed gain

Infer hidden lens and deflector parameters from simulated detector observations and estimate uncertainty.

[Baseline](../../tasks/2.4/baseline) · [Solutions](../../tasks/2.4/solutions) · [Results](../../tasks/2.4/results) · [Research](../../tasks/2.4/research) · [mlm3-physics notes](../../shared/mlm3-physics/BASELINE.md)

**Local evidence** · Retained four-shot ridge 0.40957 → 0.43117, winning on nine of ten public columns.

Coverage fell from 176 to 172 of 180 parameters. Clipped ridge reached 0.433528 with 173 covered on reused columns, an exploratory result. With full ridge point estimates fixed, even ideal interval widths cannot reach 0.537. Better estimates matter more than adjusting widths. The saved lens-only fit scores 0.172 on seed 211, below nominal, because its image analysis agrees with the model on only 5 of 17 settings. Synthetic replay reduced column error from 0.570 to 0.530 prior units. Sensitivity to the assumed prior scale limits the result. The organizer calls solve.py with level, seed, URL, output path and team. Each level averages three seeds. Each seed allows 3,000 full acquisitions and 5,400 seconds from the first column call. Ties use acquisition count. Synthetic inversion has not validated this interface. Independent local replay (synthetic diagnostic). Empirical scaling did not improve inversion error. The control-to-candidate error ratio was 0.998. Independent synthetic check. The bounded update missed the required check on all three panels. Replay error was 0.93794 against 0.92002 for the bridge control. Independent synthetic check. The update veto lost to pooling on both mean error (0.94272 versus 0.93318 prior units) and the large-scale 95th percentile. Independent synthetic check. The large-case 95th percentile fell to 3.295 from 7.729 for bridge. The paired mean and tail intervals included zero gain. Earlier panels still veto the change. Independent synthetic check. Scaling reduced mean error from 0.992 to 0.954 against products. One group drove the gain. Both the mean and upper-tail intervals included zero. Independent synthetic replay. The update limit raised error from 0.8833 to 0.8886 prior units against scaling. Both intervals for large-case tail differences included zero. Synthetic replay. Halving the radius repeated 67 of 68 proposal measurements. Mean error rose from 0.966599 to 0.972653 versus scaling. The large-case 95th percentile also regressed. Synthetic replay. Step clipping eliminated repeated proposals in 75 opportunities. Scaling still won on mean loss by 0.005067. Damping avoided all 55 repeat opportunities but raised mean error from 0.930688 to 0.939212 and large-case tail error from 3.383687 to 3.420229. Earlier control 3458 remains missing.

Last review [35](../../archive/swarm/karla-reports/reviews/35.md) · negative. Earlier gain [06](../../archive/swarm/karla-reports/reviews/06.md) still stands. Credit applies only to the replayed comparison.

## Scoring

Combine 60% accuracy normalized by prior uncertainty with 40% interval score. The challenge caps each level at 3,000 acquisitions. The local comparison uses four observations per L1 column.

## Data and access

Ten exposed L1 columns cover 18 parameters each. The tracked seed-3 nominal and fitted predictions are historical examples. Secret seeds and higher levels are untested here.

## Reproduction

[Checkout requirements](../../REPRODUCIBILITY.md#task-2-4) · [Submission checklist](../../SUBMISSION.md)

With the matching MLM3 kit, run python3 -m mlm3.column_oracle.score ../baselines/titan_l1_submission.json from MLM3_Challenges to reproduce the nominal seed-3 score of 0.412. Review 06 covers the ten-column comparison.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 2.4 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Rebuild the four-shot ridge, which is not saved, then locate the largest normalized errors by parameter family across columns.
2. Compare alternative estimators using the same four observations and report interval coverage separately.
3. Omit one column at a time and check that gains survive without losing the least identifiable parameters.

## Delivery requirements

Report the recovered configuration for each attempted level, uncertainty intervals, identifiability and the number of observations used.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
