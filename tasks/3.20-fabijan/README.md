# 3.20 · Reliable holographic phase measurements

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L897-L911) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Preliminary

Estimate phase and gradients from electron holograms and decide when additional observations help.

[Solutions](../../tasks/3.20-fabijan/solutions) · [Research](../../tasks/3.20-fabijan/research) · [dl4em notes](../../shared/dl4em/BASELINE.md)

**Local evidence** · Two independent simulated panels at half acceptance. Reference produced 39 wrong accepts versus 44 for noise and 52 for time, with identical exposure totals.

Accepted gradient error increased 53.6% against noise. All 22 accepted invisible-bias cases failed. Both historical magnetite windows passed the balanced repeatability guard. Absolute accuracy remains unknown.

Last review [24](../../archive/swarm/karla-reports/reviews/24.md) · negative.

## Scoring

Compare phase and gradient errors, interval coverage and width, false accepts and accepted fraction at matched resolution. Charge both object and reference frames.

## Data and access

Zenodo 21108532. Each verified minus DM4 stack contains 30 two-second frames. The first 15 frames of each stack were used for development and the remaining 15 for confirmation. The score measures repeatability because absolute phase truth is unavailable.

## Reproduction

From solutions/reliability run python3 -B check_review.py and python3 -B test_saved.py saved. See replay.ipynb for the example.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.20 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Keep the noise rule available for gradients. Require independent reference evidence before treating an accepted measurement as accurate.

## Delivery requirements

Provide a notebook, confidence overlays and replay traces. Keep synthetic truth separate from experimental diagnostics.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
