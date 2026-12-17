# 2.6 · Learn symmetry-aware image features

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L522-L535) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md) · [Worker brief](RESTART.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P1 · medium effort · Preliminary

Learn compact features that distinguish Ising simulation regimes while remaining stable under rotation and translation.

[Baseline](../../tasks/2.6-fabijan/baseline) · [Solutions](../../tasks/2.6-fabijan/solutions) · [Research](../../tasks/2.6-fabijan/research) · [physics-a notes](../../shared/physics-a/BASELINE.md)

**Local evidence** · Independent synthetic group C. Learned linear made 466 transfer errors against 549 for radial. The original learned rule made 368.

Historical work used a team 32 × 32 generator. On synthetic group C the learned linear rule made 466 errors versus 549 for radial and 368 for an older learned rule. Negative-interaction transfer and middle temperatures remained difficult. A later Slavica run used 24 starts and 80 minutes. None establishes performance on the organizer’s extension.

[Current restart brief](../../tasks/2.6-fabijan/RESTART.md) · Pre-restart review [18](../../archive/swarm/karla-reports/reviews/18.md) · negative.

## Scoring

Check classification errors, prediction changes under symmetries and runtime. Compare ordinary cross-validation with transfer to a changed next-neighbor interaction.

## Data and access

The original problem supplies Ising simulations and a reference notebook. Rama’s task-channel update announces a revised notebook with a spatiotemporal extension. The numbered thread did not supply its exact file link. Recover that revision and identify its input layout before making claims about time.

## Reproduction

See solutions/transfer/README.md for the synthetic replay and review.json for independent errors per seed.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 2.6 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Worker acknowledged on Karla with personal Codex Astra 6.2 High Fast. Return the first review in the approved brief.
2. Recover the organizer notebook revision and the spatiotemporal extension inputs.
3. Compare learned and physical descriptors on regime distinguishability, transfer, symmetry and runtime.

## Delivery requirements

Deliver the image descriptor, per-regime comparisons and the separate status of the time extension.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
