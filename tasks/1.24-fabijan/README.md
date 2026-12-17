# 1.24 · Track MoS₂ defects across voltages

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L401-L414) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P1 · high effort · Preliminary

Correct scan drift, track individual defects and extract current versus voltage relative to the surrounding film.

[Baseline](../../tasks/1.24-fabijan/baseline) · [Solutions](../../tasks/1.24-fabijan/solutions) · [Data](../../tasks/1.24-fabijan/data) · [Research](../../tasks/1.24-fabijan/research) · [data-access-b notes](../../shared/data-access-b/BASELINE.md)

**Local evidence** · Assignment gave the lowest repeat error on 45 shared trace pairs at 0.09021 nA, versus 0.10058 for discovery and 0.10302 for tracking.

On 50 blind synthetic movies the planned three-way vote scored 0.95304 pair F1. Geometry plus drift scored 0.95979 against 0.94727 for the prior tracker. It kept 42 of 42 moves and joined 2 of 42 replacements. All methods missed 0.981. Physical identity remains unresolved. In a separate replay on 1,280 synthetic groups, rejecting unstable links reduced weighted loss from 0.36083 to 0.32916. Recall fell from 99.45% to 99.04%. It still linked 11,427 of 11,520 indistinguishable replacements. Independent local replay (synthetic diagnostic). Adding density created 119 more false links on replacement cases. Keep n399 for this loss. The separate blind movie evaluation measures a different objective. Independent synthetic check. The veto reduced loss by 5.53% against uniform and 19.29% against n399, mostly on lookalikes. Against n399, incorrect links on replacement cases fell from 4,532 to 4,151 overall but rose by 168 in sparse fields. Recall rose by 3.64 percentage points. That passes the original one-sided requirement and exceeds a symmetric two-point tolerance. Physical identity remains unresolved. Independent synthetic check. Loss fell 2.34% against uniform. On sparse rows the veto created 4,399 wrong copy links versus 3,711 for n399. Recall rose by 2.37 percentage points. This passes the directional requirement but exceeds the symmetric tolerance. Independent synthetic replay. Fallback cut wrong copy links from 17,612 to 15,209 against n399, improving every copy condition. Recall fell 4.55 percentage points overall and 9.05 points at high noise. Reject under the two-point limit. Synthetic replay reduced incorrect copy links from 17,834 to 16,221. Recall passed, but 401 of 540 deleted sparse links were correct and loss exceeded the veto control. Scatter gained 5.66 recall points versus n399. On sparse copies it avoided 4,607 misses but added 649 incorrect links. Eight of twelve copy cells regressed.

Last review [29](../../archive/swarm/karla-reports/reviews/29.md) · blocked or inconclusive.

## Scoring

Compare absolute current disagreement between repeat scans on identical links. Track coverage and independently validate defect identity across voltages.

## Data and access

The first field contains 82 scans, two at each of 41 voltages from −2 to +2 V. Recovery recorded 243 of 328 scans. The second field is reserved.

## Reproduction

Run python3 validation/verify_tables.py in solutions/identity for the new synthetic comparison. Run python3 check.py in solutions/validation and solutions/tracking for earlier results and open solutions/tracking/evidence.html for current curves.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.24 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Measure drift with independent landmarks and obtain a separate identity signal before linking defects across gaps.

## Delivery requirements

Supply aligned maps, per-defect and background curves, and bias ranges with unreliable tracking.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
