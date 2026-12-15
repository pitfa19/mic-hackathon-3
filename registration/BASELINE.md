# Measured baselines: registration tasks (1.5, 1.6, 1.7)

Run 2026-12-14 on the laptop (Apple M5, 10 cores, 24 GB RAM). venv: `registration/.venv` (Python 3.12, uv).
Every number below was printed by the command shown. Nothing is estimated unless labelled "estimate".

## 1.5 Sub-Diffraction PL Prediction (UW): RUNS (weak baseline)

- Record: Zenodo 24968106 (DOI 10.5281/zenodo.24968106), 15 files, 15.28 GB total. Two files carry almost all of it:
  `wrinkle705_00.h5` 13968 MB (raw trEFM, "reference point"), `instfreq.npy` 1311 MB (128x64x40000 per-pixel time traces).
  Everything else is 3.1 MB in total. Downloaded: 9 small files (1.7 MB) into `data/uw/`. NOT downloaded: instfreq.npy, the h5.
- Loaded (`scripts/uw_load.py`):
  - `topo.npy`, `tfp.npy`, `shift.npy`: (64, 128) float32, 20 x 10 um, 156.2 nm/px.
  - `PL_brightness_ROI.npy`: (22, 40) float64, organizer's pre-cropped PL (500 nm/px, so 20 x 11 um, not 20 x 10).
  - `PL_brightness_raw.txt`: (90, 90), 45 x 45 um, 500 nm/px. Helper notebook registers it by hand: flip rows, rotate 95 deg, crop `[30:52, 25:65]`.
  - `wrinkle705.ibw`: (128, 64, 4) HeightTrace + UserIn0/1/2. `wrinkle_region_kpfm.ibw`: (256, 256, 4) Height, Amplitude, Phase, NapPotential, 20 x 20 um, 78 nm/px.
  - `peak*/valley*_640nm_histogram_data.txt`: (3907, 2) time-resolved PL traces at 6 labelled pixels (coords in `repo_uw/PL_brightness_label_coords.csv`).
- Command: `.venv/bin/python -I scripts/uw_baseline.py data/uw` (wall 0.7 s compute, 17 s incl. imports)
- Method: PL ROI cubic-upsampled 22x40 -> 64x128, plane-flattened topo, ridge (RidgeCV) from 3 AFM channels (topo_flat, tfp, shift) to PL per pixel, 4-fold blocked spatial CV over x (each held-out block = 32 columns = 5 um).
- Printed held-out R^2 (pooled over the 4 blocks):
  - organizer alignment, no shift, raw AFM: **-0.100** (per block -2.747, 0.195, -0.526, 0.046)
  - same, AFM blurred sigma=2 px: -0.732
  - shift dy=-10 dx=-4 px (found by maximising |r| PL vs tfp), raw: +0.013
  - same shift, AFM blurred sigma=2 px: **+0.261** (per block -1.494, 0.319, 0.441, 0.038)
  - shift dy=-7 dx=-1 (max |r| vs topo_flat, |r|=0.647), blurred: +0.159
  - null control (PL rolled 64 columns): -0.567
- Pearson r PL vs AFM at organizer alignment: topo_flat 0.356, tfp 0.000, shift 0.049. After a (-7, -1) px shift, topo_flat r = 0.647.
- Caveats: the shift was picked on all pixels (2 parameters, mild leak). Best shifts sit at or near the search edge in y (-10 of +-10), so the ROI crop is off by more than 1.5 um in y or the 11 um vs 10 um height mismatch matters. Block 0 (left 5 um) is negative in every variant. Only 880 real PL pixels exist: upsampled PL targets are interpolated, not measured.
- Scoring: none provided. No held-out sub-diffraction PL ground truth exists (PL is diffraction-limited by construction), so the team must define its own metric (blocked-CV R^2 at PL resolution after re-blurring the prediction, plus the 6 labelled peak/valley lifetimes as a sanity check).
- What is missing for a real attempt: proper registration from `PL_brightness_raw.txt` (rotation + flip + scale + shift against topo/KPFM height), the 1.3 GB `instfreq.npy` for time-resolved features, and an uncertainty estimate.

