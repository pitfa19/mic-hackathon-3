# 3.17 · Navigate vertical AFM surfaces

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L850-L863) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Deferred** · [Frane](../../team/FRANE.md) · P2 · high effort · Blocked

Visualize irregular sensor points and nominate the next measurement region in instrument coordinates.

[nanosurf notes](../../shared/nanosurf/BASELINE.md) · [Shared baseline](../../shared/nanosurf/t315_317_smoke.py)

**Local evidence** · Synthetic wall with 300 points and 583 triangles yielded 0.00125 model-unit wall error.

The demonstration triangulates a simulated wall and selects a large gap. Its analytic wall error says nothing about actual instrument registration.

No independent review in this snapshot.

## Scoring

The brief requires operator validation on real position-sensor data. No numeric acceptance threshold is specified.

## Data and access

One real point cloud with a steep wall and two top-view photos arrived by mail on 17 December. They are not in the repo. The coordinate transform and operator checks are still missing.

## Reproduction

Compare the wall coordinates and chosen triangle in t315_317_smoke.py with the synthetic table in nanosurf/BASELINE.md.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.17 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Test the planner on hidden patches of the real cloud and ask Nanosurf for permission to show the files.

## Delivery requirements

Supply a 3D viewer, a proposed measurement region in instrument coordinates and evidence of operator validation.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
