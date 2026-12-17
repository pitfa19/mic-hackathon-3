# 1.5 · Predict nanoscale light emission

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L83-L96) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Negative

Align optical and atomic force measurements to predict a fine-scale photoluminescence map.

[Baseline](../../tasks/1.5-fabijan/baseline) · [Solutions](../../tasks/1.5-fabijan/solutions) · [Data](../../tasks/1.5-fabijan/data) · [Research](../../tasks/1.5-fabijan/research) · [registration notes](../../shared/registration/BASELINE.md)

**Local evidence** · Static curvature led at 108.19 RMSE vs 116.89 with early timing features on 420 optical pixels.

Adding timing features hurt overall despite 216 individual wins. The final spatial block drove the largest loss. The historical positive fit used a shift chosen across the whole field and interpolated targets. In a separate test, affine registration lowered synthetic error from 45.03 to 39.81 but raised final-strip RMSE from 80.88 to 86.30 on 70 previously exposed optical centers. This exceeded the 5% regression limit. Keep the bandwise reference for this comparison. Local alignment reduced synthetic error from 38.046 to 31.818 against bandwise alignment across 24 scenes. Error increased 1.51% on hidden edge jumps. This comparison does not change the measured optical baseline. Independent synthetic check. Shrinkage reduced hidden-jump error from 55.915 to 52.580. Uniform-motion error rose 5.37% against bands, exceeding the 5% allowance. Withhold shrinkage. Independent synthetic check. The 3.75% cap passed all guards and reduced error from 29.491 to 29.193 against local alignment. The 7.5% cap reached 28.949 but exceeded the earlier uniform-motion limit. Start 509 remains a failed verification with independently checked measurements. Independent synthetic check. Adaptive brightness reduced hidden-jump error from 50.55 to 50.19 versus the 7.5% cap, but pooled error rose from 30.47 to 30.71. The cap won 17 of 24 scenes. Independent synthetic check. Strip correction lost to both fixed caps. Its pooled loss exceeded the stronger cap by 0.540 and its jump loss by 2.177. Independent synthetic replay. Hedge reduced error from 31.4328 to 31.2593. Uniform error rose 2.07% against bands on replay, within the 5% allowance. Both earlier panels exceeded it. Synthetic replay. Pooling won 19 of 24 scenes against hedge, reducing final-strip root mean squared error from 32.7303 to 32.4189. In review 121, 29 vetoes changed none of the 72 predictions against pooling.

Last review [26](../../archive/swarm/karla-reports/reviews/26.md) · negative.

## Scoring

Use root mean squared error on measured optical pixels after spatial separation. Register on training regions only. There is no independent nanoscale truth or official scalar score.

## Data and access

UW record 24968106 totals 15.28 GB. The timing array was recovered. Karla verified wrinkle705_00.h5 at 13,968,325,110 bytes against the published MD5 and checked its HDF5 signature. The final-strip comparison used previously cached optical and static measurements. The recovered HDF5 file supplied no new score.

## Reproduction

Use the four fixed regions in the second experiment, with 70, 140, 140 and 70 test centers and a 25-column buffer. The tracked uw_baseline.py reproduces the older interpolated comparison only.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.5 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Obtain an independent displacement estimate at the final edge before extrapolating its motion.
2. Compare timing features against curvature with shifts fitted separately inside each training fold.
3. Test the worst block against a timing-shuffled control and report interval coverage after optical blurring.

## Delivery requirements

Provide registered measurements, predicted maps and uncertainty. Report optical-scale validation separately from any claim about nanoscale detail.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
