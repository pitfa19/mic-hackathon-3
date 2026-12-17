# 1.19 · TileBac membrane image assessment

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L309-L336) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P2 · unknown effort · Baseline

Assess the reliability of membrane measurements in annotated microscopy images.

[Baseline](../../tasks/1.19-fabijan/baseline) · [Data](../../tasks/1.19-fabijan/data) · [Research](../../tasks/1.19-fabijan/research) · [bio-seg notes](../../shared/bio-seg/BASELINE.md)

**Local evidence** · Historical inner-region overlap 0.866 on 52 tiles. No discontinuity score.

On 210 held-out abstract polygon pairs, pixel-centre sampling gave 0.01134 mean absolute overlap error. Exact geometry gave about 1.3e-13. This tests metric arithmetic only. The historical score is unchanged. The earlier model and annotations use different outer-region definitions. Training overlap is unknown. The later recovery check produced no new score. On 1,200 abstract polygon shifts, two methods tied at zero magnitude error. An axis swap can pass this metric. No biological inputs or weights were used. On 48 abstract polygons, contour matching reduced shift magnitude error from 0.1881 to 0.0045 px. Only generated shapes were used. Independent synthetic check. On abstract polygons, contour error was 26.24 times lower than area correlation and 2.11 times lower than edges. Five occluded shifts failed. Independent synthetic check. Boundary capping raised incorrect shifts on abstract polygons from five to thirteen against uncapped contour. Retain uncapped contour. Independent synthetic check. On abstract polygons, both corrected shifts came from one polygon. One remaining error had the correct length and a 90 degree direction error. The paired interval reached zero. Independent synthetic check. On abstract polygons, edge-only voting corrected one of 2,400 vectors versus supported voting. Seven wrong vectors remained. The previous direction regression still blocks promotion. On abstract polygons, area correction saved one direction against joint correction but increased magnitude error. Diagonal support fixed one direction and broke another. Seven corrupted vectors were wrong. All 1,800 clean vectors passed.

Last review [09](../../archive/swarm/karla-reports/reviews/09.md) · blocked or inconclusive.

## Scoring

The recorded metric is region overlap. Independent discontinuity labels are missing, so the requested reliability measure is unavailable.

## Data and access

All 52 opaque files matched the SHA256 roster, totaling 8,076,598 bytes. The metadata lists 114 annotations. The server weight directories contained only placeholder notes. Discontinuity labels remain unavailable.

## Reproduction

Count the 52 JPEGs under bio-seg/dl_tilebac/ds and compare their total size with the roster. The two weight files stay unopened until Fabijan approves loading them in isolation. Average each error series in research/public-1217/evidence.json separately for validation and holdout.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.19 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Define membrane discontinuity from the existing COCO annotations or request labels from the organizer.
2. Decide whether to load the published weights in isolation or train from the 52 annotated tiles.
3. Score reliability against that definition and report it apart from region overlap.

## Delivery requirements

Quantitative reliability and independently supported outputs are outstanding.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
