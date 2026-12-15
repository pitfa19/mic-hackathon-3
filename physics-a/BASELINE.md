# Physics A baseline runs

Run from `/Users/fabijanpitlovic/Documents/mic-hackathon-3/physics-a`. Wall time uses the real time printed by /usr/bin/time including imports. Demo hours are planning estimates for a local walkthrough.

## 2.1 Ferroelectric domains

The organiser GIFs reproduce the prior wall speeds. These estimates use absolute switched-area change divided by mean wall length and elapsed time. Opposing motions can cancel. Raw phase files and a predictive law remain outside this run.

```sh
/usr/bin/time -p .venv/bin/python scripts/task21_pfm.py data21 repo21/pfm_series_metadata.csv
```

| Series | Valid intervals | Mean velocity (nm/s) | Median | 90th percentile | Max |
|---|---:|---:|---:|---:|---:|
| CC | 51/80 | 0.229 | 0.201 | 0.487 | 0.625 |
| DD | 39/79 | 0.390 | 0.242 | 0.917 | 1.572 |
| HH | 38/38 | 0.022 | 0.018 | 0.040 | 0.068 |

Wall 46.76 s. Script timer 46.3 s. Estimated 3–5 h for overlays and bias plots.

## 2.2 Graphene

Carbon pairs show a reproducible distance distribution. The silicon-carbon fit fails to beat a constant on held-out frames.

```sh
/usr/bin/time -p .venv/bin/python scripts/task22_graphene_ff.py data22/3DStack13-1-coord.npy
```

Fit a Morse curve to negative log pair density on the training frames. Score the same quantity on frames 40–49. R² measures variance explained relative to the mean. RMSE is root mean squared prediction error.

| Pair | Train R² | Train RMSE (kT) | Validation R² | Validation RMSE (kT) |
|---|---:|---:|---:|---:|
| C-C | 0.9397 | 0.3178 | 0.7475 | 0.5345 |
| Si-C | 0.8272 | 0.1688 | -0.0908 | 0.3818 |

The nominal scale gives a training median C-C distance of 2.686 Å. The fit assumes a graphene calibration of 0.1652 Å/px. The fitted well depths are unstable. This is a structural proxy only. Actual forces and equilibrium are unverified.

Wall 1.64 s. Script timer 0.15 s. Estimated 5–8 h for calibration checks and residual plots.

## 2.6 Ising descriptors

Spectral features retained their classification accuracy after rotation and translation. Textbook features scored higher.

```sh
/usr/bin/time -p .venv/bin/python scripts/task26_descriptors.py
```

Simulated 240 spin grids (32x32) across 4 regimes. Scaling, dimensionality reduction and classification were fitted separately inside each training fold. Symmetry is built into the features. Learning it from raw images remains open.

| Features | 5-fold accuracy | Rotated and shifted test accuracy |
|---|---:|---:|
| Textbook | 0.9917 | 0.9917 |
| Radial spectrum | 0.9750 | 0.9750 |
| Spectrum + patches | 0.9750 | 0.9750 |

Wall 6.09 s. Script timer 1.55 s. Estimated 2–4 h for example lattices and classification plots.
