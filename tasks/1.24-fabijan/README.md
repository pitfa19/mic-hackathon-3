# 1.24 · Track MoS₂ defects across voltages

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L401-L414) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md) · [Worker brief](RESTART.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P1 · high effort · Preliminary

Correct scan drift, track individual defects and extract current versus voltage relative to the surrounding film.

[Baseline](../../tasks/1.24-fabijan/baseline) · [Solutions](../../tasks/1.24-fabijan/solutions) · [Data](../../tasks/1.24-fabijan/data) · [Research](../../tasks/1.24-fabijan/research) · [data-access-b notes](../../shared/data-access-b/BASELINE.md)

**Local evidence** · Assignment gave the lowest repeat error on 45 shared trace pairs at 0.09021 nA, versus 0.10058 for discovery and 0.10302 for tracking.

Work spanned the laptop, mini and Karla. Earlier recovery counted 243 of 328 scans. The first 82 were complete. On 45 shared trace pairs assignment had repeat error 0.09021 nA, versus 0.10058 and 0.10302 for the comparison methods. Repeats cannot establish identity at an invisible bias. Keeping the second field sealed indefinitely and limiting the run to 16 starts and 55 minutes were team choices.

[Current restart brief](../../tasks/1.24-fabijan/RESTART.md) · Pre-restart review [29](../../archive/swarm/karla-reports/reviews/29.md) · blocked or inconclusive.

## Scoring

Compare absolute current disagreement between repeat scans on identical links. Track coverage and independently validate defect identity across voltages.

## Data and access

UC Merced supplies four sets of 82 raw IBW scans plus rendered references. Sets 1 and 2 revisit two defects in an 85 × 85 nm field. Sets 3 and 4 revisit one defect in a 10 × 10 nm field. Each field is swept in both directions in 0.1 V steps between −2 and +2 V with duplicate scans. The numbered Slack channel added no files or instructions.

## Reproduction

Run python3 validation/verify_tables.py in solutions/identity for the new synthetic comparison. Run python3 check.py in solutions/validation and solutions/tracking for earlier results and open solutions/tracking/evidence.html for current curves.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.24 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Worker running on Karla with personal Codex Astra 6.2 High Fast. Return the first review in the approved brief.
2. Inventory all 328 expected scans and distinguish the two fields and opposite sweeps.
3. Recover defect and local-background curves with registration errors and unresolved identities.

## Delivery requirements

Deliver paired-sweep tracks, I–V curves and unreliable bias ranges for both fields.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
