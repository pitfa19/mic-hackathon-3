# Tables (recomputed from saved/, simulation only)

## 1. Main comparison at 60 s of simulated microscope time, 27 test recipes (training recipes not used for tuning)

| Estimate | mean error (nm) | own images better by (± standard error) | 95 % range | better / worse |
|---|---:|---:|---|---:|
| **Own images + log (version 1)** | **0.172** | | | |
| log rule only (0 s of microscope) | 0.502 | 0.330 ± 0.107 | 0.15 to 0.55 | 22 / 5 |
| images of the nearest-catalyst specimen + log | 0.958 | 0.786 ± 0.201 | 0.43 to 1.19 | 23 / 4 |
| shared images pooled from other specimens + log | 2.925 | 2.754 ± 0.259 | 2.27 to 3.25 | 27 / 0 |
| average distribution of the other recipes | 4.484 | 4.313 ± 0.347 | 3.68 to 5.01 | 27 / 0 |
| own images without the log | 0.551 | 0.380 ± 0.099 | 0.23 to 0.60 | 27 / 0 |

All 33 recipes, including the 6 used for tuning: 0.185 against 0.532 nm, 28 better and 5 worse.

| Test recipes | n | log rule | own images | gain | better / worse |
|---|---:|---:|---:|---:|---:|
| with a second group | 7 | 0.919 | 0.318 | 0.601 ± 0.336 | 5 / 2 |
| without | 20 | 0.356 | 0.121 | 0.236 ± 0.084 | 17 / 3 |

## 2. Error against microscope time (mean over the 27 test recipes)

| Microscope time (s) | 0 | 5 | 10 | 20 | 40 | 60 | 90 | 120 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| own images + log (nm) | 0.514 | 0.417 | 0.323 | 0.231 | 0.172 | 0.172 | 0.142 | 0.143 |
| nearest-catalyst images + log (nm) | 0.514 | 0.609 | 0.632 | 0.948 | 0.942 | 0.958 | 0.965 | 0.953 |
| shared images + log (nm) | 0.514 | 1.454 | 1.692 | 2.263 | 2.600 | 2.925 | 2.933 | 2.966 |
| mean tubes measured | 0 | 3 | 6 | 12 | 24 | 38 | 58 | 77 |

Log rule (uses no microscope time): 0.502 nm. Stop rule (stop when expected gain is under 0.001 nm/s): 0.164 nm after 68 s on average (20 to 120 s).

## 3. Finding and measuring tubes (27 test recipes)

| Tubes | Found |
|---|---:|
| all objects | 2133 of 2216 (96 %) |
| thin, under 2.5 nm | 752 of 825 (91 %) |
| 2.5 to 5 nm | 323 of 324 (100 %) |
| thick, over 5 nm | 1058 of 1067 (99 %) |
| single-walled in bundles | 212 of 212 (100 %) |
| single-walled, lone | 231 of 302 (76 %) |
| lone, 0.8 to 1.0 nm | 19 of 41 (46 %) |
| lone, under 0.8 nm | 6 of 36 (17 %) |

Detections that were real: 2407 of 2443 (99 %). Lone tubes measured: median error 0.030 nm (90 % within 0.09). Bundles: median error of the mean tube width 0.296 nm, 31 % off by more than 0.5 nm, 31 % taken for one tube. Close-ups accepted with no true tube matched: 5 of 2348.

## 4. Public replay, 25 evaluation specimens (not blind), organiser's score.py

| | log rule | version 1 (primary) | version 2 (post hoc) |
|---|---:|---:|---:|
| mean error (nm) | 0.430 | **0.152** | 0.169 |
| median error (nm) | 0.290 | 0.089 | 0.110 |
| gain over the log rule | | 0.277 ± 0.083 (95 % 0.12 to 0.44) | 0.261 ± 0.084 (95 % 0.10 to 0.43) |
| better / worse than the log rule | | 19 / 6 | 17 / 8 |

Without S15 and S24 (opened in full by an earlier agent): log rule 0.391, version 1 0.158, gain 0.233 ± 0.078 (95 % 0.09 to 0.39), 17 better and 6 worse. Gain without the best three specimens: 0.162 nm. The best three (S15, S1, S9) make 49 % of the total gain. Worst: S16 (0.290 against 0.607); S12 (0.010 against 0.237).

