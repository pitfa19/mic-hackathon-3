
### Real maps with a known recipe: how many counts each method gets right (10 maps, 7 independent samples)

| Method | Maps right (of 10) | Samples right (of 7) |
|---|---|---|
| Ours, locked (VPR) | 7 | 5 |
| Otsu on adhesion, always 2 | 9 | 6 |
| Pass agreement | 7 | 4 |
| Silhouette | 6 | 3 |
| Resample stability | 5 | 3 |
| Gap statistic | 1 | 0 |
| BIC | 0 | 0 |
| Old 4 clusters | 0 | 0 |

### Per map, locked method (VPR) and version 2

| Map | Sample | Truth | Ours | Range | Status | Otsu | Version 2 (post-hoc) |
|---|---|---|---|---|---|---|---|
| SBS-PS | SBS-PS | 2 | 2 | 2-2 | confident | 2 | (unchanged) |
| FV_FigS5_m01 | FigS5 pair | 2 | 2 | 2-2 | confident | 2 | (unchanged) |
| FV_FigS5_p01 | FigS5 pair | 2 | 2 | 2-2 | confident | 2 | (unchanged) |
| FV_Fig2_1730 | Fig2 pair | 2 | 1 | 1-1 | confident | 2 | (unchanged) |
| FV_Fig2_1492 | Fig2 pair | 2 | 1 | 1-1 | confident | 2 | (unchanged) |
| FV_ZeroScan | ZeroScan | 1 | 1 | 1-1 | confident | 2 | (unchanged) |
| FV_Fig4_1493 | Fig4 pair | 2 | 2 | 2-2 | confident | 2 | (unchanged) |
| FV_Fig4_1472 | Fig4 pair | 2 | 2 | 2-2 | confident | 2 | (unchanged) |
| FV_Fig1_dPS | Fig1_dPS | 2 | 1 | 1-1 | confident | 2 | not sure 1-2 |
| FV_Fig5_dPS | Fig5_dPS | 2 | 2 | 1-4 | not_sure | 2 | (unchanged) |

### Simulated maps, same frozen code

| Set | Maps | Multi-material exact | Truth in range | Nulls = 1 | Median ARI |
|---|---|---|---|---|---|
| locked final sim | 12 | 8/8 | 8/8 | 3/3 | 0.909 |
| dev sim (frozen code) | 12 | 8/8 | 8/8 | 3/3 | 0.992 |
| reviewer fresh 120 | 120 | 79/80 | 80/80 | 30/30 | 0.993 |

### Reviewer's harder simulators (10 maps each, frozen code; rule applied afterwards)

| Variant | Maps | v1 exact (any status) | v1 truth in range | v1 right and committed | v1 unsure | v1 confident+wrong | v2 right and committed | v2 unsure | v2 confident+wrong | Median ARI | Otsu/sil/BIC/gap exact |
|---|---|---|---|---|---|---|---|---|---|---|---|
| similar stiffness, contrast 30 % | 10 | 8 | 9 | 6 | 3 | 1 | 6 | 3 | 1 | 0.828 | 5 / 5 / 3 / 5 |
| similar stiffness, contrast 12 % | 10 | 2 | 3 | 2 | 2 | 6 | 2 | 7 | 1 | 0.0 | 5 / 5 / 4 / 3 |
| soft borders (3 px blur) | 10 | 8 | 9 | 5 | 4 | 1 | 5 | 4 | 1 | 0.679 | 5 / 6 / 1 / 2 |
| thickness gradient | 10 | 9 | 10 | 8 | 2 | 0 | 6 | 4 | 0 | 0.75 | 5 / 5 / 0 / 0 |
| tip wear step | 10 | 4 | 9 | 1 | 8 | 1 | 1 | 8 | 1 | 0.0 | 5 / 0 / 0 / 0 |

### NEW simulated maps (new seeds, frozen code): locked answer v1 and post-hoc version 2

| Type | Maps | of which one material | v1 right | v1 unsure | v1 confident+wrong | v2 right | v2 unsure, truth in range | v2 unsure, truth outside | v2 confident+wrong | Rule fired | Otsu/sil/BIC/gap exact |
|---|---|---|---|---|---|---|---|---|---|---|---|
| similar stiffness, contrast 12 % | 20 | 4 | 3 | 4 | 13 | 3 | 11 | 6 | 0 | 15 | 10 / 10 / 9 / 5 |
| similar30 | 20 | 4 | 9 | 7 | 4 | 9 | 7 | 0 | 4 | 0 | 10 / 10 / 3 / 9 |
| soft borders (3 px blur) | 20 | 4 | 8 | 10 | 2 | 8 | 11 | 0 | 1 | 1 | 10 / 11 / 0 / 4 |
| standard simulator (new seeds) | 24 | 8 | 24 | 0 | 0 | 24 | 0 | 0 | 0 | 0 | 10 / 15 / 2 / 6 |
| thickness gradient, 2-3 materials | 20 | 0 | 14 | 2 | 4 | 14 | 2 | 0 | 4 | 0 | 12 / 12 / 0 / 0 |
| ONE material with thickness gradient | 20 | 20 | 20 | 0 | 0 | 0 | 20 | 0 | 0 | 20 | 0 / 0 / 0 / 0 |
| tip wear step | 20 | 4 | 2 | 16 | 2 | 2 | 16 | 0 | 2 | 0 | 10 / 0 / 0 / 0 |
| ALL NEW MAPS | 144 | 44 | 80 | 39 | 25 | 60 | 67 | 6 | 11 | 36 | 62 / 58 / 14 / 24 |

Rule fires on: locked 20: ['FV_Fig1_dPS', 'PF_S15']; dev 27: none; fresh 120: none
