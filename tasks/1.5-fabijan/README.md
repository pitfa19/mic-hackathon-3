# 1.5 · Predict nanoscale light emission

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L83-L96) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Negative

Align optical and atomic force measurements to predict a fine-scale photoluminescence map.

[Baseline](../../tasks/1.5-fabijan/baseline) · [Solutions](../../tasks/1.5-fabijan/solutions) · [Data](../../tasks/1.5-fabijan/data) · [Research](../../tasks/1.5-fabijan/research) · [registration notes](../../shared/registration/BASELINE.md)

**Local evidence** · Static curvature led at 108.19 RMSE vs 116.89 with early timing features on 420 optical pixels.

Adding timing features hurt overall despite 216 individual wins. The final spatial block drove the largest loss. The historical positive fit used a shift chosen across the whole field and interpolated targets.

Last review [26](../../archive/swarm/karla-reports/reviews/26.md) · negative.

## Scoring

Use root mean squared error on measured optical pixels after spatial separation. Register on training regions only. There is no independent nanoscale truth or official scalar score.

## Data and access

UW record 24968106 totals 15.28 GB. The timing array was recovered. The optional wrinkle705_00.h5 stopped at an unverified 1,051,256,056 bytes after a manifest error.

## Reproduction

Use the four fixed regions in the second experiment, with 70, 140, 140 and 70 test centers and a 25-column buffer. The tracked uw_baseline.py reproduces the older interpolated comparison only.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.5 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Validate the manifest parser on unnamed legacy entries, duplicate targets and changed checksums before any authorized continuation.
2. Compare timing features against curvature with shifts fitted separately inside each training fold.
3. Test the worst block against a timing-shuffled control and report interval coverage after optical blurring.

## Delivery requirements

Provide registered measurements, predicted maps and uncertainty. Report optical-scale validation separately from any claim about nanoscale detail.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
