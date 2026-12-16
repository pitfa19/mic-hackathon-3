# 1.18 · Check atomic measurements after denoising

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L293-L307) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Deferred** · [Fabijan](../../team/FABIJAN.md) · P2 · medium effort · Blocked

Flag enhanced images where atom detection or position measurements become unreliable.

[Solutions](../../tasks/1.18-fabijan/solutions) · [Research](../../tasks/1.18-fabijan/research) · [dl4em notes](../../shared/dl4em/BASELINE.md)

**Local evidence** · Historical experimental F1 fell from 0.9436 to 0.9274 after smoothing across ten images.

Smoothing improved matched position error from 0.4103 to 0.2609 pixels but doubled misses from 25 to 51. The synthetic test improved from 0.8429 to 0.9692 F1. The experimental reversal makes transfer the main issue.

Last review [05](../../archive/swarm/karla-reports/reviews/05.md) · blocked or inconclusive.

## Scoring

Use one fixed finder, match columns one-to-one within two pixels and report missing and extra columns, position error and error at retained coverage. Keep scene variants grouped.

## Data and access

Deferred. Historical laptop results exist, but the available release combines validation and hidden evaluation content. The nine-group validation export is unavailable.

## Reproduction

The baseline table separates synthetic and experimental results. Review 05 documents the missing inputs. No isolated validation replay is available.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.18 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Keep deferred until a permitted numeric export isolates the nine validation groups from hidden evaluation data.

## Delivery requirements

The notebook still needs grouped validation, failure overlays, coverage curves and a separate authorized transfer check.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
