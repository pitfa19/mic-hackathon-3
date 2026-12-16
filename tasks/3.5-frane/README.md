# 3.5 · Map tip and surface interaction energy

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L673-L686) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Frane](../../team/FRANE.md) · P2 · high effort · Blocked

Separate tip-apex and bulk contributions to a potential energy map from limited simulated measurements.

[Baseline](../../tasks/3.5-frane/baseline) · [Research](../../tasks/3.5-frane/research) · [active-b notes](../../shared/active-b/BASELINE.md)

**Local evidence** · Historical crop, 0.172 Hz frequency error but 0.922 relative potential contrast error.

Interpolation used 13,671 of 102,541 points. The large energy contrast error limits interpretation. A later metadata audit identified a bundled decoder but stopped before any numerical replay.

Last review [27](../../archive/swarm/karla-reports/reviews/27.md) · blocked or inconclusive.

## Scoring

Compare energy accuracy, uncertainty and acquisition time. Historical interpolation checks frequency error at omitted points and relative error of derived contrast.

## Data and access

The 286 MB CoPc HDF5 file passed integrity checks. Its compression filter 32000 fell outside the approved reader policy. Runtime validation and permission to read a crop are missing.

## Reproduction

Review 27 describes the historical crop. The later schema and decoder reports explain the stop. No approved numeric replay is available.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.5 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Keep numerical work blocked pending a validated reader, complete schema checks and explicit crop permission.

## Delivery requirements

An energy reconstruction with separated contributions, confidence estimates and acquisition costs is outstanding.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
