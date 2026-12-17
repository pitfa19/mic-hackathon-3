# 2.1 · Ferroelectric domain motion

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L447-L460) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P1 · medium effort · Negative

Explain when domain walls move or stop in time-resolved piezoresponse microscopy movies.

[Baseline](../../tasks/2.1-fabijan/baseline) · [Solutions](../../tasks/2.1-fabijan/solutions) · [Results](../../tasks/2.1-fabijan/results) · [Research](../../tasks/2.1-fabijan/research) · [physics-a notes](../../shared/physics-a/BASELINE.md)

**Local evidence** · Copying the previous frame led at 5.334% error vs 5.503% for warping across three movies.

Persistence won on each movie. Series DD accounts for the largest error at 11.10%. A global area change can conceal simultaneous motion in opposite directions. The 191 forecasting windows overlap. Independent local replay (synthetic diagnostic). Hysteresis raised disagreement from 14.938% to 16.429% and lost on all three pulse movies. Independent synthetic check. Each method missed half the pixels. Equal weighting of identical histories with complementary futures fixes that mean error. Predictions still differed sharply between endings and continuations. Independent synthetic check. Clean error fell from 3.661% for edge to 2.779% for transport. Inverted indicators cancelled the gain. All methods had 50% balanced error. In synthetic replay the conflict rule reduced pixel error from 19.53% to 18.48% against edge. It failed the adjusted significance test and the earlier panel requirements. Independent synthetic replay. Fusion reproduced the more reliable sensor on all 288 forecasts, including 144 conflicts. Its gain against the fixed reference came entirely from switching to the primary sensor at 98% reliability. Joint prediction reduced synthetic pixel error from 15.35% to 9.50% but regressed in four of eight branch conditions. Synthetic spatial correction reduced pixel error from 10.19% to 10.09%. With a correct indicator, 3.23% still exceeded the 1.5352% limit. Review 123 improved all eight cells, but correct-bit error reached 2.39% against a 1.54% limit.

Last review [23](../../archive/swarm/karla-reports/reviews/23.md) · negative.

## Scoring

No official scalar score. Compare next-frame switched-pixel disagreement averaged equally across movies. Check boundary error separately from the whole image.

## Data and access

Three rendered PZT series, CC, DD and HH, and timing metadata were recovered. Raw phase measurements and independent specimens remain outside the comparison.

## Reproduction

From physics-a with data21 and the matching metadata restored, run python3 scripts/task21_pfm.py data21 repo21/pfm_series_metadata.csv. Review 23 documents the separate forecasting test.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 2.1 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Measure local signed wall displacement against the area-change estimate.
2. Separate apparently pinned boundaries from moving ones and compare with time-shuffled histories.
3. Check each movie against persistence for both boundary and whole-image errors.

## Delivery requirements

Supply wall trajectories, quantified physical relationships, diagnostic overlays and the limits of inference from rendered frames.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
