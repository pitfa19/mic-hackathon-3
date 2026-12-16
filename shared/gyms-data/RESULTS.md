# P8 laptop runs, 15 December 2026

See also [the separate trajectory benchmarks](../../archive/held/gyms-data/RESULTS-211-126.md) from P8c.

### 2.11 | Counting bonds from tracks

**50.09% exact versus 37.37% with identical movie splits.** Mean absolute error fell from 0.813 to 0.556 bonds. The organizer's scorer counted all 1,109,999 positions across the three labeled examples. Each fold fits two movies and predicts the entire third. The organizer test set remains unscored. These examples cover only six-state, standard-noise, one-second sampling.

| Method | Exact | Mean absolute error |
|---|---:|---:|
| Constant four, in sample | 26.2% | 1.114 |
| Rolling window, in sample | 41.3% | 0.729 |
| Rolling window, held-out movie | 37.37% | 0.813 |
| Window with class frequencies | 45.01% | 0.633 |
| Hidden Markov model, fixed scale | 42.13% | 0.684 |
| Hidden Markov model, adaptive scale | **50.09%** | **0.556** |
| Randomized trees on multiple windows | 46.37% | 0.602 |

The hidden Markov model estimates a sequence of unobserved states from noisy measurements [1]. It uses neighboring positions in both time directions and accounts for missing frames. The adaptive version estimates one shared scale from the unlabeled motion in each movie before the final pass. This requires offline access to that movie. Exact scores improved on each held-out movie, from 41.52% to 46.63%, 39.12% to 52.25% and 32.17% to 51.14% in filename order. Three movies give limited evidence about other acquisition conditions.

The window and tree models compare classical and learned segmentation, an approach also explored by AnDi-J [2]. All four implementations are local adaptations. The in-sample baseline uses the evaluation labels to set its thresholds, so its score answers a different question.

### 1.26 | Repeatability without ground truth

**Can half the movies in a well identify the same well from the other half?** Match each query to the closest reference by Euclidean distance. Report the mean fraction correct over wells and 50 seeded splits, with fractional credit for ties. Split whole movies within each well, weight movies equally and learn clusters only from the reference half. The idea of using retrieval to check profile reproducibility comes from image profiling [3].

The original loader counted 98,838 tracks and 98,135 passing quality control. The comparison uses 94,889 tracks with complete motion fractions, covering 249 movies and all 23 wells. It uses no variant labels. Chance is 4.35%. Mean motion fractions scored 20.70%, versus **24.78%** for histograms of 12 learned clusters, a gain of 4.09 percentage points. The respective 10th to 90th percentiles over splits were 8.70% to 30.43% and 13.04% to 34.78%. Splits overlap. These ranges describe split sensitivity. Well-specific acquisition effects may contribute, so this is a repeatability check only.

### 3.18 | Bent trimer, 16 paired trials

The simulator exposes transition probabilities and remaining budgets [4]. The new dynamic program enumerates silicon arrangements and works backward from the target over both remaining budgets. It treats damage as terminal and accounts for unintended moves. It uses public observations. The starter cells train on seed 17 and evaluate on seed 845319.

| Policy | Completions | Damage | Mean exposure | Mean actions |
|---|---:|---:|---:|---:|
| Greedy | 14/16 | 12.5% | 5.75 | 5.75 |
| Shaped Q | 9/16 | 37.5% | 7.75 | 4.25 |
| Sparse Q | 3/16 | 18.75% | 13.81 | 13.56 |
| Learned exposure | 12/16 | 25% | 5.94 | 2.06 |
| Random | 2/16 | 68.75% | 11.06 | 5.56 |
| Dose-aware | 13/16 | 18.75% | 5.88 | 2.94 |
| Upstream planner | 13/16 | 18.75% | 5.88 | 2.94 |
| Dynamic program | 13/16 | 18.75% | 5.94 | 3.06 |

Both planners lost one completion relative to greedy. The small sample cannot establish a reliable policy ranking.

### 3.25 | SEM autofocus ceiling

The upstream benchmark and agent [5] reproduced 503/512 exact successes, versus 129/512 for hill climbing and 1/512 for immediate stopping. The agent averaged 17.85 steps. Exact success counts at most one win per episode, so a perfect controller can gain at most **9/512 or 1.76 percentage points**. This is a mathematical bound. The all-volume checkpoint saw the four local volumes in training. This says nothing about unseen specimens or fewer steps. Stopped here.

### 2.8 | Crystal structure from STEM

