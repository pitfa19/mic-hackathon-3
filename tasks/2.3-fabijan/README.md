# 2.3 · Match graphene cascades

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L478-L492) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P0 · medium effort · Replayed gain

Match tunnelling spectra to simulated graphene cascades and identify where the theory fails.

[Baseline](../../tasks/2.3-fabijan/baseline) · [Solutions](../../tasks/2.3-fabijan/solutions) · [Data](../../tasks/2.3-fabijan/data) · [Research](../../tasks/2.3-fabijan/research) · [llm-ml notes](../../shared/llm-ml/BASELINE.md)

**Local evidence** · Weighted near hits rose from 110/120 to 114/120 on 60 public cases. Hard exact hits fell 15 → 13.

Profiled correlation gained two medium hits. Hard near hits stayed at 18/20. Only four near-hit decisions changed and the paired test gave p = 0.625. The result is sensitive to the development sample. Independent local replay (synthetic diagnostic). An extra exact match left weighted error unchanged at 8.333%. Independent synthetic check. Joint fitting cut weighted misses from 26 to 17 of 72 but lost the exact match for hard case 14. The guard failed. Independent synthetic check. Alignment reduced weighted offset misses from 41 to 28 of 72 on replay. Earlier exact-match regressions still block adoption. On precomputed spectra with simulated offsets, the veto tied alignment at 54 weighted misses out of 192 and lost five exact matches without recovering any. Independent replay on precomputed spectra. Shared shift and alignment both recovered 43 of 96 exact codes. Weighted offset misses rose from 66 to 68 of 144. Only 59_2_high changed near-match status. On exposed spectra, alternate columns tied alignment at 73 weighted misses and lost one hard exact match against scale. On exposed development spectra, reserved-column fitting reduced exact matches from 41 to 21 of 96. Weighted offset misses rose from 66 to 79 of 144. On exposed spectra, review 123 cut weighted offset misses from 44 to 40 versus alignment. Four exact matches were lost against scale, vetoing the earlier pass.

Last review [25](../../archive/swarm/karla-reports/reviews/25.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

Weight easy, medium and hard near hits by 1, 2 and 3. The pinned scorer accepts angle error up to 0.021°, screening error up to 1.0001 and coupling-ratio error below 0.000001.

## Data and access

The original Cascade Hunters release has 86 templates, 60 public cases and 240 organizer-scored cases. Keep replacement IDs and real experiments separate from this replay.

## Reproduction

With the original kit and a saved development CSV, run python3 -m cascade_hunters.score t23_my_dev.csv from llm-ml. Confirm the original IDs against review 25 before comparing results.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 2.3 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Audit all four changed near-hit decisions and the two lost hard exact hits.
2. Compare normalized profiles and intensity matching with the same template bank and costs.
3. Map real spectra to the closest templates and flag residuals outside simulated variation.

## Delivery requirements

Prepare parameter predictions for the requested roster and real-sample comparisons with failure examples. Development results are not an organizer evaluation.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
