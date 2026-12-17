# 1.21 · Compare agent designs for steel segmentation

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L353-L366) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Baseline

Compare researcher-led and agent-led development of steel phase segmentation models.

[Baseline](../../tasks/1.21-fabijan/baseline) · [Research](../../tasks/1.21-fabijan/research) · [llm-ml notes](../../shared/llm-ml/BASELINE.md)

**Local evidence** · Proxy split, Otsu test overlap 0.700. Small U-Net validation overlap 0.812 at epoch 10.

The measurements cover different splits. Training stopped at epoch 11 with no U-Net test score. The four development strategies have no matched comparison. On the 20 public proxy validation images, the Otsu threshold scored 0.633 mean overlap against 0.391 for the synthetic winner. Mean absolute phase fraction error was 5.88 versus 21.17 percentage points. Retain Otsu for this proxy. Synthetic replay reduced overlap loss from 0.263 to 0.103. The earlier public proxy run used a fixed centre of 31.5 pixels on 512-pixel images. That result cannot settle transfer. Keep Otsu pending a corrected comparison. On public training proxy panel C, the centering repair raised overlap from 0.62502 to 0.66775 but increased fraction error by 0.0313 percentage points. Panel B also missed the guard. Prior polarity selection included C. Keep Otsu. Independent synthetic check. Scaling increased pooled overlap loss by 0.01251 against fixed windows. It helped at 128 pixels but hurt at 256. Synthetic proxy only. Independent synthetic check. Background scaling reduced pooled loss by 6.91% but lost both 128-pixel comparisons. This is a generated proxy. Independent synthetic check. Illumination selection matched enlarged background windows on 23 of 24 synthetic sources. The remaining source added 54 errors at width 128 and 441 at width 256. Independent synthetic check. Local fitting reduced phase fraction error from 9.7573 to 1.2455 percentage points versus Otsu. It corrected 6,592 previously agreed pixels and broke 8,473. The larger scales lacked reliable gains. Row correction preserved 64-wide maps but failed to beat joint fitting at both larger widths. Failed transfer 3064 yielded a verified saved result without rerunning. Clipping correction kept all 64-wide decisions but worsened both overlap loss and fraction error against row correction at larger widths.

No independent review in this snapshot.

## Scoring

Use identical DP800 splits and one starting model. Measure segmentation overlap, phase fraction error, time, human effort and model usage across B0 to B3.

## Data and access

Karla verified the public archive against its published MD5. The 164 public training pairs form a frozen proxy split of 144 training and 20 validation pairs. The seven testing pairs stayed unopened during recovery. The archive split lists 131 training and 33 validation examples. The official 143/20/7 membership remains unavailable.

## Reproduction

The t121_b0.py baseline and archive listing document the proxy. The original comparison cannot be reconstructed without the official split and ignore labels.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.21 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Check that each comparison uses the same proxy training and validation names and ignore labels.
2. Request the official 170-pair membership from the organizer and rerun on it if it arrives.
3. Run B0 to B3 on the frozen split under a common budget and report overlap, phase fraction error, time and effort.

## Delivery requirements

Deliver phase maps, area fractions and a common-budget comparison of baseline, human, single-model and model-selection runs.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
