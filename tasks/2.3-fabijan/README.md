# 2.3 · Match graphene cascades

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L478-L492) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P0 · medium effort · Replayed gain

Match tunnelling spectra to simulated graphene cascades and identify where the theory fails.

[Baseline](../../tasks/2.3-fabijan/baseline) · [Solutions](../../tasks/2.3-fabijan/solutions) · [Data](../../tasks/2.3-fabijan/data) · [Research](../../tasks/2.3-fabijan/research) · [llm-ml notes](../../shared/llm-ml/BASELINE.md)

**Local evidence** · Original public development set. Full and fixed both achieved 120/120 weighted and 60/60 exact in independent replay.

Both recovered all 20 hard cases. All three measured spectra exceed the simulated residual maximum. The closest grid point for Oh is 1.06° and the reported 1.13° lies outside the grid. Public recovery alone cannot validate physical estimates. Earlier comparisons remain in the result history.

Last review [25](../../archive/swarm/karla-reports/reviews/25.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

Weight easy, medium and hard near hits by 1, 2 and 3. The pinned scorer accepts angle error up to 0.021°, screening error up to 1.0001 and coupling-ratio error below 0.000001.

## Data and access

The original Cascade Hunters release has 86 templates, 60 public cases and 240 organizer-scored cases. Keep replacement IDs and real experiments separate from this replay.

## Reproduction

From solutions/cascade run python3 -B replay.py /absolute/data /absolute/experiment /absolute/new-output with the original inputs listed in README.md.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 2.3 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Retain both methods and report the tie. Show where experimental spectra exceed the simulated residual range.

## Delivery requirements

Prepare parameter predictions for the requested roster and real-sample comparisons with failure examples. Development results are not an organizer evaluation.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
