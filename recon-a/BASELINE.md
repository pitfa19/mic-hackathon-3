# recon-a baselines (measured 2026-12-14, Apple M5, 10 cores, 24 GB RAM, CPU only)

## 1.2 Fill the Gaps (EPFL) - RUNS

- Data: Zenodo record 24306933 (token URL), single file `Images.zip` 44,444,954 bytes (97 MB unzipped), CC-BY-SA-4.0, title "SICM images dataset". 590 images: 391 png + 126 tiff at 200x300 uint16, 27 tiff 256x256 uint16, 46 tiff 256x256x3 uint8. Only SICM images are in the record, no STEM set found there.
- Starter kit (central repo, sparse checkout, symlink `kit12/`): `scar.py` (12 mask types, recipes, manifest.csv), `evaluate.py`, `scar_notebook.ipynb`, `check_setup.py`.
- Subset: 24 images drawn with `random.seed(0)` from the 590 -> `run12/clean/`.
- Commands (from recon-a/):
  - `.venv/bin/python kit12/scar.py run12/clean run12/scar25 -m "random_rows:fraction=0.25" --seed 0 --fill nan` (and `scar50` with 0.50)
  - `.venv/bin/python scripts/inpaint12.py run12/scar25 run12/recon25` (nearest scanned row copy, and per-column linear interpolation between scanned rows)
  - `.venv/bin/python kit12/evaluate.py --manifest run12/scar25/manifest.csv --recon run12/recon25/linear --out run12/eval_25_linear.csv`
- Printed by evaluate.py, MEAN over 24 images, "missing pixels" column (images are uint16, 0..65535 range, so MSE is in raw counts squared):

| rows masked | inpainter | MSE | PSNR | SSIM | Pearson | grad corr |
|---|---|---|---|---|---|---|
| 25% | nearest row | 8.334e+05 | 38.16 | 0.9868 | 0.9931 | 0.7924 |
| 25% | linear | 4.096e+05 | 41.31 | 0.9927 | 0.9962 | 0.8321 |
| 50% | nearest row | 1.27e+06 | 36.35 | 0.9700 | 0.9904 | 0.7088 |
| 50% | linear | 5.991e+05 | 39.55 | 0.9829 | 0.9952 | 0.7914 |

- Wall time: download 12.2 s, scar.py 24 images ~3.5 s, both inpainters 0.3 s, evaluate.py ~0.7 s per run.
- Scoring (task text): accuracy on masked pixels (MSE/PSNR/SSIM/correlation via evaluate.py), uncertainty calibration (evaluate.py `--uncertainty` gives uncertainty-vs-error Pearson and coverage_90), generalisation to unseen data, physical plausibility. Judged, no leaderboard found in the kit.
- Note: the trivial linear baseline is already at PSNR 41 / SSIM 0.99 on random rows at 25%, so headroom on plain row masks is small. The value is in uncertainty maps, harder masks (lakes, cut, 4x undersampling) and next-frame line prediction.

## 1.25 Reconstruction-Free Defect Detection from Sparse STEM (UTK) - RUNS

- Data: `gary23ai/EMSeek` on Hugging Face, only `atomic_defects/WSe2` downloaded: 321 files, 92,730,582 bytes (100 MB on disk). 107 images 1024x1024 uint8 (`image/N.png`), 107 label PNGs (`label/N.png`), 107 YOLO-format box files (`bbox/N.txt`: class cx cy w h, all class 0, boxes 7x7 px). 16,030 defects total, 124 to 178 per image (mean 149.8). No dev/eval split file and no sampling masks found in the folder, the task README promises both.
- Central repo folder holds only `1.25_README.md`. Reference repo `icthrm/Sparse-Sampling-Reconstruction` (FSHNet): 22 MB, last push 2021-12-09, no licence, 4 pretrained `.pkl` checkpoints. Not run.
- Defects are dark sites (vacancies): lattice-residual z-score at annotated centres is about -4.5 (measured on images 1-3).
- Baseline (`scripts/defect125.py`): random pixel mask at the given fraction, `scipy.interpolate.griddata` linear fill, then remove periodic lattice (top 0.1% FFT amplitudes), Gaussian-smooth residual (sigma 2.5 px), robust z, local minima below -k. k tuned per condition on images 1-10, reported on images 11-50 (40 images). Match: one-to-one Hungarian, tolerance 4.0 px (lattice FFT period is 13.8 px).
- Command: `.venv/bin/python scripts/defect125.py data125/atomic_defects/WSe2` (wall 40.4 s, 8 processes)
- Printed:

