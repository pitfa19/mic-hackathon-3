# 1.16 · SPARE low-exposure SEM recovery

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L262-L276) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Deferred** · [Fabijan](../../team/FABIJAN.md) · P2 · unknown effort · Blocked

Reconstruct a patterned film from fewer microscope frames and outline its defects.

[Baseline](../../tasks/1.16-fabijan/baseline) · [Data](../../tasks/1.16-fabijan/data) · [data-access-a notes](../../shared/data-access-a/BASELINE.md)

**Local evidence** · Four synthetic frames reached 28.20 dB and 0.9095 Dice overlap. No experimental score.

The synthetic example uses a known stripe period. Single-frame quality was 13.21 dB. The result gives no evidence of performance against the 64-frame experimental baseline.

No independent review in this snapshot.

## Scoring

The hidden evaluation requires minimum similarity, then rewards reconstruction quality, low beam current and fewer frames. Defect shapes are checked separately.

## Data and access

Deferred. The organizer repository returned HTTP 404. Raw film stacks, beam currents, frame counts and development rules are missing.

## Reproduction

The recorded synthetic example is `python3 spare16.py` from data-access-a. Experimental replay requires the missing release.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.16 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Keep deferred until the organizer releases authorized stacks, current and frame metadata, and evaluation rules.

## Delivery requirements

A real reconstruction, defect outlines, current and frame count are still missing.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
