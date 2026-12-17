# 2.1 · Ferroelectric domain motion

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L447-L460) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md) · [Worker brief](RESTART.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P1 · medium effort · Negative

Explain when domain walls move or stop in time-resolved piezoresponse microscopy movies.

[Baseline](../../tasks/2.1-fabijan/baseline) · [Solutions](../../tasks/2.1-fabijan/solutions) · [Results](../../tasks/2.1-fabijan/results) · [Research](../../tasks/2.1-fabijan/research) · [physics-a notes](../../shared/physics-a/BASELINE.md)

**Local evidence** · Copying the previous frame led at 5.334% error vs 5.503% for warping across three movies.

The historical Karla analysis used rendered movies. Copying the previous frame yielded 5.334% error across 191 correlated windows, versus 5.503% for warping. An imposed reference shift could generate 272 of 274 apparent turns in a control. The 20-start, 70-minute allocation and optimizing frame prediction were team choices.

[Current restart brief](../../tasks/2.1-fabijan/RESTART.md) · Pre-restart review [23](../../archive/swarm/karla-reports/reviews/23.md) · negative.

## Scoring

Quantify wall motion and its relationship to domain geometry, field history and drift. Measure out-of-series prediction and report limits on mechanistic interpretation.

## Data and access

The organizer supplies PZT time series CC, DD and HH, a PFM analysis notebook, renderings and acquisition information. Zenodo lists three downloadable archives of approximately 62, 61 and 176 MB. All three ZIP directories contain native IBW files. Verify their measured channels and timestamps on intake. The task Slack contained a participant’s phase-field work.

## Reproduction

From physics-a with data21 and the matching metadata restored, run python3 scripts/task21_pfm.py data21 repo21/pfm_series_metadata.csv. Review 23 documents the separate forecasting test.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 2.1 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. CPU worker running on Karla with personal Codex Astra 6.2 High Fast. Return the first review in the approved brief.
2. Recover CC, DD and HH native IBW series and calibrate displacement and time.
3. Measure wall motion against reference drift and compare physical explanations across series.

## Delivery requirements

Deliver per-series wall trajectories, physical relationships, uncertainty and diagnostic overlays.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
