# 2.6 · Learn symmetry-aware image features

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L522-L535) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P1 · medium effort · Negative

Learn compact features that distinguish Ising simulation regimes while remaining stable under rotation and translation.

[Baseline](../../tasks/2.6-fabijan/baseline) · [Research](../../tasks/2.6-fabijan/research) · [physics-a notes](../../shared/physics-a/BASELINE.md)

**Local evidence** · Hybrid missed 1/2,400 in ordinary folds but 409/1,800 under shift. Radial missed 170 under shift.

Ranking features lost five ordinary hits against raw features. The later correction reduced shifted errors to 311 but still trailed the radial control. Hand-built symmetry does not establish that the model learned it. Independent local replay (synthetic diagnostic). The candidate made eight additional shifted errors. Loss rose from 12.500% to 14.722%. Development replay. With a fresh training draw on previously seen evaluation fields, calibration missed 112 of 360 shifted fields versus 46 for radial features. Unchanged predictions under transformations did not ensure accuracy. Exposed development check. Correction made 137 shifted errors in 360 fields versus 133 for raw and 45 for radial. Retain radial. On exposed development fields, standardization canceled the linear correction to within 3.89e-15 across 7,200 values. Both variants missed 97 of 360 shifted fields versus 44 for radial features. All 720 replay images had prior development exposure. Splitting features reduced shifted errors from 44 to 41 of 360 against radial features but increased ordinary errors from eight to 39 of 360. Scaling changed no predictions. On exposed fields, ridge reduced shifted errors from 45 to 36 but increased ordinary errors from 13 to 24. On exposed fields, residual features made 47 shifted errors versus 34 combined. None of 6,480 transformed decisions changed. Review 123 counted 38 shifted errors each for pooled and combined on exposed fields. Rounding hid the tie. First-class errors increased from 11 to 12.

Last review [18](../../archive/swarm/karla-reports/reviews/18.md) · negative.

## Scoring

Check classification errors, prediction changes under symmetries and runtime. Compare ordinary cross-validation with transfer to a changed next-neighbor interaction.

## Data and access

The local generator creates 32 × 32 spin images. Seeds 101–110 were exposed during development. The organizer notebook provides examples without an official score or test roster.

## Reproduction

From physics-a run python3 scripts/task26_descriptors.py. Compare the 240-image control with review 18, then read the separate interaction-shift counts in the second experiment.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 2.6 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Separate errors in the middle temperature class from other mistakes.
2. Compare a learned representation against radial features with identical training folds and interaction shift.
3. Check every rotated and translated view for prediction changes and report extraction cost.

## Delivery requirements

Provide the feature extractor, symmetry checks, runtime and comparisons to textbook descriptors under both familiar and changed interactions.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
