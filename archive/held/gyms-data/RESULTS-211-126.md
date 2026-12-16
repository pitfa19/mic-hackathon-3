# Trajectory benchmarks, 15 December 2026

**2.11** The wavelet forest improved exact counts on every example movie. Pooled exact match rose from 0.37375 to 0.46674, a gain of 9.30 percentage points over a rolling control fitted on the same training movies.

**1.26** The forest raised macro F1 from 0.85475 to 0.93849 on simulated motion. On held-out wells its agreement with existing labels was 0.77671 against 0.66941 for the control.

## Reproduce from the repository root

```sh
gyms-data/.venv/bin/python3 -I gyms-data/t211_baselines.py
gyms-data/.venv/bin/python3 -I gyms-data/t211_compare.py
gyms-data/.venv/bin/python3 -I gyms-data/t126_motion.py
```

The first command runs both original baseline scripts. The second runs the movie comparison. The third runs all motion classification tests. Commands print scores without changing the logs. The recorded runs added `--log` to append to `swarm/results.jsonl`. Timing is wall time, shared by paired evaluations for 1.26 and inclusive of data preparation where applicable.

## 2.11 | Exact count per recorded position

The first command reproduced the organiser's score on all 1,109,999 labelled positions in 1,412 tracks. Guessing four scored 0.262463 with mean absolute error 1.114211. The rolling rule scored 0.412656 with error 0.729189. Both used labels from the movies they scored.

The second command holds out each complete movie once and refits the rolling rule and competitors on the other two. All methods predict every position in those same three example movies. The original `score.py` matches on track and frame, and the pooled score weights movies by position count. Deltas use the refitted rolling control. For context the wavelet forest is also 0.05408 above the original in-sample rolling score, which had access to more labels. The organiser's private test set was never used.

| Method | 8PXAOX | 9HV39E | BWPU3Z | Pooled exact | Change | Mean absolute error |
|---|---:|---:|---:|---:|---:|---:|
| Rolling | 0.41518 | 0.39118 | 0.32170 | 0.37375 | 0.00000 | 0.81299 |
| 01, hidden Markov model | 0.46611 | 0.43992 | 0.36488 | 0.42118 | +0.04743 | 0.68422 |
| 02, switching mixture | 0.47672 | 0.46157 | 0.42568 | 0.45343 | +0.07968 | 0.63301 |
| 03, wavelet forest | 0.46745 | 0.47337 | 0.46009 | 0.46674 | +0.09299 | 0.59751 |

- **01** uses a hidden Markov model, which infers unobserved states from a sequence [1]. This supervised version learns state transitions and displacement scales from labelled tracks. It accounts for frame gaps and uses both past and future observations.
- **02** approximates within-frame switching [2] by averaging the step scales at the two endpoints. It combines model weights from the observed steps of each track, using two training movies and three persistence settings. It favours state one at an uncensored track end. The [authors' implementation](https://github.com/ewclarkson/stHMM-single-molecule) treats two states. This six-state approximation changes several assumptions together, so its gains cannot be attributed to one change.
- **03** uses multiscale wavelet features [3]. A random forest reads local means and absolute left-right differences of step energy at several window widths. This compact adaptation uses Haar differences in place of the paper's six wavelet families.

Only three example movies were available, all with six states and one-second frames. The pooled result has limited evidence for generalisation to new conditions. The wavelet forest has the best pooled score and leads on two movies. The switching mixture leads on 8PXAOX. These are offline predictions, with no attempt to identify individual fibres or estimate kinetic parameters.

## 1.26 | Motion classification within known segments

The first command reproduced the original diffusion estimates from mean squared displacement at lags one and four. In W1 the slopes were 0.00317 µm²/s for immobile and 1.19874 µm²/s for free. They are descriptive measurements. The original task has no official classification score.

The third command measures macro F1, the unweighted mean of the four class F1 scores. Each segment counts once. The control assigns the closest training class centre using standardised log one-step diffusion and log lag-four to lag-one displacement ratio. **04** adds direction, spatial spread, fractions of close position pairs and more time lags to a random forest, adapting a geometric classifier [4]. Neither predictor uses sample identity, biological metadata, supplied diffusion values or class-derived features.

| Train → evaluate | Segments | Control | Forest | Change | Immobile F1 | Confined F1 | Free F1 | Directed F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Simulation → simulation | 2000 | 0.85475 | 0.93849 | +0.08374 | 1.00000 | 0.92073 | 0.88008 | 0.95316 |
| Simulation → raw wells | 11732 | 0.64158 | 0.63365 | -0.00794 | 0.84642 | 0.49781 | 0.84048 | 0.34987 |
| One well → other well | 11732 | 0.66941 | 0.77671 | +0.10730 | 0.92832 | 0.68839 | 0.88213 | 0.60800 |

- **Known states.** Simulate 1,500 training and 500 evaluation segments per class with independent seeds 126 and 127. Draw lengths and frame intervals jointly from 202,119 eligible segments outside the two evaluation wells. Vary diffusion scale and position noise per segment. Simulate low mobility, mean-reverting confinement, Brownian motion and Brownian motion with drift. The two samples share the generator, so this measures recovery under those assumptions.
- **Transfer.** Apply the simulation-trained models unchanged to raw coordinates from W1 and W7. The supplied segment boundaries are fixed. The target is agreement with the existing software labels, which can themselves be wrong.
- **Held well.** Train on one well and predict the other, reverse the split and pool both sets of predictions. Shared segment endpoints stay on the same side of each split. Use quality-controlled `All` segments in the four named classes only. W1 contributed 5,896 segments and W7 contributed 5,836.

The simulation-trained forest lost 0.00794 macro F1 to the control on the raw wells. Its confined-state F1 fell from the control’s 0.58519 to 0.49781. Training on the other well raised agreement for all four states versus that split’s control. Directed motion remains the weakest class, with 292 labelled segments.

The full tables contain 98,838 tracks. The two downloaded wells are the only ones with local raw coordinates. The evaluated subset includes 2,929 tracks in W1 and 4,112 in W7. Real-data scores quantify label agreement conditional on supplied boundaries. They do not measure boundary detection, biological accuracy or differences between variants.

## Method search

Web search, arXiv and GitHub covered December 2025 through 15 December 2026. The arXiv API returned HTTP 429, so the indexed arXiv abstract supplied the wavelet evidence. The 2013 reference is the historical comparison [1]. The recent adaptations draw on a 2026 switching model [2], a December 2025 preprint [3] and a 2026 geometric classifier [4].

## Sources

[1] https://www.nature.com/articles/nmeth.2367 | Extracting intracellular diffusive states and transition rates from single-molecule tracking data
[2] https://journals.aps.org/prresearch/abstract/10.1103/ccdh-hhx8 | Achieving subtemporal resolution in the analysis of two-state single-molecule trajectories
[3] https://arxiv.org/abs/2512.08510 | Data-Efficient Learning of Anomalous Diffusion with Wavelet Representations: Enabling Direct Learning from Experimental Trajectories
[4] https://pmc.ncbi.nlm.nih.gov/articles/PMC13571939 | Characterizing cellular receptor dynamics in live fluorescence imaging using stochastic modeling and machine learning