| Specimen | tubes | log rule | version 1 | version 2 |
|---|---:|---:|---:|---:|
| S1 | 20 | 1.142 | 0.070 | 0.077 |
| S2 | 73 | 0.299 | 0.014 | 0.032 |
| S3 | 32 | 1.004 | 0.461 | 0.443 |
| S4 | 66 | 0.154 | 0.005 | 0.007 |
| S5 | 10 | 0.962 | 0.117 | 0.110 |
| S6 | 36 | 0.201 | 0.024 | 0.022 |
| S7 | 32 | 0.497 | 0.276 | 0.267 |
| S8 | 34 | 0.847 | 0.277 | 0.291 |
| S9 | 74 | 1.108 | 0.065 | 0.067 |
| S10 | 39 | 0.175 | 0.036 | 0.260 |
| S11 | 33 | 0.051 | 0.037 | 0.079 |
| S12 | 49 | 0.010 | 0.237 | 0.237 |
| S13 | 71 | 0.162 | 0.048 | 0.097 |
| S14 | 59 | 0.100 | 0.160 | 0.159 |
| S15 | 54 | 1.291 | 0.032 | 0.039 |
| S16 | 42 | 0.290 | 0.607 | 0.592 |
| S17 | 39 | 0.316 | 0.240 | 0.248 |
| S18 | 26 | 0.050 | 0.089 | 0.185 |
| S19 | 66 | 0.162 | 0.011 | 0.010 |
| S20 | 26 | 0.234 | 0.241 | 0.236 |
| S21 | 56 | 0.011 | 0.077 | 0.077 |
| S22 | 35 | 0.085 | 0.069 | 0.067 |
| S23 | 15 | 0.423 | 0.360 | 0.349 |
| S24 | 21 | 0.467 | 0.152 | 0.167 |
| S25 | 58 | 0.700 | 0.105 | 0.102 |

## 5. If the 0.85 rule is wrong (constant multiplied by the factor; mean error in nm)

**6 development recipes**

| factor | 1.00 | 0.95 | 1.05 | 0.90 | 1.10 | 0.80 | 1.20 |
|---|---:|---:|---:|---:|---:|---:|---:|
| log rule | 0.666 | 0.791 | 0.657 | 1.002 | 0.741 | 1.485 | 1.078 |
| version 1 | 0.198 | 0.343 | 0.367 | 0.520 | 0.651 | 0.871 | 1.036 |
| version 2 | 0.230 | 0.310 | 0.332 | 0.286 | 0.440 | 0.309 | 0.445 |

**27 test recipes**

| factor | 1.00 | 0.95 | 1.05 | 0.90 | 1.10 | 0.80 | 1.20 |
|---|---:|---:|---:|---:|---:|---:|---:|
| log rule | 0.503 | 0.576 | 0.653 | 0.748 | 0.896 | 1.243 | 1.462 |
| version 1 | 0.171 | 0.346 | 0.371 | 0.584 | 0.663 | 1.010 | 1.310 |
| version 2 | 0.193 | 0.318 | 0.321 | 0.316 | 0.428 | 0.238 | 0.551 |

## 6. Run-to-run spread (10 test recipes, three runs)

| mean of the 10 | original | seed 3000 | seed 4000 |
|---|---:|---:|---:|
| log rule | 0.624 | 0.624 | 0.624 |
| version 1 | 0.260 | 0.244 | 0.153 |
| version 2 | 0.285 | 0.275 | 0.174 |

For one recipe the error of version 1 varies between runs with a standard deviation of 0.20 nm (root mean square over the 10 recipes; median 0.12); two runs differ by 0.29 nm (root mean square over 30 pairs; median 0.11). Version 1 beats the log rule in 22 of 30 runs, version 2 in 19. S17 is never helped: True.

## 7. Length (does not work well enough; 27 test recipes, 60 s)

| Method | median length typically off by | length distribution error (nm) |
|---|---:|---:|
| log rule | 14 % | 238 |
| images alone | 28 % | 404 |
| images and log together | 10 % | 192 |

Images and log together beat the log rule by 46 ± 30 nm, better on 14 of 27 (planned limit: 2 standard errors). Only 312 of 1179 survey lines (26 %) have both ends inside the field (per recipe 0 to 47). Images alone: the worst recipe's length is read as 0.51 times the true median.

## 8. Electron dose (computed from the saved logs and the simulator's recorded dose rate)

Beam current 1.886 nA, dose rate 16.65 electrons per square angstrom per second at the centre of the illuminated spot (about 3.0 µm across), the same for every image (c2 = 21.0 in all of them). Model checked against the simulator's own readout after every image of a live run on S12 (120 images, largest difference 0.05 %) and a second live run on S22 (other seed, same current and rate, largest difference 0.06 %).

| per specimen, 60 s of microscope time | stops | close-ups | beam on (s) | largest dose at one position (e/Å²) | mean dose per stop (e/Å²) | electrons sent in (×10¹⁰) |
|---|---:|---:|---:|---:|---:|---:|
| 33 training specimens, mean (range) | 19 (10-29) | 43 (4-80) | 40.5 | 88 (25-266) | 41 | 47.6 |
| 25 public-replay specimens, mean (range) | 19 (8-28) | 46 (10-88) | 41.8 | 95 (33-241) | 44 | 49.2 |

Per specimen: `dose_per_specimen.csv`. The simulator records the dose; this agent never reads it and has no dose limit, and the task text sets none. I did not check what damage the simulator applies at these doses.
