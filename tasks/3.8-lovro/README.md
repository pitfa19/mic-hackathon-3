# 3.8 · Automate TEM focus and probe correction

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L718-L729) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Lovro](../../team/LOVRO.md) · P0 · high effort · Replayed gain

Align the simulated microscope using only observations within each acquisition budget.

[Baseline](../../tasks/3.8-lovro/baseline) · [Solutions](../../tasks/3.8-lovro/solutions) · [Results](../../tasks/3.8-lovro/results) · [Research](../../tasks/3.8-lovro/research) · [Lovro](../../tasks/3.8-lovro/solutions/lovro) · [temview notes](../../shared/temview/BASELINE.md)

**Local evidence** · Official evaluate.py, final solution: leaderboard 99.95 on 110 seeds never used for tuning (TEM 99.9 on 300–339, corrector 100 on 400–449), 100.0 on dev 1–10. Earlier independent replay: TEM 93.6 → 98.1, corrector zero.

The corrector is solved by a differential Ronchigram measurement: every one of 60 unseen corrector seeds scores 100, worst phase error 0.96 × π/4 at 30 mrad. TEM focus and stigmation score 99.9 after refining the specimen offset to −1.4 nm. All 170 evaluated episodes succeeded with no budget or time-limit overruns, using 15 of 60 TEM and about 40 of 150 corrector acquisitions. Developer result on the organizer evaluator, not yet independently replayed. Synthetic residual fell from 0.00928 to 0.00821 against robust projection. The paired 95% gain interval nearly touched zero. The order advantage came from cases with drift. Independent local replay (synthetic diagnostic). Robust quadratic fitting reduced residual error by a factor of 2.762. Independent synthetic check. Quadratic fitting lost on both earlier panels. Its replay timed out. Linear fitting beat ABBA on 106 of 144 groups. Independent synthetic check. Cubic fitting reduced mean residual to 0.005250 from 0.011980 for linear and 0.013457 for quadratic. All three panels passed. On uncurved cases the mean was 0.075% worse than linear. This comparison includes pilot fitting and burst rejection. Independent synthetic check. Cubic fitting reduced mean residual from 0.010313 for linear to 0.005682. Removing coordinate rejection reached 0.005577. No reliable benefit from rejection. Independent synthetic check. With identical pilot weights, masking won 35 and lost 37 burst groups. Average loss was 0.005121879 versus 0.005121843 without masking. Independent synthetic replay. With identical pilot weights, all 72 clean estimates matched. Offset fitting improved on both controls at only one of four curvatures. Both mean intervals included zero. Synthetic replay. Pilot and weight hashes matched. All 144 clean comparisons tied. Burst gains varied with curvature and the mean difference against no burst correction was below 0.00000001. Synthetic replay. Signed masking matched both controls in all 72 clean groups. Burst error rose against both at curvature 0.025. Block preserved 72 clean outputs. Burst correction lost three curvature comparisons against signed despite lower signal influence.

Last review [10](../../archive/swarm/karla-reports/reviews/10.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

Average TEM and corrector scores on hidden seeds. TEM uses optical phase error with 60 calls. The corrector uses worst phase error within 30 mrad with 150 calls.

## Data and access

The local TEM-view kit and simulator revision 54f8bba supplied practice seeds 1 to 10. Secret evaluation seeds remain unavailable.

## Reproduction

From TEM-view-hackathon-2026/challenges/02-auto-alignment run python evaluate.py with solutions/final/submission.py and --seeds 1-10, then 300-339 and 400-449. Compare with the saved results_*.json.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.8 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Replay solutions/final/submission.py independently on fresh seeds before treating 99.95 as verified.
2. Check the corrector margin, worst case 0.96 × π/4, on seeds beyond 449.
3. Freeze the final submission and record acquisition and time costs per task.

## Delivery requirements

Package an autonomous policy for both simulated tasks, including call counts and optical errors. Practice scores carry no official credit.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