| pixels sampled | k | precision | recall | F1 | TP / FP / FN | loc err | recon time | detect time |
|---|---|---|---|---|---|---|---|---|
| 100% (full image) | 4.00 | 0.671 | 0.858 | 0.753 | 5136 / 2521 / 852 | 1.06 px | 0 | 36 ms/img |
| 25% | 3.25 | 0.384 | 0.454 | 0.416 | 2717 / 4359 / 3271 | 1.47 px | 3.03 s/img | 39 ms/img |
| 10% | 2.75 | 0.094 | 0.196 | 0.127 | 1175 / 11349 / 4813 | 1.73 px | 1.08 s/img | 37 ms/img |

- Scoring (task text): precision, recall, localization error and processing time across sampling fractions, comparison of direct inference with reconstruct-then-detect under the same budget, reproducible notebook with success and failure cases. Judged, no official scoring script found.
- Note: naive interpolation collapses fast (F1 0.75 -> 0.42 -> 0.13), so there is a large measurable gap for a learned sparse-input detector to close. Split is by image id only, sequences are not marked in the data.

## 1.20 Interatomic Distance in Quintuple-Layer STEM (SKKU) - RUNS (classical baseline), provided U-Net not run

- Data: Google Drive folder holds one file `datasets_In2Se3.zip` (237 MB download, 259 MB unzipped), fetched with gdown without login. Content `datasets_In2Se3/N1000_clean10_low0_high90/`: 1000 simulated HAADF-STEM images (256x256 float32 tif, pixel 0.099172 A, beta-In2Se3 zone [100], thickness 10 to 50 nm), `labels.csv` (103,021 columns: image_id, type In/Se, site In / Se_outer / Se_center, layer, x_px, y_px, plus DM-convention x_px_dm, y_px_dm), `meta.csv` (per-image thickness, rotation, blur, dose, noise group), `recipe.json`. Groups: 100 clean, 900 high-noise, 0 low-noise.
- Central repo folder: `1.20_README.md`, `Hackathon3_Proposal_QL-STEM_In2Se3_YMKim.docx`, `STO_unet.py` (28.6 KB, SrTiO3 U-Net: heatmap training, peak extraction, `match()` and `evaluate()` with `--tol-A 0.5 --margin-A 0.8 --min-dist-A 1.5`, comments in Korean). No trained weights, no SrTiO3 dataset, no separate Atomap script and no In2Se3 evaluation script. `STO_unet.py` expects `STO_001/datasets/...` paths and Sr/TiO site names, so it needs porting to the In2Se3 labels.
- Baseline (`scripts/peaks120.py`): Gaussian smooth, `peak_local_max`, centre-of-mass refine in a 7x7 window, matched with the organisers' `match()` rule copied from `STO_unet.py` (Hungarian, tolerance 0.5 A = 5.04 px, margin 0.8 A). sigma and threshold picked on images 0-199 (best sigma 1.5 px, threshold_rel 0.4, which is the edge of my grid), reported on images 200-999.
- Command: `.venv/bin/python scripts/peaks120.py data120/x/datasets_In2Se3/N1000_clean10_low0_high90` (wall 23.0 s)
- Printed (EVAL images 200-999):

| group | n_gt | detection rate | false per gt | radial error mean | std | median | precision x / y |
|---|---|---|---|---|---|---|---|
| all | 71735 | 0.8732 | 0.0009 | 7.76 pm | 6.51 pm | 5.79 pm | 7.17 / 7.15 pm |
| clean | 7190 | 0.8890 | 0.0000 | 3.27 pm | 2.27 pm | 2.77 pm | 2.83 / 2.80 pm |
| high noise | 64545 | 0.8715 | 0.0009 | 8.27 pm | 6.64 pm | 6.35 pm | 7.50 / 7.49 pm |

- Scoring (task text): match predictions to known coordinates within 0.5 A, report mean and std of errors in pm, compare with Atomap using the same evaluation code, plus in-plane, out-of-plane and van der Waals gap distances.
