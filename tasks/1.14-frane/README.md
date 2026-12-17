# 1.14 · Reconstruct sparse force curves

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L234-L246) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Frane](../../team/FRANE.md) · P0 · medium effort · Replayed gain

Recover full force curves from fewer samples while preserving peak force and adhesion.

[Baseline](../../tasks/1.14-frane/baseline) · [Solutions](../../tasks/1.14-frane/solutions) · [Research](../../tasks/1.14-frane/research) · [nanosurf notes](../../shared/nanosurf/BASELINE.md)

**Local evidence** · On 2,500 final curves scored once, 15 of 150 points: curve error 7.21% with straight lines and 1.07% with ours, adhesion error 4.94% and 0.53%. Peak is a tie. Neighbouring rows of one map, not independent cases.

Backward scan 6.18% to 1.07%. Final curves are 25 rows of the training map, not 2,500 independent cases. At 15 points on development rows about 94% of the gain over straight lines (5.70%) is learning (1.33% with even points) and 6% point choice (1.06%); the mean curve alone has 14.26%, a cubic spline 5.51%. With 8 points 15.94% to 1.52%, with 38 points 3.80% to 0.63%. Counting calibration curves and model, 10,000 curves take 3.02 MB raw, 1.66 MB lossless and 2.29 MB for the headline model with 7,000 calibration curves; 1,000 calibration curves give 0.67 MB at 1.12%. A simpler learned version loses on a new material without new full curves (4.02% for straight lines, 10.79% learned), but with 50 full curves it won on 12 of 12 Bruker maps (about 7 times smaller curve error on development maps, 5.5 times on three final maps). On a third set of polymer blends the plan's main claim (5, 10 and 25% of the points) failed, mostly on adhesion, while 13 and 26 points passed on all 4 independent areas. A constant force offset of 25% raises our error from 1.06% to about 12%; an offset-safe version stays at 1.08% but fails its own rule at 8 points and was never scored on the final rows. 15 points cannot give stiffness. No independent review yet (the archived one covers an older blend). Fabijan's separate audit (not our final version): median and tail error improved, 15-point peak and worst 38-point adhesion worsened.

Last review [04](../../archive/swarm/karla-reports/reviews/04.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

Compute root mean squared error over all 150 samples divided by each curve’s range. Compare medians, 95th percentiles, extrema and bytes at 15 and 38 samples.

## Data and access

The nanosurf 2.0.7 package includes one 14.8 MB SBS-PS polymer map (MIT licence). The second set is 12 Bruker PeakForce maps from 4TU.ResearchData (CC BY-NC-SA 4.0, 880 MB, not stored). The third set is force volume maps of polymer blends from Zenodo record 15326266 (CC BY-NC-ND 4.0, numbers only, not stored here). The original multi-probe collection requires access.

## Reproduction

In tasks/1.14-frane/solutions/frane run `uv run reproduce.py`. It scores development rows 0-69 and prints the saved final numbers. The final numbers come from rows 75-99, scored once on 16 Dec. `uv run second_dataset/reproduce.py --download` repeats one Bruker map. The offset and third dataset commands are in the solution README. Do not use solutions/p13_t114_pod.py for new tests, it scores rows 50-99. `python3 -m unittest test_ladder_datasize` rebuilds the baseline ladder and the data-size totals from saved rows. `uv run ladder/ladder.py` repeats the ladder on development rows.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.14 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Frane writes the paper text, description and narration listed in submission/OWNER_TODO.md. The draft video is out of date and was not re-rendered, see OWNER_TODO.md.
2. Run the final version, not only the simpler one, on a new material with 0, 50 and 200 full curves.
3. Ask Nanosurf whether the instrument can store fewer points, and test on their multi-probe set.

## Delivery requirements

Package in submission/ with paper, figures and video draft. Nothing public or submitted.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
