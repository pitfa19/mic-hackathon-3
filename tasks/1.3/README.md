# 1.3 · Predict microscopy patch choices

[All tasks](../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L36-L58) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Lovro](../../team/LOVRO.md) · P0 · medium effort · Replayed gain

Explain which of 20 image patches a language model chooses next and predict future choices.

[Baseline](../../tasks/1.3/baseline) · [Solutions](../../tasks/1.3/solutions) · [Research](../../tasks/1.3/research) · [Lovro](../../tasks/1.3/solutions/lovro) · [llm-ml notes](../../shared/llm-ml/BASELINE.md)

**Local evidence** · Chronological GPT choices, 57/210 → 81/210 correct (27.1% → 38.6%).

Adding patch descriptors and distances to prior visits cut mean log loss from 2.196 to 1.979. All three GPT traces improved over baseline, but the additional distance benefit depends on one trace. Random folds leak future history. On 32 synthetic traces, shortening the history reduced error from 0.6406 to 0.6386. The paired interval included no gain. Keep the full history. On new synthetic traces the switch missed seven more choices out of 3,840 than decay. At 80% coverage both had 65.85% selective error. Keep decay. Independent synthetic check. Reset reduced error from 70.73% to 68.54% but worsened confidence calibration. Independent synthetic check. Calibration preserved all 3,840 top choices but raised confident errors from 32 to 60. Independent synthetic check. The written confidence ceiling was 0.695, but the code applied 0.70. Five replay predictions exceeded the written limit. At equal coverage, the capped method made 1,941 errors in 3,072 accepted predictions versus 1,939 for reset. Retain reset. Independent synthetic check. Reversal respected the 0.695 cap and preserved all 3,840 reset picks. Squared loss increased from 0.202440 to 0.203235 and accepted misses rose from 1,893 to 1,900. Independent synthetic replay. Removing the shock term preserved all 3,840 top choices and kept confidence within 0.695. Accepted misses fell from 1,961 to 1,948 of 3,072 against reset. Squared and logarithmic losses worsened. Synthetic replay preserved all 3,840 top choices. Zero retained 2,020 errors among 3,072 accepted predictions, four more than reset. Squared confidence loss also rose. Synthetic replay tied reset at 1,978 misses among 3,072 retained choices. History worsened both retained confidence losses, although full-panel log loss improved. Review 125 checked both saved panels. Slope preserved all 7,680 top choices but retained 13 more errors.

Last review [10](../../archive/swarm/karla-reports/reviews/10.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

Score top-choice accuracy against 5% chance and report log loss. Predict each choice using only the preceding decisions and the current candidates.

## Data and access

Three GPT and seven simulated traces share one AFM scan and two candidate sequences. The organizer notebook is tracked. No independent scan was tested.

## Reproduction

[Checkout requirements](../../REPRODUCIBILITY.md#task-1-3) · [Submission checklist](../../SUBMISSION.md)

Follow review 10. After 30 observed choices per trace, rebuild history for each next step. Compare baseline B, descriptors H2 and descriptors plus distances H3. The exact chronological runner is outside this checkout.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.3 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Change future choices and verify that earlier predictions stay identical.
2. Remove candidate order and distance features separately and report per-trace changes.
3. Compare observed and predicted paths on a separate permitted scan when available.

## Delivery requirements

Provide an interpretable reward function, feature contributions, path visualizations and future-choice accuracy. Explain why several objectives could fit the same trace.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
