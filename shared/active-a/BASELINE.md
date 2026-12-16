# active-a baselines (measured 2026-12-14, Apple M5, 10 cores, 24 GB, CPU only, Python 3.12 venv)

## (a) 3.21 TwinLitho -- RUNS

Command (from `active-a/out_twinlitho/`, copy of repo notebook, repo cloned at `active-a/twinlitho`):

    MPLBACKEND=Agg ../.venv/bin/jupyter nbconvert --to notebook --execute TwinLitho_Challenge.ipynb --output executed.ipynb

Wall time: 15.9 s total for the whole notebook (nbconvert `time`), deps: numpy scipy matplotlib only. No external data.

Printed by notebook cell 18 (mean over layouts, IoU is the primary score):

    Held-out layouts (12 lines/dots/rings, nominal)
    Uniform        IoU 0.129  Dice 0.189  edge 2.45 nm  missing 6/12  time 0.00 ms
    Physics 35     IoU 0.320  Dice 0.416  edge 0.79 nm  missing 4/12  time 36.63 ms
    ML             IoU 0.207  Dice 0.252  edge 0.90 nm  missing 8/12  time 0.66 ms
    ML + refine 5  IoU 0.240  Dice 0.329  edge 1.15 nm  missing 4/12  time 5.92 ms
    Unseen bowties (8, nominal)
    Uniform        IoU 0.652  Dice 0.789  edge 0.97 nm  missing 0/8  time 0.00 ms
    Physics 35     IoU 0.795  Dice 0.886  edge 0.54 nm  missing 0/8  time 36.98 ms
    ML             IoU 0.794  Dice 0.885  edge 0.57 nm  missing 0/8  time 0.67 ms
    ML + refine 5  IoU 0.762  Dice 0.865  edge 0.62 nm  missing 0/8  time 5.95 ms
    Process shift (same 12 layouts, planned on nominal twin, scored on dx=4, gain=0.87, core=1.35)
    Uniform        IoU 0.003  Dice 0.005  edge 4.67 nm  missing 10/12  time 0.01 ms
    Physics 35     IoU 0.082  Dice 0.127  edge 1.94 nm  missing 6/12  time 40.66 ms
    ML             IoU 0.097  Dice 0.148  edge 1.49 nm  missing 8/12  time 0.74 ms
    ML + refine 5  IoU 0.069  Dice 0.105  edge 2.23 nm  missing 8/12  time 6.53 ms

IoU values match the README reference table exactly (deterministic, seed 2026).

Metric (docs/CHALLENGE.md + `metrics()`): mean per-layout intersection over union between the hard-developed mask
(`forward(dose) >= 1`) and the binary 80x80 target. Secondary: Dice, symmetric mean contour distance in nm
(undefined when a contour is missing, counted as "missing"), mean dose, per-layout inference ms.
Dose must be finite in [0, 4.0]. Baseline "ML" is a 6-feature ridge regression, not a neural net.
"Physics 35" = 35 steps projected gradient on exposure squared error + dose penalty.
Submission (docs/SUBMISSION.md): notebook/script, per-layout CSV with the reference fields, short report, plus v2 digital-twin
recipe export (already demonstrated in notebook cells 24-26: `rmse 0.0142, estimated_us 202.2, skipped 6, clipped 0`).
Note: process shift is public in the notebook, organisers say to use a fresh hidden process if ranking.
Many held-out layouts score IoU 0 for every method (thin features never reach threshold): large headroom.

## 3.4 RAINBOT | Synthetic smoke test only

Reference correction reduced simulated lighting error. Live testing requires qualification.

From active-a, `ls -la rainbot` shows only abs.html and full.html. The sole reference in central/3.4_README.md is the preprint. No calibration recordings, filter or allowed ratios were supplied locally. This establishes local absence only. Line 13 states “Teams that qualify in Phase 1 will operate the physical RAINBOT remotely through its digital twin” in a supervised run.

Installed from local cache with `uv pip install --offline --python active-a/.venv/bin/python scikit-image` from the project root. Run from active-a.

    /usr/bin/time -p .venv/bin/python rainbot_smoke.py
    calibration mean_DE00 raw=5.362 corrected=0.645
    synthetic trials=24 best_trial=20 dyes=[0.2 0.4 0.1] best_measured_DE00=4.687 noiseless_DE00=4.743
    real 0.64

DE00 measures perceptual colour difference, lower is better. The filter divides by the observed reference channel gains. A Gaussian process predicts dye error and uncertainty to choose the next recipe. The simulated dye grid, white reference and target are illustrative. No physical trials or qualification score.

## 3.14 ORNL | Bundled spectra and synthetic injections

The detector finds strong injected changes but misses most weaker patches. There are no novelty labels in the bundled scans.

From active-a, using the same mexpsimu package as the quickstart in out_mexpsimu.

    /usr/bin/time -p .venv/bin/python baseline_314.py
    PTO_BEPS_1d7um: spectra (100, 100, 256), vstep (256,); PCA5 flagged 200 px (top 2%); clustered(>=2 nb) 125, isolated(0 nb) 31, other 44; IsoForest flagged 200, overlap with PCA 68; clustered bbox rows/cols (11, 91, 9, 99); 0.32 s
    injection strength s=1.0: recall 1.000  precision 1.000  rec_art 1.000  rec_nov 1.000  rule_acc 1.000  end2end 1.000  (mean of 10 seeds)
    injection strength s=0.5: recall 0.483  precision 0.483  rec_art 0.964  rec_nov 0.003  rule_acc 0.988  end2end 0.478  (mean of 10 seeds)
    injection strength s=0.25: recall 0.244  precision 0.244  rec_art 0.489  rec_nov 0.000  rule_acc 0.989  end2end 0.242  (mean of 10 seeds)
    injection strength s=0.1: recall 0.007  precision 0.007  rec_art 0.014  rec_nov 0.000  rule_acc 0.600  end2end 0.004  (mean of 10 seeds)
    real 2.63

Selected stdout above. Wall time covers all presets and injections. PCA ranks spectra by reconstruction error. Adjacent flags suggest novelty. Overlap counts agreement with Isolation Forest, a separate outlier detector. The injection test fixes the flag budget to the known injected count. End2end is the fraction of injected pixels detected and correctly typed. This is an offline test with artificial labels.
