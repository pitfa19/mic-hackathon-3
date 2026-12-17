# 2.5 · Fast TEM image simulation

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L508-L520) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P0 · high effort · Replayed gain

Generate a seamless atomic-resolution TEM image from a specimen description while reducing simulation cost.

[Data](../../tasks/2.5-fabijan/data) · [Research](../../tasks/2.5-fabijan/research) · [mlm3-physics notes](../../shared/mlm3-physics/BASELINE.md)

**Local evidence** · Full-frame control 0.33875 vs frozen taper 0.33862 and coarse 0 on 17 local specimens. Film only.

No object-resolution improvement appeared. Reducing tile mismatch 283-fold changed no seam penalty. The whole-frame method took 32.10 ms vs 167.72 ms for the later tiled method in the same tracing setup. Independent local replay (exposed development only). The candidate raised loss from 43.972% to 44.128% with regressions in object and seam scores. Independent synthetic check. Detail correlation increased by 0.00119 overall. Under contrast reversal it decreased by 0.00485 against the thickness control, with losses on all three seeds. Independent synthetic check. Local fitting raised high-frequency correlation from 0.09995 to 0.17764 in reversed contrast. All three methods had zero mean object-resolution gain. In synthetic replay local correction reduced the mean object resolution score by 0.002994 versus thickness. Only one seed changed the score. It gained 0.04490 with the right sign and lost 0.22452 with the wrong one. Independent synthetic replay. All 12 improved frequency crossings among 120 comparisons came from two objects where matched blur crossed at bin zero. High-frequency detail and film scores worsened. No resolution gain established. All 60 eligible film hashes matched blur. Both changed object crossings used the wrong sign on synthetic replay. Wrong signs reduced high-frequency correlation in all ten synthetic scenes against matched blur. Five correct-sign window crossings improved and seven wrong-sign crossings worsened. Review 123 found worse high-frequency detail in every wrong-sign condition versus blur.

Last review [38](../../archive/swarm/karla-reports/reviews/38.md) · negative. Earlier gain [06](../../archive/swarm/karla-reports/reviews/06.md) still stands. Credit applies only to the replayed comparison.

## Scoring

The 17-specimen score combines particle and crystal resolution, film spectrum and a seam penalty. Report time and peak memory per 1024 × 1024 image.

## Data and access

The MLM3 description benchmark is available separately. Four calibration patches contained only film. The last access check found the additional NOMAD raw directory unpublished.

## Reproduction

Compare aggregate scores in review 06 and timings in review 38. The 17 individual scores are missing from review 06. Only the sample data description is tracked here. Full replay needs the matching kit and frozen full-frame implementation.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 2.5 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Confirm that an exposed input has eligible particle or crystal windows before fitting.
2. Compare a distinct object-sensitive signal against the whole-frame filter at equal inputs.
3. Report signed per-specimen gains, seams, wall time and memory together.

## Delivery requirements

Provide generate(description), seam checks and resource comparisons for all 17 specimens. Identify the absence of object-resolution gains.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
