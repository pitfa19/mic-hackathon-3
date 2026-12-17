# Digital twin of thermal drift in AFM (task 2.10, simulation only)

**Everything here is simulation. Nothing was tested on a real instrument.**

## One-command reproduction

```sh
uv run reproduce.py            # physics checks, tables, figures, frozen final summary (~15 s)
uv run reproduce.py --movie    # also renders figs/scan_bending.mp4 (requires ffmpeg)
uv run --with numpy --with scipy python3 diagnose.py   # why the old two-lag method failed (old simulator)
```

Without `uv`: `pip install -r requirements.txt`, then `python3 reproduce.py`.
The frozen final estimator test (`final.py`, 40 random simulated instruments) was run once after hashing `PLAN.md`, `twin.py`, `worlds.py`, `estimators.py`, `evaluate.py`, and `final.py` into `FREEZE.txt`. It is **not** rerun by `reproduce.py`; its stored summary and verdicts live in `results/final_summary.json` and `results/final_verdicts.json`.

## Headline results (simulation only)

- **Default twin, Run 1 (5 K/min to +15 K, hold 40 min):** the stage stays within 0.02 K after 2 min, yet the sample still drifts **87 / 50 / 182 nm (X / Y / Z)** relative to the tip in the first 10 minutes of the hold (86 / 50 / 182 nm during the 512 s scan).
- **40 random simulated instruments, 4 new programmes per mode (160 cases, temperature hold from plateau start, 3D drift error over a 512 s scan, mean [95% bootstrap CI]):**

| Method | Temp hold, start (nm) | Temp hold, +15 min (nm) | Power hold, start (nm) |
|---|---:|---:|---:|
| No correction | 108 [96, 122] | 15.1 [11.2, 19.4] | 376 [340, 413] |
| Uncalibrated nominal twin (Kalman) | 207 [166, 250] | 16.5 [12.3, 21.2] | 237 [203, 273] |
| Constant rate just before scan | 825 [718, 935] | 5.4 [4.8, 6.0] | 198 [177, 221] |
| Instant sensor map | 48 [30, 71] | 14.6 [11.1, 18.4] | 32 [24, 42] |
| Old two-lag (1 power run) | 24.2 [17.2, 32.9] | 7.7 [5.9, 9.7] | 29.8 [21.6, 39.7] |
| **This work: sensors only (slow-lag bank)** | **6.3 [5.3, 7.5]** | **1.7 [1.5, 1.9]** | **13.8 [11.4, 16.3]** |
| Re-visits only, live (every 64 s) | 29.5 [25.5, 33.6] | 1.39 [1.34, 1.44] | 8.2 [7.3, 9.1] |
| **This work: sensors + re-visits, live** | **1.9 [1.7, 2.2]** | **1.2 [1.1, 1.3]** | **2.0 [1.8, 2.2]** |
| Re-visits only, after scan | 1.8 [1.6, 2.0] | 1.02 [0.97, 1.07] | 1.03 [0.99, 1.06] |
| Sensors + re-visits, after scan | 1.25 [1.16, 1.34] | 0.98 [0.88, 1.09] | 1.14 [1.03, 1.26] |

## Losses and limits (simulation only)

- **Uncalibrated twin fails:** a Kalman filter on the nominal twin is worse than doing nothing (207 vs 108 nm); calibrated it reaches 18 nm. Needs three ~1 h calibration runs on the same instrument.
- **15 min into a hold:** 10 of 160 cases got worse than no correction with sensors only (median 14.7% remaining); a straight line between end re-visits (0.88 nm) beats sensors only (1.68 nm) in 144 of 160 cases.
- **Failed pre-registered claims:** H2 (mixed calibration vs 3 power runs for the slow-lag bank: -0.11 [-0.43, +0.21] nm, 79/81) and H6 (pre-scan feature tracking: +3.05 [-0.23, +7.75] nm, 100/60).
- **Power holds:** re-visits alone beat sensors alone live (8.2 vs 13.8 nm), and after the scan beat the combination by 0.12 [0.01, 0.23] nm.
- **Assumed parameters:** expansion coefficients come from handbook tables; heat capacities, links, lengths, sensor positions, controller, noise (0.02 K), and cantilever bending (-15 nm/K) are assumed round numbers. No piezo creep, slipping contacts, humidity, or tip wear.
- **Why the old two-lag method failed on holds (old simulator, `diagnose.py`):** calibrated on one constant-power run it gave 3.664 / 4.270 nm on holds C1 / C2; adding one temperature run to calibration cut that to 0.286 / 0.378 nm.

## Files

`twin.py`, `worlds.py`, `estimators.py`, `evaluate.py`, `final.py`, `PLAN.md`, `FREEZE.txt` (frozen) · `programmes.json` · `run_all.py` · `reproduce.py` · `diagnose.py` · `explore.py` · `old_baseline/t210_thermal_drift.py` · `results/` (all frozen tables and verdicts; no file > 2 MB).
