# 1.20 · Measure interatomic distances in STEM

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L338-L351) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P0 · medium effort · Preliminary

Measure whether localization pulls outer selenium toward adjacent indium, then quantify consequences for all three layer-resolved distances.

[Baseline](../../tasks/1.20-fabijan/baseline) · [Solutions](../../tasks/1.20-fabijan/solutions) · [Data](../../tasks/1.20-fabijan/data) · [Research](../../tasks/1.20-fabijan/research) · [recon-a notes](../../shared/recon-a/BASELINE.md)

**Local evidence** · First review on the exposed organizer beta panel. Mean outer-Se error toward In on clean and high-noise images was +9.151 and +5.114 pm for Atomap, +0.663 and +0.870 pm for Atomap with shared fitting, and -0.170 and +0.047 pm for U-Net with the same fitting. All three archived distance MAEs reproduced on 121,358 shared pairs.

The previous completed round was a local simulation package. Its independent controls remain useful. Pooled fitting suppressed a single 7 pm shift to 0.400 pm, while the local fit recovered 6.941 pm. A later internal run allowed no downloads, capped 20 lead starts and 80 compute-minutes, and required a 5.6 pm response. These describe historical experiments. The organizer emphasizes directional bias by site and same-code projected distance errors, especially on multislice set B.

[Independent synthetic review](../../tasks/1.20-fabijan/solutions/metrology/evidence/audit/summary.csv) · Separate from the archived review counts.

## Scoring

Match columns within 0.5 Å. Compare mean and standard deviation of errors in picometers against Atomap under identical scoring, including missed and extra columns.

## Data and access

The linked Drive lists one training archive. The mini and Karla have the 1,000 beta-phase TIFFs, coordinates, metadata and recipe. The proposal describes alpha-phase A and B evaluation images and separate training patches. Those evaluation images, their references and a dedicated shared distance scorer were not located. The GitHub starter is a SrTiO₃ U-Net example.

## Reproduction

Use the organizer-only components of solutions/metrology. The archived full run.sh also generates team simulations. Reproduce the prior beta measurements and verify checkpoint provenance before extending the comparison.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.20 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Complete independent mini replay of frozen coordinates, matches, sign convention and scores. The first review covered 2,768 clean and 24,561 high-noise shared outer sites.
2. Reconcile site scatter, errors by layer, and maps and histograms for all three distance classes. Keep missing alpha inputs open.
3. Replay the three-method comparison and deliver site errors, distance maps and histograms with coverage and exposure.

## Delivery requirements

Local replay and simulation package complete. Organizer alpha A/B assessment, layer-resolved presentation and official submission remain open.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
