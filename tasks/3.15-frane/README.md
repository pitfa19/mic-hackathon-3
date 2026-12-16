# 3.15 · Faster WaveMode imaging

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L822-L834) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Deferred** · [Frane](../../team/FRANE.md) · P2 · high effort · Blocked

Shorten WaveMode scans while preserving image quality on a polymer blend.

[nanosurf notes](../../shared/nanosurf/BASELINE.md) · [Shared baseline](../../shared/nanosurf/t315_317_smoke.py)

**Local evidence** · Synthetic speed 1 to 8 increased tracking error from 0.0355 to 0.3272 in arbitrary units.

The simple tracker demonstrates a speed penalty. It cannot establish acceptable settings on an atomic force microscope.

No independent review in this snapshot.

## Scoring

Compare acquisition time subject to agreed limits for trace versus retrace disagreement, noise and drift. Thresholds remain unspecified.

## Data and access

The organizer folder contains a brief only. Real matched WaveMode scans, acquisition settings and quality limits are missing.

## Reproduction

Inspect the four speed rows in nanosurf/BASELINE.md against the tracker in t315_317_smoke.py. The model uses arbitrary units.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.15 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Keep deferred until permitted archived scan pairs include settings, timings and agreed quality limits.

## Delivery requirements

Supply settings or an optimizer supported by real scans showing the speed improvement within quality limits.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
