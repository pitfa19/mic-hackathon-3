# 1.19 · TileBac membrane image assessment

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L309-L336) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P2 · unknown effort · Blocked

Assess the reliability of membrane measurements in annotated microscopy images.

[Baseline](../../tasks/1.19-fabijan/baseline) · [Data](../../tasks/1.19-fabijan/data) · [Research](../../tasks/1.19-fabijan/research) · [bio-seg notes](../../shared/bio-seg/BASELINE.md)

**Local evidence** · Historical inner-region overlap 0.866 on 52 tiles. No discontinuity score.

The earlier model and annotations use different outer-region definitions. Training overlap is unknown. The later recovery check produced no new score.

Last review [09](../../archive/swarm/karla-reports/reviews/09.md) · blocked or inconclusive.

## Scoring

The recorded metric is region overlap. Independent discontinuity labels are missing, so the requested reliability measure is unavailable.

## Data and access

Only the public annotated 640p subset was approved. The last recovery verified 51 of 52 images. A redirect blocked the remaining 165,529 bytes.

## Reproduction

The recovery report lists verified coverage. The approved fetch ended without a complete set. No retry or model loading is authorized.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.19 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Keep blocked because input recovery ended incomplete and there is no approved scoring run.

## Delivery requirements

Quantitative reliability and independently supported outputs are outstanding.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
