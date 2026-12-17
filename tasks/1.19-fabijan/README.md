# 1.19 · TileBac membrane image assessment

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L309-L336) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md) · [Worker brief](RESTART.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P2 · unknown effort · Baseline

Locate apparent gaps in bacterial inner and outer membranes and quantify their count, missing length, distribution and measurement reliability on TileBac cryo-EM images.

[Baseline](../../tasks/1.19-fabijan/baseline) · [Data](../../tasks/1.19-fabijan/data) · [Research](../../tasks/1.19-fabijan/research) · [bio-seg notes](../../shared/bio-seg/BASELINE.md)

**Local evidence** · Historical inner-region overlap 0.866 on 52 tiles. No discontinuity score.

The M5 laptop ran YOLOv11 on 52 public 640-pixel test tiles. Outer-class overlap was 0.065 directly, 0.456 when comparing rings and 0.868 when comparing enclosed regions. The mask convention matters. Karla and mini checks of bytes and generated polygons produced no real gap result. The single-fetch rule, closed model loading and compute caps were internal historical choices.

[Current restart brief](../../tasks/1.19-fabijan/RESTART.md) · Pre-restart review [09](../../archive/swarm/karla-reports/reviews/09.md) · blocked or inconclusive.

## Scoring

Report gap locations, counts, lengths and continuity, with per-image overlays. Region IoU measures mask overlap. No verified independent break annotations or official break scorer were found. Treat ambiguous sites explicitly.

## Data and access

The organizer lists benchmark annotations, raw and normalized tiles, stitched montages, five model families and benchmark code. The flagella collection is separate. All 52 test JPEGs passed a fresh hash check on Karla. The test annotations describe 57 inner and 57 outer regions. The audited Karla weight directories contained placeholder notes.

## Reproduction

Use the archived tilebac_infer.py with the organizer 640-YOLOv11 weights and 640-pixel COCO test split to reproduce the laptop overlap baseline. Preserve the three outer-mask conventions. Source montage independence and model training exposure remain unverified.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.19 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Worker running on Karla with personal Codex Astra 6.2 High Fast. Stage the organizer membrane inputs and replay the 52-tile baseline.
2. Show one real apparent gap and one likely artifact with source crops, registered context where available and uncertainty.
3. Measure both membranes, report unresolved sites and deliver spatial summaries with independent replay evidence.

## Delivery requirements

Remaining deliverables include real-image gap measurements and overlays, spatial and morphology summaries, and an assessment of reliability supported by the available reference evidence.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