On the fixed 3,155 training and 352 test images, formula-constrained retrieval reduced mean absolute lattice error by **0.07043 Å** relative to the original Fourier nearest neighbour. Both new methods cleared the 0.3 Å lattice target. Neither cleared the 0.1 Å position target on average.

| Method | Lattice error (Å) | Comparable structures | Mean RMSD (Å) | Median RMSD (Å) | Below 0.1 Å out of 352 |
|---|---:|---:|---:|---:|---:|
| Original Fourier neighbour, copying its unmodified cell | 0.16491 | 0 | Undefined | Undefined | 0 |
| Formula-constrained pixel and frequency retrieval | **0.09449** | 345 | 0.48687 | 0.20338 | 104 |
| Learned candidate ranking | 0.11986 | 343 | 0.46645 | 0.21317 | **105** |

The original baseline predicts only a lattice length. Copying its neighbour unchanged is a diagnostic extension. None of those copied cells had the correct element counts, so the baseline position error is undefined. The two new methods relabel compatible templates using the supplied chemical formula. The first unbatched training run was stopped under memory pressure before producing predictions. The completed run used batches.

The spatial and frequency features draw on the idea of combining both domains for microscopy [6]. The local implementation retrieves templates. The learned ranker fits randomized trees to leave-self-out training pairs, predicting lattice error from image and formula distances. It uses the best candidate's lattice length and a composition-compatible structure. Predictions are fixed before loading the test answers.

The position diagnostic measures root mean square distance (RMSD), the typical three-dimensional displacement of matched atoms. It compares Cartesian positions using periodic images in the reference cell, like-element assignment and an iterative translation search. It preserves predicted dimensions. No rotations or reflections are fitted. Report the mean per-cell RMSD only where species counts match, and count every mismatch as a failure for the 0.1 Å pass rate. This local diagnostic has no official leaderboard equivalence.

### Reproduction

Run each line from the repository root with the pre-existing local data and environment. The SEM baseline hardcodes the laptop checkout. The baseline runtime entries use the times printed by the scripts. Shared runs repeat the same runtime for their component rows.

```sh
cd gyms-data && out=$(mktemp -d /tmp/p8-$(date +%Y%m%d%H%M%S)-XXXXXX) && P=phage_data/Phage_tracking_kinetics_hackaton/public && .venv/bin/python -I scripts_local/phage_baseline.py "$P" "$out" && for name in mode rollD; do .venv/bin/python -I "$P/score.py" bonds "$P/examples_bonds/tracks" "$out/bonds_sub_$name"; done && .venv/bin/python -I "$P/score.py" params "$P/examples_kinetics/kinetics.csv" "$out/params_loo_median.csv"
cd gyms-data && .venv/bin/python -I p8_tracks.py
cd gyms-data && .venv/bin/python -I scripts_local/sars_baseline.py virus_data/SARS2_surface_dynamics_hackathon
cd gyms-data && .venv/bin/python -I p8_repeatability.py
cd gyms-data && .venv/bin/python -I p8_atom.py
cd gyms-data && .venv/bin/python scripts_local/sem_bench.py 128 && .venv/bin/python -c 'n=512; allowed=[k for k in range(n+1) if round(k/n,3)==0.982]; assert len(allowed)==1; print(allowed[0],n-allowed[0],allowed[0]/n,1-allowed[0]/n)'
cd gyms-data && .venv/bin/python -I scripts_local/stem_baseline.py hf
cd gyms-data && .venv/bin/python -I p8_stem.py
```

The append-only logs use agent P8 and method IDs m-P8L-01 through m-P8L-06. Searches used GitHub, OpenAlex, PubMed, bioRxiv and web sources. The arXiv connector returned HTTP 429. Scouts S5 and S6 arrived during the run. S5 suggested formula constraints. S6 noted the in-sample SEM limitation. Evaluating the same all-volume checkpoint on separate folds would still leave training overlap.

## Sources

[1] https://www.nature.com/articles/s41540-026-00715-1 | Single-trajectory Bayesian modeling reveals multi-state diffusion of the MSH sliding clamp
[2] https://doi.org/10.64898/2026.10.14.756868 | AnDi-J: diffusion analysis of single-particle tracking data in Fiji
[3] https://www.nature.com/articles/s41592-026-03270-z | Advancing morphological profiling with self-supervised learning through comparative insights into representation learning of cellular perturbations
[4] https://github.com/glorenz1/atomfab-gym | AtomFab Gym
[5] https://github.com/zzy-kevin/SEM-FASTGym | SEM-FASTGym
[6] https://ieeexplore.ieee.org/abstract/document/11720861 | Spatial-Frequency Learning for Scanning Transmission Electron Microscopy Image Enhancement
