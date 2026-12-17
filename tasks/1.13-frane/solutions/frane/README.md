# 1.13 · How many materials are in this force-curve map, and where?

**Headline, with its limits.** Data: 10 real force maps with a known recipe (3 Nanosurf/Bruker sample families, **7 independent samples**, maps of one pair share one area) plus simulated maps. Our estimator names the right material count on **7 of 10 maps (5 of 7 samples)**; **the trivial rule "Otsu on adhesion, always 2" is right on 9 of 10 (6 of 7)**, because 9 of the 10 true counts are 2. What failed: all 3 misses are block copolymers (PS-b-PMMA, dPS-b-PMMA), answered **"1, confident"**. Where we are better: the one-spot control map and simulated one-material maps, which "always 2" cannot answer. On 144 **new simulated** maps the locked answer is right 80 times, unsure 39 and confident-and-wrong 25. The **post-hoc "not sure, 1-2" rule (version 2)** cuts the confident-and-wrong answers from 25 to 11, but it turns **20 of 20** correct one-material "thickness gradient" maps into "not sure". Nothing here is an organizer score; real counts are a weak test and the simulator is built from the very quantities the method measures (circular, see below).

```sh
uv run reproduce.py        # about 10 s, numpy + matplotlib only, no data, no downloads
```

It checks the frozen code hashes, rebuilds `v2/results/tables.md` and `tables.json` and the two figures from the small saved files in `v2/saved/`, and asserts the numbers quoted here. Without uv: `pip install numpy matplotlib`, then `python3 reproduce.py`. Tests: `python3 -m unittest discover -s . -p "test_*.py"`. Notebook: `notebooks/01_results.ipynb`. Re-scoring the 144 new simulated maps (10-15 min, needs scipy, scikit-learn, h5py, nanosurf 2.0.7): `uv run --with scipy --with scikit-learn --with h5py --with nanosurf==2.0.7 reproduce.py --rerun`. Segment a map: `python3 v2/segment_v2.py SBS-PS` prints the locked and the version 2 answer. **The command line was only run on SBS-PS**; the loaders for the other files are used by the saved results but not tried from the command line, and a map larger than 128 x 128 pixels is cut to 128 x 128 by default.

## What the tool does
`frozen/segment.py` reads a map of force curves (Nanosurf WaveMode `.nhf`, Bruker force volume, Bruker PeakForce), builds features (adhesion, contact stiffness, adhesion work, dissipation, ringing, curve shape), aligns two passes, smooths and writes a per-pixel region map, a boundary uncertainty and a count with a range and "confident" or "not sure". **Two passes:** only the Nanosurf example SBS-PS has a real forward and a real backward scan (1 of the 10 real maps). For the other 9 real maps (force volume) the "two passes" are the even and odd rows of one scan, so they measure smoothness, not an independent repeat. **Boundary uncertainty** is a weighted score (posterior entropy, disagreement with the 8 neighbours, and the pass disagreement when there are two real scans), not a probability and not calibrated against labels. The count means **mechanically distinct regions**, not chemical identity. The code was written by a first agent and **frozen** before the locked test (`frozen/frozen_hashes.txt`); the 20 locked final maps (8 real, 12 simulated) were scored once and are not scored again. Everything new is in `v2/`.

## 1. Real maps with a known recipe (the honest comparison)
10 maps, 7 independent samples. Truth is the recipe, not a measured label. Rows: `v2/results/tables.md`.

| Method | Maps right (of 10) | Samples right (of 7) |
|---|---:|---:|
| Ours, locked | 7 | 5 |
| **Otsu on adhesion, always 2** | **9** | **6** |
| Pass agreement | 7 | 4 |
| Silhouette | 6 | 3 |
| Resample stability | 5 | 3 |
| Gap statistic | 1 | 0 |
| BIC | 0 | 0 |
| Old 4 clusters | 0 | 0 |

