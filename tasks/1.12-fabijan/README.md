# 1.12 · Grade silicon AFM scans

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L205-L218) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Preliminary

Score silicon image quality so that real surface detail can be distinguished from noise and tip wear.

[Baseline](../../tasks/1.12-fabijan/baseline) · [Solutions](../../tasks/1.12-fabijan/solutions) · [nanosurf notes](../../shared/nanosurf/BASELINE.md)

**Local evidence** · Silicon Clara series. Zero misses on 96 ordered degradation steps versus 32 for each control. No noise or spike warnings fired.

15 of 21 adjacent pairs at the same recorded location passed registration. The synthetic noisy blur scored 0.751 versus 0.636 for the original. A high score cannot certify tip condition or drive optimization by itself.

No independent review in this snapshot.

## Scoring

Count incorrect orderings on controlled degradation steps. Check individual warning triggers separately. No official score or wear labels.

## Data and access

Open since 17 December: 40 silicon scans in four series on the organizer’s Google Drive. No labels for noise or tip wear and no stated licence. The earlier proxy used the SBS-PS polymer example.

## Reproduction

From solutions/silicon run python3 -B check_review.py for the saved comparison. The README documents replay from the original silicon files.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.12 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Test a noise-resistant blur check and independently verify warning thresholds.

## Delivery requirements

Include matched-scan evidence and the noisy blur failure. Tip wear remains unvalidated.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
