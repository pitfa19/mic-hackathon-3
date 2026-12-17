# 1.5 · Predict nanoscale light emission

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L83-L96) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Negative

Align optical and atomic force measurements to predict a fine-scale photoluminescence map.

[Baseline](../../tasks/1.5-fabijan/baseline) · [Solutions](../../tasks/1.5-fabijan/solutions) · [Data](../../tasks/1.5-fabijan/data) · [Research](../../tasks/1.5-fabijan/research) · [registration notes](../../shared/registration/BASELINE.md)

**Local evidence** · Light emission, 400 confirmation pixels. Surface shape alone gave 71.82 counts of error versus 72.79 with HDF5 features and 82.18 with published timing.

The HDF5 method beat the control chosen on development rows. The difference against shape alone is inconclusive, as is the comparison with spatially shifted HDF5 features. The HDF5 shift map correlates 0.993 with the published map, but the timing maps correlate at only −0.005. The timing discrepancy remains unexplained. Nominal 90% intervals covered 83.75% for the candidate. Prior evidence and constraints are archived in research/public-1217/evidence.json.

Last review [26](../../archive/swarm/karla-reports/reviews/26.md) · negative.

## Scoring

Use root mean squared error on measured optical pixels after spatial separation. Register on training regions only. There is no independent nanoscale truth or official scalar score.

## Data and access

UW record 24968106 totals 15.28 GB. The timing array was recovered. Karla verified wrinkle705_00.h5 at 13,968,325,110 bytes against the published MD5 and checked its HDF5 signature. The new comparison uses two disjoint ten-row panels from the same 22 by 40 optical map.

## Reproduction

Run python3 research/public-1217/replay.py PUBLISHED_ARRAY_DIRECTORY WRINKLE_HDF5 inside the task. Four ten-column blocks per panel have a three-column training buffer.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.5 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Establish why the published and HDF5 timing maps differ before selecting another feature set.
2. Compare timing features against curvature with shifts fitted separately inside each training fold.
3. Test the worst block against a timing-shuffled control and report interval coverage after optical blurring.

## Delivery requirements

Provide registered measurements, predicted maps and uncertainty. Report optical-scale validation separately from any claim about nanoscale detail.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
