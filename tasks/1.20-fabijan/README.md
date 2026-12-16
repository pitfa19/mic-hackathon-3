# 1.20 · Measure interatomic distances in STEM

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L338-L351) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P0 · medium effort · Preliminary

Locate atomic columns with subpixel precision and measure distances within and between layers.

[Baseline](../../tasks/1.20-fabijan/baseline) · [Solutions](../../tasks/1.20-fabijan/solutions) · [Data](../../tasks/1.20-fabijan/data) · [Research](../../tasks/1.20-fabijan/research) · [recon-a notes](../../shared/recon-a/BASELINE.md)

**Local evidence** · Mini simulation, mean absolute pair error 6.702 → 0.567 pm over 100,365 shared pairs.

Image-fitted symmetry reached 0.699 pm across all 122,455 pairs with no missing or extra columns. It recovered 3.049 pm of a 5 pm injected change. A fixed template scored 0.093 pm yet recovered effectively none. The earlier 3.798 pm pilot measured column position, a different endpoint.

No independent review in this snapshot.

## Scoring

Match columns within 0.5 Å. Compare mean and standard deviation of errors in picometers against Atomap under identical scoring, including missed and extra columns.

## Data and access

The mini retains original files and the model. The 237 MB simulated In₂Se₃ archive has 1,000 frames from one crystal. Frames 200 to 999 supplied the local comparison.

## Reproduction

From recon-a, `python3 scripts/peaks120.py data120/x/datasets_In2Se3/N1000_clean10_low0_high90` checks the classical column baseline. Selection records the later distance result. Its complete scorer and raw pair tables are absent here.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.20 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Run Atomap and the candidate through one frozen distance evaluator on matched pairs.
2. Check sensitivity to known spacing changes on independent simulated crystals.
3. Break down mean error and spread by in-plane, out-of-plane and van der Waals gaps.

## Delivery requirements

Provide coordinates, distance tables, matching code and a reproducible Atomap comparison. Independent confirmation is pending.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
