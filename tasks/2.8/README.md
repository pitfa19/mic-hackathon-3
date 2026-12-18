# 2.8 · Recover crystals from STEM

[All tasks](../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L547-L553) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Reviewed** · [Lovro](../../team/LOVRO.md) · P2 · high effort · Baseline

Predict lattice dimensions, atom types and fractional coordinates from simulated STEM images.

[Baseline](../../tasks/2.8/baseline) · [Solutions](../../tasks/2.8/solutions) · [Data](../../tasks/2.8/data) · [Research](../../tasks/2.8/research) · [gyms-data notes](../../shared/gyms-data/BASELINE.md)

**Local evidence** · Formula-grouped training split, 620 held-out rows. Mean lattice length error fell from 0.438 to 0.373 Å. Tight matches fell from 190 to 94. On Lovro's formula-grouped dev split (638 rows), the learned ranker got 172 tight matches (27.0%) against 155 for formula fusion, +17 with a paired interval of [1, 33].

Composition and image features improved the c axis from 0.811 to 0.490 Å but worsened both in-plane axes. The 0.1 Å test uses mean length error per row. It does not measure atom positions. The split held out 393 formulas with zero overlap. The original scorer selected the candidate as its own control. Explicit control selection corrected this without retraining or changing any recorded method error. This comparison uses question metadata, so image-only performance must be reported separately. See research/public-1217/evidence.json for the prior comparisons and limitations.

Last review [09](../../archive/swarm/karla-reports/reviews/09.md) · blocked or inconclusive.

## Scoring

The earlier local diagnostic measured lattice length error and like-element position error after matching. Count species mismatches as failures. No approved independent scorer is available.

## Data and access

Both Parquet files are on Fabijan’s laptop under gyms-data/hf, and the training file matches its recorded SHA256. The release lists 3,155 training and 352 test images. Training IDs carry the chemical formula, which allows grouped splits. The test file includes answers, so only a scorer may read them. Karla verified the 112,712,527-byte training file against its published SHA256. The test file was excluded from this check.

## Reproduction

[Checkout requirements](../../REPRODUCIBILITY.md#task-2-8) · [Submission checklist](../../SUBMISSION.md)

In a fresh private directory run python3 PATH/prep.py TRAIN_PARQUET, python3 PATH/model.py and python3 PATH/score.py in order. PATH is research/public-1217 inside this task. Use only locally generated intermediates.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 2.8 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Test a predeclared per-axis combination on a separate formula split with both mean and tight-match checks.
2. Write a scorer for lattice error and matched position error that alone reads answer columns.
3. Compare formula-constrained retrieval with the learned ranker on the development split before predicting the 352 test images.

## Delivery requirements

The brief requires predicted structures for every test image in csv.zip format, a reproducible environment and a run script. No submission is authorized.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
