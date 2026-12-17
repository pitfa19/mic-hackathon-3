# 3.20 · Reliable holographic phase measurements

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L897-L911) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Negative

Estimate phase and gradients from electron holograms and decide when additional observations help.

[Solutions](../../tasks/3.20-fabijan/solutions) · [Research](../../tasks/3.20-fabijan/research) · [dl4em notes](../../shared/dl4em/BASELINE.md)

**Local evidence** · Real repeat measurements. Aligning each frame reduced phase disagreement from 0.12314 to 0.01863 rad. The extra fringe correction tied.

With seven frames per half, confirmation disagreement rose from 0.01853 rad at nearly matched times to 0.08717 rad with a seven-frame offset. Object-only disagreement rose from 0.01499 to 0.08695 rad while reference-only stayed near 0.011 rad. The timing test was exploratory. This pattern cannot identify the physical cause or establish absolute phase accuracy. Counting-noise intervals covered 96.34% at a nominal 95%. Prior evidence and constraints are archived in research/public-1217/evidence.json.

Last review [24](../../archive/swarm/karla-reports/reviews/24.md) · negative.

## Scoring

Compare phase and gradient errors, interval coverage and width, false accepts and accepted fraction at matched resolution. Charge both object and reference frames.

## Data and access

Zenodo 21108532. Each verified minus DM4 stack contains 30 two-second frames. The first 15 frames of each stack were used for development and the remaining 15 for confirmation. The score measures repeatability because absolute phase truth is unavailable.

## Reproduction

Run python3 research/public-1217/phase_replay.py DM4_DIRECTORY inside this task. The replay estimates the carrier from reference frames 0, 7 and 14 only. It reproduces both phase comparisons and separates object from reference contributions.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.20 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Include a time-separated validation split alongside the interleaved check at fixed dose and resolution.
2. Compare a fixed frame budget against adaptive allocation at nonzero coverage.
3. Test sensitivity to reference drift separately from object noise.

## Delivery requirements

Provide a notebook, confidence overlays and replay traces. Keep synthetic truth separate from experimental diagnostics.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
