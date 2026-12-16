# Scout S1: sparse-scan recon, calibrated uncertainty, active acquisition

Agent: S1, 2026-12-15. Tasks: 1.2, 1.25, 1.14, 1.5, 2.5. Method ids refer to `methods.jsonl` (m-S1-01 to m-S1-21).
Expected gains below are my estimates from the cited papers and the baseline numbers, not runs. Nothing was trained.

MCP status during this scout: arxiv and github worked. huggingface, openalex, pubmed, biorxiv and x failed to connect (timeouts), so no X leads and no HF weight-size checks. Web search covered the gap.

## Blockers found (fix before running anything)

1. **1.2 starter kit is missing on the mini.** `recon-a/kit12` is a symlink to `/Users/fabijanpitlovic/...` (laptop path), and `recon-a/repo/central/.../starter_kit/` is empty. `run12/scar25/manifest.csv` is also missing (only `masks/`). `evaluate.py` and `scar.py` must be re-synced from the laptop or the central repo before any 1.2 number can be scored with the official scorer.
2. **2.5 code is missing on the mini.** `mlm3-physics/MLM3_Challenges/tem_hrtem_surrogate/` holds only an empty `hpc/`, and `mlm3/hrtem_desc` is absent. The baseline in BASELINE.md was run elsewhere.
3. Leakage guards: 1.2 scores on the 24 images in `run12/clean` (random.seed(0) draw), so any learned model trains on the other 566 images only. 1.25 tunes k on images 1-10 and reports on 11-50, so a learned detector trains on 51-107 only (57 images).

---

## 1.2 Fill the Gaps (top priority)

Baseline: linear per-column, PSNR 41.31 / SSIM 0.9927 / grad corr 0.8321 at 25% random rows (50%: 39.55 / 0.9829). No uncertainty, no skip policy.
The judges' own reference is the Partial-Scan paper (Ayar, Fantner et al., Small Methods 2025, DOI 10.1002/smtd.202501080): partial-conv U-Net, ~43 dB at 30% random line masking on 815 SICM images. Beating that story with calibrated uncertainty and a skip policy is the win condition.

