# Storyboard · 2.10 (simulation only)

Length 2:01. Every number on screen is from simulation and names its source. The Narration column is for Frane. Speak about 300 words in total, roughly the number given per shot. Facts for each shot are in [../OWNER_TODO.md](../OWNER_TODO.md).

R = `solutions/frane/results/`

| # | Time | Beat | Visual (clip file) | On screen | Source | Narration (owner writes) |
|---|---|---|---|---|---|---|
| 1 | 0:00-0:05 | Title | `title` card | Task 2.10, title, team | submission.json, team.json | (about 10 words) |
| 2 | 0:05-0:18 | Problem | `clips/problem.mp4`: Run 1 part temperatures animate across the grey hold | stage flat (within 0.02 K), drift +87 / +50 / +182 nm (X/Y/Z) in first 10 min, simulation | `twin.py`, `run_all.py`, `programmes.json` | (about 32 words) |
| 3 | 0:18-0:34 | Problem | `clips/bending.mp4`: live raster scan bending line-by-line + X/Y/Z drift traces | true surface, AFM recording, stage 15.0 K, pillars bend up to 86 nm, simulation | `twin.py`, `results/pillars_run1.json` | (about 40 words) |
| 4 | 0:34-0:46 | Diagnosis | `clips/diagnosis.mp4`: old two-lag error bars on holds C1 and C2 | 1 power run 3.66 / 4.27 nm, 2 power runs 3.99 / 4.66 nm, +1 temp run 0.29 / 0.38 nm, simulation | R `diagnose.json` | (about 30 words) |
| 5 | 0:46-1:00 | Approach | `clips/approach.mp4`: 6-part twin -> 4 sensors -> 6 slow echoes (10 s-2 h) -> 3 cal. runs + 64 s re-visits | slow-lag bank, 3 calibration runs, optional 64 s re-visits, simulation | `twin.py`, `estimators.py`, `PLAN.md` | (about 35 words) |
| 6 | 1:00-1:11 | Approach | `clips/unwarp.mp4`: Reference vs recorded vs sensors-only corrected scan | RMSE 3.9 -> 1.7 nm (one simulated test world) | `run_all.py`, `paper/figures/make.py` | (about 27 words) |
| 7 | 1:11-1:27 | Result | `clips/result.mp4`: 40-world early temperature hold error bars | 108 -> **6.3 nm** (sensors), 1.9 nm (+re-visits, assumes zero re-visit time, up to 1 s look-ahead; keep out of the headline), old two-lag 24.2 nm, 160 cases, simulation | R `final_summary.json` | (about 40 words) |
| 8 | 1:27-1:42 | Limits | `clips/losses.mp4`: uncalibrated twin (207 nm) and +15 min hold loss (10/160 worse, end line 0.9 vs 1.7 nm) | uncalibrated 207 nm, +15 min: 10/160 worse, end line 0.9 vs 1.7 nm, simulation | R `final_summary.json` | (about 38 words) |
| 9 | 1:42-1:53 | Limits | `clips/limits.mp4`: four honest limits appear | simulation only, assumed params, 3 cal. runs, H2 & H6 failed | `REPORT.md`, R `final_verdicts.json` | (about 28 words) |
| 10 | 1:53-2:01 | End | `end` card | repo URL | submission.json `links.repo` | (about 10 words) |
