# 1.21 · Compare agent designs for steel segmentation

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L353-L366) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Baseline

Compare researcher-led and agent-led development of steel phase segmentation models.

[Baseline](../../tasks/1.21-fabijan/baseline) · [llm-ml notes](../../shared/llm-ml/BASELINE.md)

**Local evidence** · Proxy split, Otsu test overlap 0.700. Small U-Net validation overlap 0.812 at epoch 10.

The measurements cover different splits. Training stopped at epoch 11 with no U-Net test score. The four development strategies have no matched comparison.

No independent review in this snapshot.

## Scoring

Use identical DP800 splits and one starting model. Measure segmentation overlap, phase fraction error, time, human effort and model usage across B0 to B3.

## Data and access

The public archive is on Fabijan’s laptop under llm-ml/t121 with 164 training and seven test pairs. The proxy split uses 144 training, 20 validation and seven test pairs. The archive’s own split file lists 131 training and 33 validation images. The organizer specifies 143, 20 and seven from 170 prepared pairs, and that membership is still missing.

## Reproduction

The t121_b0.py baseline and archive listing document the proxy. The original comparison cannot be reconstructed without the official split and ignore labels.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.21 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Freeze the 144, 20 and seven proxy split and record its membership so all four strategies share it.
2. Request the official 170-pair membership from the organizer and rerun on it if it arrives.
3. Run B0 to B3 on the frozen split under a common budget and report overlap, phase fraction error, time and effort.

## Delivery requirements

Deliver phase maps, area fractions and a common-budget comparison of baseline, human, single-model and model-selection runs.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