## RFI registration runs

Run from `registration/`. The `real` line gives elapsed seconds including imports. NCC (normalized cross-correlation measuring linear image agreement) selects the patch. RFI SSIM (structural similarity comparing local brightness, contrast and structure) uses the repository's `hackathon_alignment.compare.compare_structural_similarity_2d` on that patch and template. Scores are in-sample. Coordinates give row and column in the search image. Demo estimates cover visualizing these offline results.

### 1.6 Multiscale electron tomography

Real projection matches are weak and shift with depth. The medium file was truncated, so the script maps complete planes only and uses the first available depth windows printed below. It averages high-magnification central slices, resizes by the voxel spacing ratio and searches translations in each medium projection. The largest NCC and largest SSIM occur at different depths. Overlap remains unverified. Full central-volume scoring needs the missing medium planes. Demo estimate 3–5 h.

```text
$ /usr/bin/time -p .venv/bin/python scripts/rfi_match.py 1.6
data/et_high/G04_L15_ts_007_11__00Apx.mrc complete planes 68 of 68 voxel A 11.0
data/et_med/G04_L15_ts_014_40__00Apx.mrc complete planes 33 of 150 voxel A 40.0
high z=[19,49) template (152, 152)
medium z=[0,9) rot_ccw=0 sign=1 top_left=(648,61) NCC=0.053301 RFI_SSIM=0.047886
medium z=[8,17) rot_ccw=0 sign=1 top_left=(648,62) NCC=0.047207 RFI_SSIM=0.043889
medium z=[16,25) rot_ccw=0 sign=1 top_left=(633,673) NCC=0.042419 RFI_SSIM=0.044837
medium z=[24,33) rot_ccw=0 sign=1 top_left=(740,196) NCC=0.048694 RFI_SSIM=0.057293
real 1.59
user 0.73
sys 0.17
```

### 1.7 X-ray and electron microscopy

Real paired search maps and mosaics fail the slab identification control. Every electron map prefers a different slab by absolute NCC. Both modalities use 24-pixel block averages and a difference of Gaussian filters. Search translations, quarter turns and both contrast signs at a fixed relative pixel scale. SSIM uses the selected polarity. No physical scale calibration, landmark validation or volumetric alignment. The local SXT folder contains X-ray volumes and only planar electron maps. Demo estimate 4–6 h.

```text
$ /usr/bin/time -p .venv/bin/python scripts/rfi_match.py 1.7
10 ET (164, 122)
10 SXT (275, 275)
11 ET (170, 122)
11 SXT (275, 275)
15 ET (166, 120)
15 SXT (275, 275)
ET=10 SXT=10 rot_ccw=90 sign=1 top_left=(88,88) NCC=0.231008 RFI_SSIM=0.216057
ET=10 SXT=11 rot_ccw=90 sign=1 top_left=(122,82) NCC=0.247409 RFI_SSIM=0.188921
ET=10 SXT=15 rot_ccw=90 sign=1 top_left=(102,86) NCC=0.209646 RFI_SSIM=0.168128
ET=11 SXT=10 rot_ccw=0 sign=-1 top_left=(39,23) NCC=0.242688 RFI_SSIM=0.213092
ET=11 SXT=11 rot_ccw=0 sign=-1 top_left=(36,19) NCC=0.223576 RFI_SSIM=0.194132
ET=11 SXT=15 rot_ccw=0 sign=-1 top_left=(15,22) NCC=0.210561 RFI_SSIM=0.136552
ET=15 SXT=10 rot_ccw=180 sign=1 top_left=(31,39) NCC=0.266834 RFI_SSIM=0.275308
ET=15 SXT=11 rot_ccw=180 sign=1 top_left=(40,33) NCC=0.267630 RFI_SSIM=0.258422
ET=15 SXT=15 rot_ccw=180 sign=1 top_left=(5,36) NCC=0.201731 RFI_SSIM=0.125382
same-slab top-1 by absolute NCC 0/3
real 1.90
user 1.70
sys 0.19
```

