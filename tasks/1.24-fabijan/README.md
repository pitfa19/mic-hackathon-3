# 1.24 · Track MoS₂ defects across voltages

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L401-L414) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P1 · high effort · Preliminary

Correct scan drift, track individual defects and extract current versus voltage relative to the surrounding film.

[Baseline](../../tasks/1.24-fabijan/baseline) · [Solutions](../../tasks/1.24-fabijan/solutions) · [Data](../../tasks/1.24-fabijan/data) · [Research](../../tasks/1.24-fabijan/research) · [data-access-b notes](../../shared/data-access-b/BASELINE.md)

**Local evidence** · First field, 82 links. Repeat disagreement was 0.04977 nA for assignment and 0.05463 nA for the new tracker. Identity remains unconfirmed.

The new tracker retained 22 of 41 voltage settings per site. It accepted all 16 simulated replacements as continuations. Assignment lost its advantage over raw readings when +1.8 and +1.9 V were omitted together. The return pass favored the new tracker, but the uncertainty interval included no difference.

Last review [29](../../archive/swarm/karla-reports/reviews/29.md) · blocked or inconclusive.

## Scoring

Compare absolute current disagreement between repeat scans on identical links. Track coverage and independently validate defect identity across voltages.

## Data and access

The first field contains 82 scans, two at each of 41 voltages from −2 to +2 V. Recovery recorded 243 of 328 scans. The second field is reserved.

## Reproduction

Follow solutions/field_tracking/README.md. Run python3 test_tracking.py without scan files. The tables and plots are in evidence/. Full recomputation requires the original first-field scans.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.24 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Validate physical identity using an independent reference before interpreting changes in current as properties of a single defect.

## Delivery requirements

Supply aligned maps, per-defect and background curves, and bias ranges with unreliable tracking.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
