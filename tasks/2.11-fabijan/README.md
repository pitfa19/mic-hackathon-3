# 2.11 · Single-bond kinetics

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L581-L591) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md) · [Worker brief](RESTART.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P2 · low effort · Preliminary

Check the reported exact-match comparisons across three example movies.

[Results](../../tasks/2.11-fabijan/results) · [Archived comparison](../../archive/held/gyms-data/RESULTS-211-126.md)

**Local evidence** · 15 December report. Pooled exact match rose from 0.37375 to 0.46674 against the refitted rolling control, a gain of 9.30 percentage points.

The archived table gives pooled exact match 0.37375 for the refitted control and 0.46674 for the comparison, a gain of 9.30 percentage points. Unequal weights can fit the rounded rows. Per-movie denominators and independent physical validation are missing. The run host for the original table is unverified.

No independent review in this snapshot.

## Scoring

Exact match is the fraction of labelled positions with the correct count. Pooled scores weight movies by labelled positions.

## Data and access

The organizer’s scientific task concerns single-bond kinetics from particle diffusion. Its Zenodo record lists Phage_tracking_kinetics_hackaton.zip (636,623,776 bytes), a separate archive from task 1.26. The numbered Slack channel added no files. The prepared reporting task uses release metadata and the printed table of three example movies.

## Reproduction

From the repository root run `python3 -B tasks/2.11-fabijan/results/score-check/check.py`. Run `test_check.py` in the same folder for regression checks. Both use the printed table only.

## Next tests after restart

1. Worker acknowledged on Karla with personal Codex Astra 6.2 High Fast. Return the first review in the approved brief.
2. Replay the printed movie table and pooled exact-match arithmetic.
3. Show the role of missing denominators and compatible weights in the published comparison.

## Delivery requirements

Deliver reproducible aggregate checks and unresolved evidence gaps. The mechanistic question remains open.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