### Rank 1: mask-aware U-Net + QUTCC quantile head + split-conformal (m-S1-01 + m-S1-02)
- Library: torch (MPS), numpy. About 250 lines total.
- Net: U-Net, 4 levels, base 32 channels (about 2 M params), input = [masked image normalised per image to 0..1, mask, column-linear fill] (3 channels), predict a residual over the linear fill. Partial convs are optional: feeding the mask + linear fill as channels gets most of the gain with plain convs.
- Quantile head (QUTCC): concatenate a tau embedding (tau sampled from U(0.05, 0.95) each step, sinusoidal 16-d, broadcast) at the bottleneck. Loss = pinball(tau) on masked pixels + 0.2 x (1 - SSIM) at tau = 0.5.
- Training: 566 non-test images, random 128x128 crops, random masks drawn from scar.py recipes (random_rows 0.1 to 0.6, regular rows, pixel runs, lakes), AdamW lr 5e-4, batch 16, 20 k steps (~1-2 h MPS). Augment: flips, 90-degree rotations only where masks are row-based after rotation.
- Calibration: hold out 60 of the 566 images. Score s = |y - q50| / (q95 - q05 + eps) on masked pixels, take the 0.9 conformal quantile, scale the interval. Gives coverage_90 at 0.90 by construction on exchangeable data.
- Output for evaluate.py `--uncertainty`: half interval width (or sigma = width / 3.29).
- Expected gain: +1.5 to +2.5 dB PSNR at 25% rows (to about 43 dB, matching the Partial-Scan paper's 43 dB at 30%), grad corr 0.83 to 0.9+, coverage_90 near 0.90, uncertainty-error Pearson 0.5+. Reason: row neighbours plus learned texture beat straight vertical lines, and the conformal step is distribution-free.

### Rank 2: Kalman + RTS sequential reconstruction (m-S1-03), the next-line predictor
- numpy only, about 120 lines, no training, under 1 s per image.
- State per row: [h(row), dh/drow] for each column (constant-velocity model along the slow-scan axis), process noise q per column estimated from the measured rows' second differences, measurement noise r from the high-pass residual of measured rows. A skipped row is a missing observation (predict step only).
- Forward pass = causal estimate and its variance for the next row (this is the next-frame skip score). RTS backward pass = full smoothed fill + posterior variance.
- Optional lateral coupling: smooth q across columns, or run a second pass along rows and fuse by inverse variance.
- Expected gain: PSNR about equal to linear (RTS with constant velocity is close to cubic-spline smoothing, so +0 to +0.5 dB), but it gives an analytic uncertainty that grows with gap length and a causal one-step-ahead prediction. Use it as the uncertainty and skip-policy baseline that the U-Net must beat, and as a fallback if the U-Net fails on unseen modalities (STEM).

### Rank 3: deepinv DPIR / DiffPIR plug-and-play (m-S1-04), zero training
- `uv pip install --python .venv-shared/bin/python deepinv` (dry-run OK, 5 packages). `deepinv.physics.Inpainting(mask)`, `deepinv.optim.DPIR` or `deepinv.sampling.DiffPIR`, grey DRUNet weights (download small, check size first).
- About 40 lines. DPIR sigma schedule 49/255 down to noise level, 8 iterations.
- Expected: about +0.5 to +1.5 dB over linear with no training. DiffPIR with 8 seeds gives a sample spread for uncertainty, then conformalise it the same way as Rank 1.

### Next-frame skip policy (the scored "which lines to skip" output)
Same budget comparisons as the task asks: random rows, regular rows, pixel runs, and the learned policy, each at 25 / 50 / 75% skipped.
1. Score each row of frame t+1 by the calibrated interval width from frame t (Rank 1), or by the Kalman forward variance (Rank 2). Skip the lowest-uncertainty rows (m-S1-13, arXiv:2310.16102 recipe).
2. Better: greedy expected-error reduction from an ensemble covariance (m-S1-14, arXiv:2610.27464). Draw K = 8 reconstructions (K different re-maskings of observed rows, or DiffPIR seeds), compute row covariance, greedily pick rows that most reduce total variance of the others. About 60 lines.
3. Deterministic data-only baseline: QR pivoting on a row-POD basis (m-S1-07, arXiv:1701.07569), about 20 lines with `python-sensors` (installs, checked).
- Since the dataset has no time series, simulate frame-to-frame motion: frame t+1 = frame t shifted by a small random drift (1-3 px) plus a local elastic warp. Report reconstruction error vs scan budget for each policy.
- Expected: at equal budget, uncertainty-driven skipping should beat random rows clearly at high skip fractions (50% and above), because flat regions need few rows and cell edges need many.

Cheap extras: directional interpolation along local edge orientation (m-S1-18, arXiv:2602.04051) as a classical rung, and AFM-net style transplant of masks onto extra greyscale images to fight overfitting (m-S1-19, DOI 10.1038/s41524-026-02179-7).
Skip on the mini: BrushNet LoRA (m-S1-17, arXiv:2603.14850) needs an SD-class model and a GPU.
Stretch only: small conditional diffusion (SOLID, m-S1-05, arXiv:2603.04431) for "several possible reconstructions". arXiv:2609.06135 shows conditional diffusion gives better uncertainty than prior-guided diffusion, but no systematic accuracy gain over a deterministic U-Net, so it is not worth it before Rank 1 is done.

---

## 1.25 Sparse STEM Defects

Baseline (40 eval images, tolerance 4 px): F1 0.753 (100%), 0.416 (25%), 0.127 (10%). Recon via griddata costs 3.03 s/img at 25%.

### Rank 1: reconstruction-free lattice fit on observed pixels only (m-S1-20)
- `uv pip install finufft` (1 package, checked). numpy, about 80 lines, well under 1 s per image.
- Step 1: type-1 NUFFT of the observed pixels (mean-subtracted) onto a 1024x1024 frequency grid, density-compensated by the sampling fraction. Find the lattice peaks (period 13.8 px known from BASELINE.md, search near it).
- Step 2: least-squares fit of a periodic model (the top 20-40 lattice harmonics plus a low-order background) to observed pixels only. With 10% of 1024^2 pixels that is about 105 k equations for about 100 unknowns, so the fit stays well-posed even at 1-5%.
- Step 3: residual at observed pixels, Gaussian kernel-weighted local mean of residuals over observed pixels within sigma 2.5 px (normalised convolution: smooth(r*m)/smooth(m)), robust z, local minima below -k. Tune k on images 1-10 only, report 11-50.
- Expected: big gain at 10% (from 0.127 toward 0.4-0.6) because the baseline's error is dominated by interpolation smearing, not by missing defect pixels. Each defect (7x7 box, about 49 px) still has about 5 observed pixels at 10%. Also about 10x faster than griddata recon. This directly answers the task question "does detection need reconstruction?".

### Rank 2: direct sparse-input heatmap U-Net (m-S1-01 architecture, AtomAI-style heatmap)
- torch, about 200 lines. Input = [observed values with zeros elsewhere, mask, normalised-convolution fill], output = defect heatmap (Gaussian sigma 1.5 px at YOLO box centres). Train on images 51-107 at random fractions 5-50%, 256x256 crops, focal or weighted BCE, 10 k steps (1-2 h MPS). Peaks via `skimage.feature.peak_local_max`, same Hungarian 4 px matching.
- Optional teacher: EMSeek Ref-UNet (m-S1-12, DOI 10.1126/sciadv.aed0583, github PEESEgroup/EMSeek) on full images for soft labels. Weights size not checked.
- Expected: F1 at 25% from 0.416 to 0.6-0.7, at 10% to about 0.4-0.5. Reason: 57 training images x about 150 defects = about 8.5 k positives, enough for a small heatmap net, and the net sees the mask so it learns not to fire on gaps.

### Rank 3: reconstruct-then-detect with the 1.2 network (shared model)
- Fine-tune the 1.2 U-Net on 256 crops of images 51-107 with random pixel masks, then run the existing FFT-residual detector. This is the fair "reconstruction-based" comparison row the task demands, under the same budget.
- Expected: better than griddata, below Rank 1/2 at 10%.
- Bonus: the 1.2 conformal interval also gives a per-defect confidence (interval width at the detected site).

Report all three at 5 / 10 / 25 / 50 / 100% with precision, recall, loc error, ms per image, same split.

---

## 1.14 Force-Curve Recon (NHF PyPI data, 10 k curves x 150 samples)

Baseline: linear at 25% (38 pts) median NRMSE 2.68%, at 10% (15 pts) 5.81%, |dAdhesion| 1.35% / 4.73%. Noise floor (baseline std) is 3.20% of range, and retained samples count in the error, so at 25% we are already near the floor. Per README, run the oracle first: project each full curve on the top-k POD modes (k = 5, 10, 20) and report that NRMSE as the ceiling. Then focus on 10% and 5% (8 pts), where the headroom is.

### Rank 1: gappy POD + Q-DEIM sample selection (m-S1-07)
- numpy + `python-sensors` (or 10 lines of `scipy.linalg.qr(..., pivoting=True)`). About 60 lines, seconds.
- Split curves by pixel blocks (left half of the 100x100 map train, right half test) to avoid spatial leakage. Align curves on the z axis first (the 150 samples are on a fixed time grid in WaveMode, so use them as is).
- POD on train curves (k = 8 to 15 modes). Pick sample indices by QR pivoting on the mode matrix (Q-DEIM, arXiv:1505.00370), extended to more samples than modes (arXiv:1701.07569 SSPOR). Reconstruct test curves by least squares on the modes at those indices, with a small ridge term.
- Compare at the same point budget: uniform + linear (baseline), uniform + POD, QDEIM + POD.
- Expected: at 10% the median NRMSE from 5.81% toward the POD ceiling (likely about 3.5-4.5%) and adhesion error from 4.73% to about 2%. Reason: QR pivoting puts samples at the contact and the adhesion minimum, where uniform sampling misses the extreme value. FlowReconBench (arXiv:2611.06912) reports gappy POD leads in exactly this low-order regime.

### Rank 2: conditional neural process with topography context (m-S1-08, CACNP style)
- torch, about 150 lines (a plain CNP is enough: encoder over (t, F) pairs + pixel topography value, decoder outputs mean and log-variance per t). 1 h MPS.
- Gives per-sample uncertainty and a principled "which extra points to measure" rule (largest predicted variance). Expected accuracy similar to Rank 1, plus calibrated error bars.

### Rank 3: Kalman/RTS along the curve (m-S1-03 idea, 1D)
- Same 120-line filter as 1.2 but over time within a curve, with a higher process noise in the contact region. Analytic variance, no training. Useful when the material changes and POD modes do not transfer.

---

## 1.5 Sharper Light Maps (unscored; define the metric)

Baseline: RidgeCV R2 -0.100 raw, +0.261 shifted + blurred, 4-fold blocked CV over x. 880 real PL pixels.
Metric to report (as BASELINE.md suggests): blocked-CV R2 at PL resolution after re-blurring and downsampling the prediction, plus the 6 labelled peak/valley lifetimes as a sanity check.

### Rank 1: PixTransform with a real forward operator (m-S1-09)
- Repo prs-eth/PixTransform (ICCV 2019, still the reference in 2026 guided-SR work). About 300 lines torch, minutes on CPU.
- Guide = [topo_flat, tfp, shift, KPFM potential, x, y] at 156 nm/px, source = 22x40 PL. Loss = MSE between (prediction blurred with a Gaussian PSF of sigma about 250-300 nm, then block-averaged to 500 nm) and the measured PL. Hold out x-blocks as in the baseline, fit only on training blocks.
- Expected: blocked R2 from 0.261 to about 0.35-0.5. Reason: the nonlinear map is trained against the real 880 PL values through the blur, not against interpolated pseudo-targets.

### Rank 2: misalignment-aware confidence weighting (m-S1-11, arXiv:2609.01060)
- Register first: `skimage.registration.phase_cross_correlation` on raw PL vs KPFM height (after the helper's flip and 95-degree rotation), then a TV-L1 flow (`optical_flow_tvl1`) for the residual warp. Per-pixel confidence = local NCC between the warped guide and PL. Use it as sample weights in both ridge and PixTransform. About 100 lines.
- Expected: fixes the always-negative block 0 by downweighting misregistered pixels.

### Rank 3: ensemble uncertainty (m-S1-10, Elevate idea, arXiv:2609.11886)
- 10 PixTransform members with different seeds and registration shifts sampled within +-1 PL pixel. Std across members = uncertainty map, then conformalise on the held-out block (m-S1-02 recipe). Delivers the "uncertainty estimates" the task asks for.
- Alternative calibrated route: RP Flow / GP on guide features (m-S1-06) if time remains.

---

## 2.5 Fast TEM Sim (surrogate; code missing on the mini)

Baseline: 0.000 on 1 of 17 specimens (mesoscale image = 0 by definition). Score = FRC resolution gain (particles, crystals) or power-spectrum gain (amorphous) x seam factor 1 / (1 + max(0, S - 3) / 3).
No 2025-2026 paper builds a neural surrogate of HRTEM multislice (searched arXiv and web). The closest are STEMDiff (label map to STEM image, DOI 10.1002/advs.202508266) and the CTF framework of arXiv:2512.09067.

### Rank 1: physics-first surrogate, then learned residual (m-S1-16)
- abTEM (`uv pip install abtem`, dry-run OK, 24 packages, check disk). From `hd.patch_input` use the exit wave, thickness and class maps. For each crystalline class, place the known lattice (orientation from the description), compute the projected potential, multiply into the mesoscale exit wave as a phase grating (single slice, no multislice), apply the given optics CTF (defocus, Cs, aperture, partial coherence envelopes), take |psi|^2. About 150 lines.
- Seams: compute 256 patches with 32 px overlap, blend with a Hann window (overlap-add). This keeps S at or below 3, so the seam factor stays 1.
- Expected: any correct lattice fringe content passed through the true CTF raises FRC resolution above the mesoscale image, so the score goes from 0 to clearly positive on crystals and particles. Amorphous film: add a random-phase potential with the right power spectrum (white phase noise filtered by the CTF), which targets the power-spectrum gain directly.

### Rank 2: residual U-Net with frequency-aware loss (m-S1-15 idea)
- Train on downloaded NOMAD patches (start with 3-4 specimen types x 200 patches, check size first: one patch is 3 MB, so 1000 patches is 3 GB, near the disk limit). Input = Rank-1 physics image + mesoscale inputs, target = multislice. Loss = L1 + FFT-amplitude L1 (or wavelet high-band L1, the STEMDiff fix for high-frequency bias). An MSE-only net will blur and score near 0 on FRC.
- 2-3 h MPS. Expected: improves contrast fidelity over Rank 1 on the trained specimen types.

### Rank 3: second track enhance(image, meta)
- Same residual U-Net applied to the 530 000x meso image upsampled to the target grid, conditioned on the optics (CTF as an input channel). Cheaper than track 1 because it needs no structure parsing.

Before any of this: re-sync `MLM3_Challenges/tem_hrtem_surrogate` and `mlm3/hrtem_desc` to the mini and post the NOMAD download size in NOTES.md.

---

## Sources (all checked to exist during this scout)
arXiv: 2507.14760, 2609.10638, 2008.13751, 2305.08995, 2603.04431, 2609.06135, 2605.28625, 1701.07569, 1505.00370, 2611.06912, 2611.16118, 1904.01501, 2609.11886, 2609.01060, 2310.16102, 2610.27464, 2512.09067, 2603.14850, 2602.04051, 1808.06736, 2606.24516.
DOI: 10.1002/smtd.202501080, 10.1126/sciadv.aed0583, 10.1002/advs.202508266, 10.1038/s41524-026-02179-7.
Repos: github.com/cassandra-t-ye/QUTCC-UQ, github.com/deepinv/deepinv, github.com/prs-eth/PixTransform, github.com/PEESEgroup/EMSeek, github.com/abTEM/abTEM, github.com/flatironinstitute/finufft, github.com/dynamicslab/pysensors, github.com/pycroscopy/atomai.
