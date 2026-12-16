# 1.22 · Rank features across microscopy channels

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L368-L382) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Frane](../../team/FRANE.md) · P2 · high effort · Blocked

Combine surface and chemical images to rank useful sites for a slower follow-up measurement.

[Baseline](../../tasks/1.22-frane/baseline) · [Solutions](../../tasks/1.22-frane/solutions) · [Data](../../tasks/1.22-frane/data) · [Research](../../tasks/1.22-frane/research) · [data-access-b notes](../../shared/data-access-b/BASELINE.md)

**Local evidence** · Brass only, top-40 enrichment 1.294× → 1.376×. All-sample evaluation blocked.

The mixture model improved the selected set but lowered rank correlation from 0.2093 to 0.1638. A 10.0585 µm landmark discrepancy remains unresolved. Metadata alone cannot validate alignment.

Last review [16](../../archive/swarm/karla-reports/reviews/16.md) · blocked or inconclusive.

## Scoring

The brass proxy measures zinc variation in 40 selected tiles relative to all 380. The full brief also requires geometry checks against AFM and uncertainty on all three samples.

## Data and access

An earlier laptop run used the brass archive. The recovery cache contained 121 files but none of the 21 required measurements across brass, polymer and wire.

## Reproduction

An extracted brass package under data-access-b/dl_qd/unz enables `python3 scripts/rank22.py` from data-access-b. Compare against the recorded mixture-model row in swarm/results.jsonl. Complete replay needs measured exports.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.22 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Keep blocked until authorized measured arrays and independent landmarks are available for the three samples.

## Delivery requirements

Deliver ranked sites, channel evidence, surface comparisons, uncertainty and follow-up recommendations across all samples.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
