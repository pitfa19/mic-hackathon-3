# 1.26 · Viral attachment

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L435-L443) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P2 · low effort · Preliminary

Check the reported simulation scores and label agreement separately.

[Results](../../tasks/1.26-fabijan/results) · [Archived comparison](../../archive/held/gyms-data/RESULTS-211-126.md)

**Local evidence** · 15 December report. Simulated macro F1 rose from 0.85475 to 0.93849. Agreement across wells rose from 0.66941 to 0.77671.

The separate simulation-to-well comparison fell from 0.64158 to 0.63365. Agreement with previous labels cannot establish physical accuracy.

No independent review in this snapshot.

## Scoring

Descriptive only. No official scorer. Macro F1 averages the four class scores equally.

## Data and access

Printed aggregate scores from the 15 December report only.

## Reproduction

From the repository root run `python3 -B tasks/1.26-fabijan/results/score-check/check.py`. Run `test_check.py` in the same folder for regression checks. Both use the printed table only.

## Next decision

1. Check the rounding assumptions independently before citing the reported gain. Keep the negative comparison visible.

## Delivery requirements

Keep the local comparison descriptive and identify the origin of each label. No submission scheduled.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
