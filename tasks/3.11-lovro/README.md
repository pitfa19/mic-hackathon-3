# 3.11 · Find nanoparticles and align a zone axis

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L763-L777) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Lovro](../../team/LOVRO.md) · P2 · high effort · Negative

Find a particle in the TEM simulator and save centered, focused images at the correct crystal orientation.

[Solutions](../../tasks/3.11-lovro/solutions) · [Results](../../tasks/3.11-lovro/results) · [Research](../../tasks/3.11-lovro/research) · [Lovro](../../tasks/3.11-lovro/solutions/lovro) · [mlm3-agents notes](../../shared/mlm3-agents/BASELINE.md)

**Local evidence** · All 32 reviewed practice cases scored zero. Three tracking methods located two of eight particles each.

Even the smallest measured tilt error was 25.69 mrad and the smallest absolute focus error was 276.5 nm. Improving centering alone cannot earn points. Only simulation is in scope.

Last review [07](../../archive/swarm/karla-reports/reviews/07.md) · negative.

## Scoring

Average eight specimen scores. Detection, saved images, tilt, focus and camera exposure multiply together with a time penalty. Tilt errors of 10 mrad or focus errors of 100 nm already give zero.

## Data and access

The MLM3 simulator lists eight specimens and requires about 16 GB for high-resolution frames. The original example took 525 seconds per evaluation.

## Reproduction

Review 07 gives the specimen order, seeds and four measured arms. Recompute the zero scores from the tilt and focus thresholds. A fresh simulator run requires separate approval.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.11 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Check which score factors are zero on each saved specimen.
2. Assess whether the available images can distinguish focus and orientation errors separately.
3. Require a joint pass on centering, focus, angle and camera constraints before evaluating speed.

## Delivery requirements

Supply a vendor-API simulation entry point, saved images and per-specimen exposure and alignment evidence.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
