# 1.12 · Grade silicon AFM scans

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L205-L218) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Deferred** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Blocked

Score silicon image quality so that real surface detail can be distinguished from noise and tip wear.

[Baseline](../../tasks/1.12-fabijan/baseline) · [nanosurf notes](../../shared/nanosurf/BASELINE.md)

**Local evidence** · Polymer proxy only. Gradient agreement fell from 0.809 to 0.757 with added noise and row offsets.

The test shows sensitivity to injected degradation in one polymer scan. The original noise level is unknown and no silicon or tip-wear examples were evaluated.

No independent review in this snapshot.

## Scoring

The brief asks for a quality score with examples. The offline proxy measures agreement of horizontal and vertical gradients between forward and reverse scans. No silicon reference score exists.

## Data and access

The original silicon image stack requires authorized access. The Nanosurf 2.0.7 package includes an SBS-PS polymer example for an offline demonstration only.

## Reproduction

Inspect the recorded t112_quality.py output in nanosurf/BASELINE.md. The listed python3 t112_quality.py command from nanosurf uses only the package example and cannot reproduce the silicon task.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.12 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Deferred until an authorized silicon stack, acquisition metadata and independent quality references are available. No instrument work.

## Delivery requirements

A silicon quality score and examples distinguishing signal, artifacts and tip degradation are still missing.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
