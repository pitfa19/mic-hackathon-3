# 1.20 · Measure interatomic distances in STEM

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L338-L351) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Done** · [Fabijan](../../team/FABIJAN.md) · P0 · medium effort · Preliminary

Locate atomic columns with subpixel precision and measure distances within and between layers.

[Baseline](../../tasks/1.20-fabijan/baseline) · [Solutions](../../tasks/1.20-fabijan/solutions) · [Data](../../tasks/1.20-fabijan/data) · [Research](../../tasks/1.20-fabijan/research) · [recon-a notes](../../shared/recon-a/BASELINE.md)

**Local evidence** · On ten simulated geometries, mean spacing error was 0.373 pm clean and 0.559 pm noisy, versus 0.571 and 0.750 pm for Atomap with the same fit.

Averaging across repeated rows helps estimate periodic spacings. In a separate test, it retained only 0.400 pm of an isolated 7 pm shift. The local fit before averaging recovered 6.941 pm. The independent synthetic review gave 0.255 pm vs 0.448 pm over 40,417 shared pairs. No experimental or α-phase validation. On 40 new synthetic geometries, cross-prediction lowered average error from 0.4760 to 0.4291 pm but raised multi-site motion error from 0.7693 to 1.8037 pm. All three candidates failed both local motion checks. Independent local replay (synthetic diagnostic). Motion correction reduced error by 23.64% against A0. The earlier multi-site failure still prevents promotion. Independent synthetic check. Sharing motion reduced error on active clusters from 0.771 to 0.499 pm. The overall reduction remained uncertain and the static, isolated and smooth subsets worsened. Independent synthetic check. Conditional fitting reduced overall error from 0.33706 to 0.33361 pm against probability. The stricter clustered comparison passed replay after failing both earlier panels. Independent synthetic replay. Omitting three sites from the background fit worsened active error on 28 of 48 clustered geometries versus conditional fitting. The average change against Birch was inconclusive. No sites were missed. Synthetic replay increased clustered error from 0.72260 to 0.73894 pm against conditional fitting. The paired 95% increase interval was 0.00630 to 0.02769 pm. Curvature cut clustered error from 0.651523 to 0.651094 pm versus conditional. The adjusted upper difference of +0.004306 pm leaves improvement uncertain.

[Independent synthetic review](../../tasks/1.20-fabijan/solutions/metrology/evidence/audit/summary.csv) · Separate from the archived review counts.

## Scoring

Match columns within 0.5 Å. Compare mean and standard deviation of errors in picometers against Atomap under identical scoring, including missed and extra columns.

## Data and access

The mini retains the original 1,000 simulated β-In₂Se₃ images, model weights and predictions. The projected test and independent review used 12 and 8 geometries. Ten new simulated structures tested repeated spacings, and 12 separate geometries tested single-column motion.

## Reproduction

Follow solutions/metrology/README.md. The full M4 replay reproduced all seven checkpoints. Two regenerated pixels changed 80 of 2,642 aggregate rows, with a maximum absolute difference of 1.30 × 10⁻⁷. The affected predictions matched exactly with the original pixels.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.20 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Validate isolated shifts with local fits on independent images. Keep the pooled estimate for periodic spacings only.

## Delivery requirements

Local simulation tests complete. The solution includes the scorer, aggregate results and replay instructions. The mini retains full coordinates and distance tables. No official evaluation or submission.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