- **6 of 10 maps are confidently right**; `FV_Fig5_dPS` counts as right, but its range is 1-4 (no information).
- **Misses:** `FV_Fig2_1730` and `FV_Fig2_1492` (one area, one sample) and `FV_Fig1_dPS`, all "1, confident". Both blocks are glassy with similar modulus and tip-sized domains, so "1" can be a legitimate mechanical answer; "confident 1" is not evidence for 1, because the confidence is agreement of three settings that share the same failing gate.
- The five development maps used frozen-code numbers (older text said it "missed minorities, undercounted most blends": that came from code before it was frozen). Frozen code on the 12 development simulations: 8/8 exact, 3/3 nulls = 1, both 1.5 % and 3.5 % minorities found; real development maps 3 of 5 (the 2 misses are the Fig2 pair).
- Locked simulations (12): 8/8 multi-material exact, 3/3 nulls = 1, median ARI 0.909 (the original report's 0.998 is wrong). Reviewer's 120 fresh simulated maps: 119/120 (the miss: "3, range 2-3, not sure").
- **Our simulator is circular:** each material is a constant set of exactly the quantities the features measure, with large contrasts, 1-pixel borders and white noise. Passing it shows the code works on that kind of map.

## 2. Harder simulators (reviewer's generator, frozen code, 10 maps each)

| Variant | exact | truth in range | confident and wrong | median ARI | Otsu / silh. / BIC / gap exact |
|---|---:|---:|---:|---:|---|
| soft borders, 3 px blur | 8 | 9 | 1 | 0.68 | 5 / 6 / 1 / 2 |
| thickness gradient | 9 | 10 | 0 | 0.75 | 5 / 5 / 0 / 0 |
| tip wear step | 4 | 9 | 1 | 0.00 | 5 / 0 / 0 / 0 |
| similar stiffness, contrast 30 % | 8 | 9 | 1 | 0.83 (review 0.80) | 5 / 5 / 3 / 5 |
| similar stiffness, contrast 12 % | 2 | 3 | **6** | 0.00 | 5 / 5 / 4 / 3 |

Low contrast gives "confident 1", the same failure as the real block copolymers; wear is mostly an honest "not sure".

## 3. Version 2, "not sure, 1-2" (post-hoc)
If the locked verdict is 1 and the 2-region candidate has pass-ARI >= 0.55, Dice >= 0.70, neighbour agreement >= 0.60, d >= 1.8 and slope and row-drift R² < 0.3, answer "not sure, 1-2". **The thresholds were set after seeing one locked map (`FV_Fig1_dPS`), so this is post-hoc.** It is shown beside the locked numbers, never instead. On saved results it changes only `FV_Fig1_dPS` and `PF_S15` (locked) and nothing in the 27 development and 120 fresh maps. Real known maps: 7 right, 2 unsure with truth inside (`Fig1_dPS`, `Fig5_dPS`), 2 confident-and-wrong left (the Fig2 pair, one sample).

**Test on 144 NEW simulated maps** (frozen code, seeds 20000-26023, new generator draws, at least 20 per type; `v2/newmaps.py`):

| Type (maps, of which one-material) | locked right / unsure / confident wrong | v2 right / unsure / confident wrong | rule fired |
|---|---|---|---:|
| contrast 12 % (20, 4) | 3 / 4 / **13** | 3 / 17 (6 truth outside range) / **0** | 15 |
| contrast 30 % (20, 4) | 9 / 7 / 4 | 9 / 7 / 4 | 0 |
| tip wear (20, 4) | 2 / 16 / 2 | 2 / 16 / 2 | 0 |
| soft borders (20, 4) | 8 / 10 / 2 | 8 / 11 / 1 | 1 |
| thickness gradient, 2-3 materials (20, 0) | 14 / 2 / 4 | 14 / 2 / 4 | 0 |
| **ONE material, thickness gradient (20, 20)** | **20** / 0 / 0 | **0** / 20 / 0 | **20** |
| standard simulator, new seeds (24, 8) | 24 / 0 / 0 | 24 / 0 / 0 | 0 |
| **All 144 (44 one-material)** | **80 / 39 / 25** | **60 / 73 / 11** | 36 |

- **Gain:** confident-and-wrong 25 to 11 (14 of the 16 firings on multi-material maps were confident wrong), mostly at 12 % contrast.
- **Price:** on 20 of 20 one-material maps with a smooth thickness gradient the locked answer was right and version 2 says "not sure". The review saw this on 2 of 2; with 20 it is systematic.
- **Not helped:** 11 confident wrong answers remain (6 three-material maps called 2, 3 two-material maps called 3, 2 called 1), because the rule acts only on a verdict of 1. 6 of the "not sure 1-2" answers are on three-material maps (truth outside).
- Version 2 is a trade, not an improvement.

![outcomes](v2/figures/fig_outcomes.png)

## 4. Real-map picture and agreement
- **SBS-PS** (Nanosurf example file in the `nanosurf` package, MIT): 2 regions (55.1 % / 44.9 %), range 2-2, confident, pass-ARI 0.865; 1 % of pixels have boundary uncertainty above 0.5 (along borders and the first column). No ground-truth labels exist. ![SBS-PS](v2/figures/fig_sbs_ps.png)
- **Cross-scan agreement, development pair** `FigS5 m01` / `p01` (same area, two scans): both say 2; pixel ARI **0.959** (review: 0.97; this is the recomputed value; no shift improves it). Numbers only.
- Real "repeat passes" are the even and odd rows of one scan, so they measure smoothness, not an independent repeat. Real maps are cut to 128 x 128. One Nanosurf file only; `segment.py` ran on SBS-PS only; no own AFM data; no related-work search in the first report.

## Data and licences
- SBS-PS: Nanosurf example in the `nanosurf` 2.0.7 package, MIT. The only real map shown or stored (labels, uncertainty, topography in `v2/saved/sbs_ps_regions.npz`).
- Force-volume maps of block copolymers and PS-LDPE: Wagner et al., Zenodo 15326266, **CC BY-NC-ND 4.0**. **Numbers only; no picture and no pixel of these maps, no label map, is stored anywhere here.**
- PeakForce maps: Haartsen et al., 4TU.ResearchData, CC BY-NC-SA 4.0, descriptive numbers only (their truth is unknown).
- Real-file loading needs those files on disk (`MIC113_E`, `MIC113_F`, see `frozen/data_io.py`); the default command does not.

## Layout
`frozen/` the frozen code of the first agent (`data_io.py` only has its two data folders turned into settings; hashes in `frozen_hashes.txt`), its original plan and its superseded report. `v2/` rule, new-map test, tables, figures, tests, `saved/` inputs and results, `results/`, `figures/`. The locked scoring outputs and the region files of the 8 real locked maps (Zenodo and 4TU) are not shipped; only their numbers (`v2/saved/inputs/final_results.json`).
