# 2.3 · Match graphene cascades

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L478-L492) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md) · [Worker brief](RESTART.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P0 · medium effort · Replayed gain

Match tunnelling spectra to simulated graphene cascades and identify where the theory fails.

[Baseline](../../tasks/2.3-fabijan/baseline) · [Solutions](../../tasks/2.3-fabijan/solutions) · [Data](../../tasks/2.3-fabijan/data) · [Research](../../tasks/2.3-fabijan/research) · [llm-ml notes](../../shared/llm-ml/BASELINE.md)

**Local evidence** · Original public development set. Full and fixed both achieved 120/120 weighted and 60/60 exact in independent replay.

The mini and Karla reproduced 120/120 weighted and 60/60 exact on the original public development set for both the fixed and tuned approaches. The three experimental residuals lay beyond the simulated development range. Frozen old IDs and 12 starts in 60 minutes were internal limits.

[Current restart brief](../../tasks/2.3-fabijan/RESTART.md) · Pre-restart review [25](../../archive/swarm/karla-reports/reviews/25.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

Weight easy, medium and hard near hits by 1, 2 and 3. The pinned scorer accepts angle error up to 0.021°, screening error up to 1.0001 and coupling-ratio error below 0.000001.

## Data and access

Cascade Hunters supplies 86 theoretical templates, QMC references, an open IPT simulator, 60 public development cases, 240 unlabelled pseudo-experiments and three published experimental comparisons. Wong and Oh refer to the same device. The host confirmed the prize task includes both pseudo-experiments and real data.

## Reproduction

From solutions/cascade run python3 -B replay.py /absolute/data /absolute/experiment /absolute/new-output with the original inputs listed in README.md.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 2.3 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Worker acknowledged on Karla with personal Codex Astra 6.2 High Fast. Return the first review in the approved brief.
2. Pin the release and distinguish original development IDs from current blind inputs.
3. Fit the pseudo-experiments and three experimental spectra and show informative residuals.

## Delivery requirements

Prepare both organizer deliverables and a reproducible parameter and residual analysis.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
