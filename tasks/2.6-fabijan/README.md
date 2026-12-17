# 2.6 · Learn symmetry-aware image features

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L522-L535) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P1 · medium effort · Preliminary

Learn compact features that distinguish Ising simulation regimes while remaining stable under rotation and translation.

[Baseline](../../tasks/2.6-fabijan/baseline) · [Solutions](../../tasks/2.6-fabijan/solutions) · [Research](../../tasks/2.6-fabijan/research) · [physics-a notes](../../shared/physics-a/BASELINE.md)

**Local evidence** · Independent synthetic group C. Learned linear made 466 transfer errors against 549 for radial. The original learned rule made 368.

The primary learned linear model made 148 negative-shift errors versus 145 for radial. Every learned rule missed the same 316 middle-temperature reversal cases. The original rule performed better overall in this comparison.

Last review [18](../../archive/swarm/karla-reports/reviews/18.md) · negative.

## Scoring

Check classification errors, prediction changes under symmetries and runtime. Compare ordinary cross-validation with transfer to a changed next-neighbor interaction.

## Data and access

The local generator creates 32 × 32 spin images. Seeds 101–110 were exposed during development. The organizer notebook provides examples without an official score or test roster.

## Reproduction

See solutions/transfer/README.md for the synthetic replay and review.json for independent errors per seed.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 2.6 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Keep both shift directions in the comparison. Test a new rule on an independent group before selecting it.

## Delivery requirements

Provide the feature extractor, symmetry checks, runtime and comparisons to textbook descriptors under both familiar and changed interactions.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
