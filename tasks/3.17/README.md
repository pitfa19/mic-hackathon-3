# 3.17 · Navigate vertical AFM surfaces

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L850-L863) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Deferred** · Unassigned · P2 · high effort · Blocked

Visualize irregular sensor points and nominate the next measurement region in instrument coordinates.

**Local evidence** · Synthetic wall with 300 points and 583 triangles yielded 0.00125 model-unit wall error.

The demonstration triangulates a simulated wall and selects a large gap. Its analytic wall error says nothing about actual instrument registration.

No independent review in this snapshot.

## Scoring

The brief requires operator validation on real position-sensor data. No numeric acceptance threshold is specified.

## Data and access

Real irregular point clouds, the coordinate transform and archived operator checks are absent. A commanded scan grid cannot replace them.

## Reproduction

Compare the wall coordinates and chosen triangle in t315_317_smoke.py with the synthetic table in nanosurf/BASELINE.md.

[nanosurf code](../../nanosurf) · [Baseline](../../nanosurf/BASELINE.md)

## Next decision

1. Keep deferred until authorized sensor clouds, instrument registration and operator validation records are available.

## Delivery requirements

Supply a 3D viewer, a proposed measurement region in instrument coordinates and evidence of operator validation.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
