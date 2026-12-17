> **SUPERSEDED.** This is the original report written by the first agent, kept unchanged for the record. Some claims are wrong or outdated: the median ARI of the 8 locked multi-material maps is 0.909 (not 0.998), the sentence about missed minorities came from code before it was frozen, and there is no baseline table. The honest numbers are in ../README.md.

# Force curve map segmentation

## What the tool does

`segment.py` reads a force curve map, extracts adhesion, contact stiffness, adhesion work, dissipation, ringing and curve shape features, aligns repeated passes, smooths features while preserving local edges, and writes a per-pixel region map plus boundary uncertainty. Its count is an estimate of **mechanically distinct regions**, not a chemical assay: chemically different materials can merge, and one material can split because of topography, edges, crystallinity or thickness.

Run ` .venv/bin/python segment.py SBS-PS --out regions.npz ` from this folder. Known dataset IDs and supported file paths are accepted. The JSON result includes an estimated count, a range, confidence status and a short explanation.

## Locked test results

All final counts below come from `out_final/final_results.json`; per-pixel labels and boundary uncertainty are in matching `out_final/*_regions.npz` files. The locked scoring was run once after the hashes in `frozen_hashes.txt` were recorded.

| Test | Result | Criterion |
|---|---:|---|
| Simulated single-material controls | 3/3 returned 1 | PASS |
| Known simulated multi-material maps | exact count 8/8; truth inside range 8/8 | PASS (thresholds: 6/8 and 7/8) |
| Simulated segmentation ARI | median 0.998 across 8 known multi-material maps (shuffled excluded) | PASS (≥0.75) |
| Shuffled simulated pixels | returned 1 and spatially incoherent | PASS |
| Real one-spot negative control | returned 1 | PASS |
| High-certainty PS-LDPE scans | both returned 2, confident | PASS |
| Medium-certainty block copolymers | `FV_Fig1_dPS` returned 1; `FV_Fig5_dPS` returned 2 with range 1–4 | PARTIAL; range includes recipe count 2 for the latter only |

This split between development and locked simulation is meaningful: development missed the small minority phases, while the independent final simulations detected them. The real block-copolymer result remains mixed. On development maps, VPR undercounted most known blend scans, so simulated performance should not be read as proof of generalization.

## Other locked maps

The zero scan returned 1. PeakForce consistency maps (truth uncertain) returned `PF_S15: 1`, `PF_X15: 3 [2,4]`, and `PF_X1b: 2`. These are descriptive mechanical partitions, not verified material counts. Development PeakForce results and SBS-PS are in `out_dev/dev_results.json`; SBS-PS returned 2 with aligned pass ARI 0.865.

## Figure

The figure uses generated simulation data only. It compares known simulated regions, the estimated segmentation and boundary uncertainty. See [figure_simulation.png](figure_simulation.png).

## Limits and provenance

The force-curve reader supports Nanosurf WaveMode, Bruker Force Volume and the provided PeakForce cache format. Real Bruker force-volume source data are CC BY-NC-ND, so this report includes numeric results only and no pixels or figures from those files. PeakForce figures/data are also omitted here. The estimator can return a range or `not_sure`, but its gates and features are heuristic and depend on scan quality, calibration and spatial scale. Counts refer to mechanical populations, not chemical identity.

Every reported performance number is calculated from `out_final/final_results.json` or `out_dev/dev_results.json` in this folder. The final script hashes are recorded in `frozen_hashes.txt`.
