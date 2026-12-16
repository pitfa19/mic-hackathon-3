# 1.24 · Track MoS₂ defects across voltages

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L401-L414) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P1 · high effort · Preliminary

Correct scan drift, track individual defects and extract current versus voltage relative to the surrounding film.

[Baseline](../../tasks/1.24-fabijan/baseline) · [Data](../../tasks/1.24-fabijan/data) · [Research](../../tasks/1.24-fabijan/research) · [data-access-b notes](../../shared/data-access-b/BASELINE.md)

**Local evidence** · Forward links 0.0981 → 0.0546 nA vs phase. Raw wins in reverse. Identity unresolved.

On 82 forward links local tracking cut disagreement by 44.3% against phase alignment. Raw already reached 0.0582 nA. On 68 matched reverse links raw beat local, 0.025870 vs 0.055214 nA. Comparing only the accepted subset changes the question. Version 5 has a plan but no final report in this export.

Last review [29](../../archive/swarm/karla-reports/reviews/29.md) · blocked or inconclusive.

## Scoring

Compare absolute current disagreement between repeat scans on identical links. Track coverage and independently validate defect identity across voltages.

## Data and access

The first field contains 82 scans, two at each of 41 voltages from −2 to +2 V. Recovery recorded 243 of 328 scans. The second field is reserved.

## Reproduction

Review 29 documents repeat contrasts and accepted links. The repository script covers four cached scans and can fetch missing inputs. Full offline tracking code and independent reference tracks are absent.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.24 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Compare assignment, raw and local methods on the same links and separately at full coverage.
2. Check sensitivity by track and by removing contiguous voltage blocks.
3. Validate identity independently before interpreting any current feature as a defect state.

## Delivery requirements

Supply aligned maps, per-defect and background curves, and bias ranges with unreliable tracking.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
