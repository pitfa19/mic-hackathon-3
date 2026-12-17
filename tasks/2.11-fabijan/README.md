# 2.11 · Single-bond kinetics

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L581-L591) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P2 · low effort · Preliminary

Check the reported exact-match comparisons across three example movies.

[Results](../../tasks/2.11-fabijan/results) · [Archived comparison](../../archive/held/gyms-data/RESULTS-211-126.md)

**Local evidence** · 15 December report. Pooled exact match rose from 0.37375 to 0.46674 against the refitted rolling control, a gain of 9.30 percentage points.

One set of unequal weights fits all four rows within rounding. Equal weighting fits none. The 0.412656 in-sample control used different evaluation conditions. The private test was not scored.

No independent review in this snapshot.

## Scoring

Exact match is the fraction of labelled positions with the correct count. Pooled scores weight movies by labelled positions.

## Data and access

Printed aggregate scores from the 15 December report only. The table omits individual movie weights.

## Reproduction

From the repository root run `python3 -B tasks/2.11-fabijan/results/score-check/check.py`. Run `test_check.py` in the same folder for regression checks. Both use the printed table only.

## Next decision

1. Keep pooled values labelled as reported until the original movie counts are available.

## Delivery requirements

Keep the archived example scores separate from any official evaluation. No submission scheduled.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
