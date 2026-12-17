# 1.1 · Aspirin diffraction indexing

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L4-L14) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Preliminary

Assign reflection indices consistently when two crystal axes differ by only 0.3%.

[Baseline](../../tasks/1.1-fabijan/baseline) · [Data](../../tasks/1.1-fabijan/data) · [Research](../../tasks/1.1-fabijan/research) · [data-access-a notes](../../shared/data-access-a/BASELINE.md)

**Local evidence** · Karla replay A indexed 507 of 664 real frames and used 275 for merging. The worker reports recovery of a 13-atom aspirin model in its charge-flipping runs. Independent replay and agreement with the reference remain to be verified.

In the earlier run, 46 of the 59 provisional frames admitted an alternative axis assignment under a changed detector model. The team calibration rule excluded all 59 from the confidence-filtered table. Earlier peak counts, synthetic targets and confidence cutoffs document prior experiments only.

[Current restart brief](../../tasks/1.1-fabijan/RESTART.md) · Pre-restart review [34](../../archive/swarm/karla-reports/reviews/34.md) · blocked or inconclusive.

## Scoring

Use only the unit-cell dimensions and angles. The organizers try to solve the aspirin structure from the indexed reflections and intensities. No local reference score exists.

## Data and access

Karla contains all 666 entries in the saved OneDrive inventory: 664 TIFFs, datainfo.txt and the reference CIF. Follow RESTART.md for provenance, geometry and the Slack cross-check.

## Reproduction

Follow RESTART.md for the Karla raw-data and export paths. The original experimental result is in execution-20261217T1059Z/1.1/result.json on the mini.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.1 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Verify the recovered model and both axis settings against the final replay and reference.
2. Document which experimental frames contributed to the merge and any unresolved assignments.
3. Package the verified reflection table and runnable structure recovery workflow.

## Delivery requirements

Supply runnable software, instructions and h, k, l and intensity. Record independent structure replay, the final axis assignment and comparison with the supplied reference.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
