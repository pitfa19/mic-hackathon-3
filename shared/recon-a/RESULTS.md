# recon-a results (P1, mini): PARTIAL

The coordinator stopped this run on 2026-12-15. The work moves to the laptop. Every number below was printed by the command in `swarm/results.jsonl` (rows with agent P1, machine mini).

## Data sources that worked (mini, 2026-12-15)

- 1.2 SICM: Zenodo 24306933 token URL from `_brief/problems.md` (`https://zenodo.org/records/24306933/files/Images.zip?download=1&token=...`). Size 44,444,954 B, md5 cc497b621a5a376f8034efb9854403f6 (matches). Unzipped to `data12/Images/`, and the zip was deleted.
- 1.2 starter kit: `git clone --depth 1 --filter=blob:none --sparse https://github.com/KalininGroup/2026_ML_for_Microscopy.git` into `recon-a/up/central` (HEAD 1f534a2). The starter_kit has no diff against bd3e3f7. Symlink `recon-a/kit12m` points to it. `kit12` still points to the laptop path.
- 1.20 In2Se3: `gdown --folder https://drive.google.com/drive/folders/1wsxEU55OP1QJIsK5rneBGxkC72Rs1HbX` (237 MB zip, about 150-290 kB/s). Extracted to `data120/x/`, and the zip was deleted.
- 1.25 EMSeek WSe2: `hf download gary23ai/EMSeek` and plain curl of `https://huggingface.co/datasets/gary23ai/EMSeek/resolve/main/atomic_defects/WSe2/image/N.png` stalled. Only 45 of 107 images arrived. The bbox files are in git. No 1.25 run was done.
- 1.5 UW: `https://zenodo.org/api/records/24968106/files/<name>/content` worked for all 13 small files (after retries), into `data15/`. Helper repo `https://github.com/rajgiriUW/Hackathon2026_Support` was cloned to `up/uw`. No 1.5 run was done.

## 1.2 Fill the Gaps (25% random rows, evaluate.py, missing pixels)

- **Baseline is not reproducible as written.** BASELINE.md's 24-image `random.seed(0)` subset could not be recovered. `random.sample(sorted(590 files), 24)` (`fill12/make_subset.py sample`) gives another set, with linear **PSNR 39.70 / SSIM 0.990 / grad corr 0.8334** instead of 41.31. Six other draw variants give 33.4-37.8. The mean over all 590 images is 37.88. On the laptop, copy the original `run12/clean` file list into the repo so this split can be reused.
- Leakage guard used here: the images are time series (consecutive frames per session). Training and calibration drop every frame within ±3 positions of a test frame. That leaves 373 train and 60 calibration images (`fill12/common.py split`).

| method | PSNR | SSIM | grad corr | coverage_90 | unc-vs-error Pearson | test time |
|---|---|---|---|---|---|---|
| linear (own reproduced baseline) + conformal constant std | 39.70 | 0.990 | 0.8334 | 0.8999 | 0.00 | 0.1 s / 24 img |
| Kalman constant-velocity + RTS (m-S1-03) | 38.51 | 0.9858 | 0.8059 | 0.8956 | 0.085 | 4.3 s |
| Brownian bridge (random-walk RTS), local step variance, conformal (m-S1-03 + m-S1-02) | 39.70 | 0.990 | 0.8334 | **0.901** | **0.346** | 0.15 s |

- Uncertainty calibration: split-conformal on the 60 calibration images with the same mask recipe (scar.py CLI seeding, base seed 1). It is scaled so that 1.645 × std covers 90%. Coverage lands on 0.90 for all three methods.
- Caveat: the bridge's 15x5 local window was set after looking once at the test score of a column-only version (Pearson 0.12).
- Not finished: mask-aware residual U-Net with a mean + log-sigma head (`fill12/train_unet.py`, killed at step 3000 of 5000 with no checkpoint saved; first try diverged from per-crop normalisation, fixed). Next-line policy (greedy on the previous real frame, uncertainty-driven row add) was designed but not coded.
- Repro: `.venv-shared/bin/python recon-a/fill12/run12.py --method {linear,kalman,bridge} ...`. The full cmd is in results.jsonl.

## 1.20 Atom distances

- The baseline reproduces exactly: det 0.8732, radial error 7.76 ± 6.51 pm (`scripts/peaks120.py`, 14.9 s).
- `atoms120/unet120.py` is written but was never run. It is a heatmap U-Net ported from STO_unet.py, trained on images 0-179 with early stopping on 180-199, thresholds picked on 0-199, the same match rule, plus Atomap-style 2D Gaussian refinement.

## 1.25, 1.5

- 1.25: `defect125/common125.py` holds the baseline masks, detector and matching unchanged. `defect125/classic125.py` holds griddata, nconv and a reconstruction-free tile-wise lattice harmonic fit. Not run, because the data was incomplete.
- 1.5: data is complete in `data15/`. Not run.
