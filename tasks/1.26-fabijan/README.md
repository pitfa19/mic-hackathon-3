# 1.26 · Viral attachment

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L435-L443) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md) · [Worker brief](RESTART.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P2 · low effort · Preliminary

Check the reported simulation scores and label agreement separately.

[Results](../../tasks/1.26-fabijan/results) · [Archived comparison](../../archive/held/gyms-data/RESULTS-211-126.md)

**Local evidence** · 15 December report. Simulated macro F1 rose from 0.85475 to 0.93849. Agreement across wells rose from 0.66941 to 0.77671.

The dated comparison used printed aggregates. Simulated macro F1 went from 0.85475 to 0.93849 and agreement with existing labels across wells from 0.66941 to 0.77671. A transfer comparison fell from 0.64158 to 0.63365. The original host that produced the printed scores is unverified. Those software labels are an agreement reference.

No independent review in this snapshot.

## Scoring

Descriptive only. No official scorer. Macro F1 averages the four class scores equally.

## Data and access

The organizer asks about differences in attachment behavior from tracking data. Zenodo lists SARS2_surface_dynamics_hackathon.zip, about 1.25 GB. The public descriptions disagree on cell-line naming and on the time basis of diffusivity. The task Slack discussion concerned team formation. The inventory establishes source availability, not biological validity.

## Reproduction

From the repository root run `python3 -B tasks/1.26-fabijan/results/score-check/check.py`. Run `test_check.py` in the same folder for regression checks. Both use the printed table only.

## Next tests after restart

1. CPU worker running on Karla with personal Codex Astra 6.2 High Fast. Return the first review in the approved brief.
2. Verify aggregate score arithmetic and record the provenance of each printed row.
3. Report rounding, absent denominators and unresolved units under blinded group labels.

## Delivery requirements

Deliver the published-score audit and its limitations. The organizer’s mechanistic question remains open.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
