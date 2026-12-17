# 1.21 · Compare agent designs for steel segmentation

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L353-L366) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Baseline

Compare researcher-led and agent-led development of steel phase segmentation models.

[Baseline](../../tasks/1.21-fabijan/baseline) · [Research](../../tasks/1.21-fabijan/research) · [llm-ml notes](../../shared/llm-ml/BASELINE.md)

**Local evidence** · Public steel proxy, 144 training and 20 validation images. Mean overlap rose from 0.680 for smoothed Otsu to 0.760 for gradient boosting.

The classifier improved overlap on all 20 images. Mean absolute phase fraction error fell from 6.68 to 4.83 percentage points. The control selected blur and polarity on training images. The model sampled 3,000 labelled pixels per training image. Both used the same masks and ignored damage and unlabelled pixels. Plain Otsu reproduced 0.633. Earlier U-Net validation reached 0.812 under a separate protocol, so this does not establish a new overall best. See research/public-1217/evidence.json for the prior comparisons and limitations.

No independent review in this snapshot.

## Scoring

Use identical DP800 splits and one starting model. Measure segmentation overlap, phase fraction error, time, human effort and model usage across B0 to B3.

## Data and access

Karla verified the public archive against its published MD5. The 164 public training pairs form a frozen proxy split of 144 training and 20 validation pairs. The seven testing pairs stayed unopened during recovery. The archive split lists 131 training and 33 validation examples. The official 143/20/7 membership remains unavailable.

## Reproduction

Run python3 research/public-1217/seg.py PROXY_DIRECTORY with split.json and the verified input and output folders. Only the 164 training pairs are required.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.21 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Replay the earlier U-Net with the same split, crop, ignored labels and pooled overlap.
2. Request the official 170-pair membership from the organizer and rerun on it if it arrives.
3. Run B0 to B3 on the frozen split under a common budget and report overlap, phase fraction error, time and effort.

## Delivery requirements

Deliver phase maps, area fractions and a common-budget comparison of baseline, human, single-model and model-selection runs.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
