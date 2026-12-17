# Teammate review sheet · Task 1.13 (How many materials are in this force-curve map, and where?)

**Status:** code, saved results, tests, a notebook, a 2-page paper draft with empty prose slots and an OWNER_TODO are ready. No video (dropped). Please read before the form: an independent review of the first package found that the report oversold the tool. This sheet says what was fixed.

## What the task asks
Nanosurf: capture force spectroscopy data on a real AFM, write a script that segments it into regions and estimates how many different materials appear. Expected: script, map of regions, estimated number of materials.

## What we did
A first agent (Codex) wrote and froze the segmentation code and scored 20 locked maps once. We changed none of it. A review then found the claims too strong; we fixed the report, added a baseline table, added a post-hoc rule and tested it on 144 new simulated maps, drew a real-map figure and packaged everything.

## Main result, with its limits
| 10 real maps with a known recipe (7 independent samples) | Maps right | Samples right |
|---|---:|---:|
| Ours, locked | 7 | 5 |
| **Otsu on adhesion, always 2** | **9** | **6** |
| Pass agreement / silhouette / stability | 7 / 6 / 5 | 4 / 3 / 3 |
| Gap / BIC / old four clusters | 1 / 0 / 0 | 0 / 0 / 0 |

- **We lose to "always 2" on real maps**, because 9 of the 10 true counts are 2. Our edge is the one-spot control map and simulated one-material maps.
- **All 3 misses are block copolymers called "1, confident".** The Fig2 pair shares one area (one sample).
- Truth is the recipe, not a measured label. No capture on a real AFM, one Nanosurf file only, no organizer score.
- Our simulator builds each material from the quantities the method measures, so its 8 of 8 (locked) and 119 of 120 (fresh) are weak evidence.
- **Post-hoc version 2 ("not sure, 1-2")**, thresholds set after seeing locked map FV_Fig1_dPS. On 144 new simulated maps (seeds not used before, at least 20 per type: 12 % contrast, tip wear, thickness gradient with one material and with 2-3 materials, soft borders, 30 % contrast, standard): locked right 80, unsure 39, confident wrong 25; version 2 right 60, unsure 73, confident wrong 11. **Price: 20 of 20 correct one-material gradient maps become "not sure".** Shown beside the locked numbers, never instead.

## Review findings and what we found in the files
| Finding | Checked | Result and fix |
|---|---|---|
| No baseline table (real known maps: ours 7, Otsu 9, pass 7, silhouette 6, stability 5, gap 1, BIC 0, old 0) | **Yes, reproduced exactly** | Table in README, paper and facts; also per independent sample (5 of 7 against 6 of 7) |
| Report used older development numbers | Yes | Replaced by the frozen-code development numbers (8 of 8 simulations, 3 of 5 real) |
| Real misses are all block copolymers; 5 of 7 samples; Fig5_dPS range 1-4 | Yes | Said in the headline; 6 of 10 maps confidently right |
| "Confident 1" is not evidence for 1; rule for "not sure, 1-2" | Yes | Rule coded exactly; on saved results it changes only the two locked maps FV_Fig1_dPS and PF_S15 and nothing in 27 development and 120 fresh maps; on the reviewer's hard maps 8 wrong "1" answers and 2 true nulls become "not sure" (reproduced) |
| Simulator is circular | Yes | Stated in headline, limits and README |
| Cross-scan check, one-file limits, real passes are even/odd rows | Yes | Cross-scan ARI **0.959** (review: 0.97, recomputed); limits stated |
| No real-map figure | Yes | SBS-PS regions and uncertainty (allowed data), Fig. 1 |
| Reviewer's harder-simulator table | **Yes, reproduced** (median ARI 30 % contrast: 0.83, review 0.80) | In README and facts |
| First report's median ARI 0.998 | **Wrong** | 0.909 recomputed; the old report is kept in `frozen/` marked superseded |

## What changed in the package
`solutions/frane` (one command `uv run reproduce.py`, 10 s, rebuilds all tables and figures from saved small files, asserts the numbers), tests (stdlib), executed notebook, paper skeleton. No locked map was scored again; no Zenodo picture or pixel is anywhere (SBS-PS only, MIT).

## Weakest points we know of
1. Real maps: 10 maps, 7 samples, truth is the recipe, and we lose to the trivial baseline.
2. The post-hoc rule costs correct one-material answers on gradient maps and cannot touch confident wrong answers other than "1" (11 remain).
3. Simulated numbers come from a simulator built around the method's own features (the new test reuses the frozen generator and the reviewer's harder one).
4. Nothing measured on a real AFM; one Nanosurf file; related work not surveyed.
5. The thresholds of version 2 were chosen after seeing one locked map.

## Questions for you (Fabijan / Lovro)
1. Is it right to lead with "we are beaten by always 2 on real maps", or should the paper lead with the simulated and uncertainty results?
2. Should version 2 appear in the paper at all, given its price?
3. Can we say anything useful about block copolymers (chemical 2 against mechanical 1) without chemistry data?
