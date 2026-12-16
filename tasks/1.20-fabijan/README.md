# 1.20 · Measure interatomic distances in STEM

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L338-L351) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P0 · medium effort · Preliminary

Locate atomic columns with subpixel precision and measure distances within and between layers.

[Baseline](../../tasks/1.20-fabijan/baseline) · [Solutions](../../tasks/1.20-fabijan/solutions) · [Data](../../tasks/1.20-fabijan/data) · [Research](../../tasks/1.20-fabijan/research) · [recon-a notes](../../shared/recon-a/BASELINE.md)

**Local evidence** · Independent synthetic review, 40,417 shared pairs. Mean absolute error was 0.255 pm for U-Net, 0.448 pm for Atomap with the same fit and 2.990 pm for standard Atomap.

U-Net found all 23,699 eligible columns with no extras and beat equally refined Atomap on seven of eight review geometries. On the supplied crystal, the adaptive fit traded higher error on unchanged spacings (1.017 vs 0.699 pm across all pairs) for better recovery of an imposed 5 pm shift (4.847 vs 3.049 pm). The review used a single family of simulated structures.

[Independent synthetic review](../../tasks/1.20-fabijan/solutions/metrology/evidence/audit/summary.csv) · Separate from the archived review counts.

## Scoring

Match columns within 0.5 Å. Compare mean and standard deviation of errors in picometers against Atomap under identical scoring, including missed and extra columns.

## Data and access

The mini retains the original 1,000 simulated β-In₂Se₃ images, model weights and predictions. The supplied comparison uses frames 200–999 from one crystal. The projected test and independent review used 12 and 8 new geometries respectively. The three multislice images share one idealized geometry.

## Reproduction

Follow `solutions/metrology/README.md` for environments and inputs. From that directory run `python3 test_metrology.py` and `python3 test_physics.py`. The mini ran the replay stages separately. The combined `bash run.sh` passed a syntax check only.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.20 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Check transfer to α-In₂Se₃ and experimental images before claiming either.

## Delivery requirements

Local synthetic comparison complete. The mini holds the coordinates and full distance tables. The solution includes the scorer, aggregate results and replay instructions. No official evaluation or submission.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
