# Task 1.13 Plan — Force Spectroscopy Map Segmentation & Material Counting

Written **before** any segmentation, clustering, feature extraction, or error calculation on any map.

## 1. Goal & Scope
Given a 2D map of AFM force–distance (or force–time) curves, segment the map into mechanically distinct spatial regions and estimate **how many different materials** appear, with an uncertainty range and a "not sure" option when evidence is ambiguous.

**Physical caveat (explicit everywhere):** Force curves separate **mechanically different regions** (adhesion, stiffness/modulus, work, dissipation, curve shape, ringing), **not chemical identity**. Two chemically distinct polymers with similar mechanics can merge into one mechanical region, while one polymer with rough topography, crystallinity, thickness changes, or edge/slope artifacts can split into apparent sub-regions.

## 2. Dataset & Truth Table (Source, Certainty, Licence, Split)

| Map ID | Dataset & Source | Grid & Curves | Licence / Sharing Rule | Recipe / Known Structure | Expected `k` | Certainty | Role / Split |
|---|---|---|---|---|---|---|---|
| `SBS-PS` | Nanosurf WaveMode NMA (`SBS-PS_example_data.nhf` in `nanosurf==2.0.7`) | 100×100, 150 pts, Forward + Backward, Topo | Shipped package example (figures OK) | SBS triblock + PS polymer blend | **2** | Medium-High (two-polymer blend; SBS itself has PB/PS blocks; domain edges exist) | **DEV** (previously explored in old 1.13 & 1.14; all 100 rows used) |
| `FV_FigS5_m01` | Bruker FV AFM-IR, Zenodo 15326266 (`FigS5 PS-LDPE ... setpt=-0.1nm.0_00031.spm`) | 128×128, 256+256 pts, Height | CC BY-NC-ND 4.0 (numbers & citation only; NO pictures/data shared) | PS-LDPE polymer blend (truncated approach on ~28% curves) | **2** | High (classic stiff PS / soft LDPE contrast) | **DEV** |
| `FV_FigS5_p01` | Same (`FigS5 PS-LDPE ... setpt=+0.1nm.0_00032.spm`) | 128×128, 256+256 pts, Height | CC BY-NC-ND 4.0 (numbers only) | Same area as `FV_FigS5_m01` (+0.1 nm setpoint; not independent) | **2** | High | **DEV** (paired setpoint consistency) |
| `FV_Fig2_1730` | Same (`Fig2 PS-b-PMMA ... 1730cm ...0_00096.spm`) | 256×256, 64+64 pts, Height | CC BY-NC-ND 4.0 (numbers only) | PS-b-PMMA block copolymer, 500 nm scan | **2** | Medium (both glassy polymers; mixed boundary pixels possible) | **DEV** |
| `FV_Fig2_1492` | Same (`Fig2 PS-b-PMMA ... 1492cm ...0_00097.spm`) | 256×256, 64+64 pts, Height | CC BY-NC-ND 4.0 (numbers only) | Same area as `FV_Fig2_1730` (repeat scan at 1492 cm⁻¹) | **2** | Medium | **DEV** (paired repeat scan) |
| `FV_ZeroScan` | Same (`Fig1 dPS-b-PMMA ... PMMA zeroscan.0_00024.spm`) | 32×64, 512+512 pts, scan = 0 nm | CC BY-NC-ND 4.0 (numbers only) | Single fixed spot on PMMA (zero scan) | **1** | **High** (strong real negative control) | **FINAL** (locked) |
| `FV_Fig4_1493` | Same (`Fig4 PS-LDPE ... 1493cm ...0_00014.spm`) | 256×256, 512+512 pts, Height | CC BY-NC-ND 4.0 (numbers only) | PS-LDPE blend, 3 µm scan | **2** | **High** (independent area & probe) | **FINAL** (locked) |
| `FV_Fig4_1472` | Same (`Fig4 PS-LDPE ... 1472cm ...0_00015.spm`) | 256×256, 512+512 pts, Height | CC BY-NC-ND 4.0 (numbers only) | Same area as `FV_Fig4_1493` (repeat scan at 1472 cm⁻¹) | **2** | **High** (paired with 1493) | **FINAL** (locked) |
| `FV_Fig1_dPS` | Same (`Fig1 dPS-b-PMMA ... 1730cm.0_00030.spm`) | 256×256, 512+512 pts, Height | CC BY-NC-ND 4.0 (numbers only) | dPS-b-PMMA block copolymer, 400 nm scan | **2** | Medium (block copolymer; mixed pixels or weak contrast possible) | **FINAL** (locked) |
| `FV_Fig5_dPS` | Same (`Fig5 dPS-b-PMMA ... 1730cm-1 ...0_00029.spm`) | 256×256, 256+256 pts, Height | CC BY-NC-ND 4.0 (numbers only) | dPS-b-PMMA block copolymer, 400 nm scan (second area) | **2** | Medium | **FINAL** (locked) |
| `PF_S0, S2, S5, S10` | Bruker PeakForce, 4TU `9d5817d4` (`cache/*.npz` + `.spm` Height) | 128×128 (subsampled 4× from 512×512), 255 pts, `F` + adjacent `Nb` | CC BY-NC-SA 4.0 (figures OK with credit) | Polymer film surface with 0, 2, 5, 10% BYK 3535 | Uncertain (`S0`: ~1; `S2..S10`: 1–2+) | **Low** (additive distribution & surface artifacts unknown) | **DEV** (consistency tests only, NOT ground truth) |
| `PF_X0, X1, X2, X5, X10` | Same (cross-sections) | 128×128, 255 pts, `F` + `Nb` + Height | CC BY-NC-SA 4.0 (figures OK with credit) | Film cross-section with 0–10% BYK 3535 (may include resin/substrate/void) | Uncertain (expect ≥2) | **Low** (unknown resin/substrate/edge parts) | **DEV** (consistency tests only, NOT ground truth) |
| `PF_S15, X15, X1b` | Same (unused probe L1; B333 additive L2) | 128×128, 255 pts, `F` + `Nb` + Height | CC BY-NC-SA 4.0 (figures OK with credit) | 15% BYK 3535 surface/cross-section + 1% B333 cross-section | Uncertain (`S15`: 1–2+; `X15, X1b`: ≥2) | **Low** | **FINAL** (locked consistency tests) |
| `SIM_DEV_*` (12 maps) | Physics-based synthetic force-curve maps (seeds 100–111) | 80×80, 150 pts, Forward + shifted Backward + Topo | Self-generated (figures OK) | Known `k ∈ {1, 2, 3, 4}`: flat 1-mat, slope-artifact 1-mat, row-drift 1-mat, 2-mat clean+edge, 2-mat low-SNR, 3-mat, 4-mat, minority 1.5%, minority 3.5%, 3-mat w/ 3% minority, 2-mat imbalanced 85/15, shuffled 2-mat | Exact `k_true` (1, 1, 1, 2, 2, 3, 4, 2, 2, 3, 2, shuffled) | **Exact (simulation)** | **DEV** |
| `SIM_FINAL_*` (12 maps) | Physics-based synthetic force-curve maps (seeds 200–211, fresh geometries) | 80×80, 150 pts, Forward + shifted Backward + Topo | Self-generated (figures OK) | Same 12 stress scenarios with independent seeds, domain layouts, contrasts, and noise realizations | Exact `k_true` | **Exact (simulation)** | **FINAL** (locked) |

**Locking rule:** No code will read any `FINAL` real map (`FV_ZeroScan`, `FV_Fig4_1493`, `FV_Fig4_1472`, `FV_Fig1_dPS`, `FV_Fig5_dPS`, `PF_S15`, `PF_X15`, `PF_X1b`) or generate/score `SIM_FINAL_*` until development is complete, parameters are frozen, and SHA-256 hashes of all pipeline scripts are recorded in `frozen_hashes.txt`. Final maps will be scored **once** with the frozen code.

## 3. Hypotheses
- **H1 (Single-material controls):** Standard clustering metrics (`silhouette`, `GMM BIC`) fail on 1-material maps (`silhouette` cannot output 1; `BIC` over-splits non-Gaussian noise, topography slope, and scan drift). Requiring cross-pass repeatability + sharp mechanical separation over repeat noise + non-slope/non-drift verification will correctly output `k = 1` on `FV_ZeroScan` and all simulated 1-material controls (including strong slope and drift).
- **H2 (Edge/slope artifacts):** Uncorrected topography slopes and domain-boundary mixed pixels create false extra clusters (e.g., `k = 3` or `4` on 2-material blends). Slope residualization + checking interior bulk fraction and boundary-rim geometry removes false edge clusters while preserving genuine 1–5% minority islands.
- **H3 (Alignment & edge-preserving smoothing):** Aligning Forward/Backward passes (2D integer shift via cross-correlation) and applying edge-preserving spatial smoothing (bilateral filter) improves segmentation repeatability (aligned ARI) on real maps and ARI/IoU on noisy simulated maps, while collapsing on shuffled-pixel controls (proving the gain comes from real spatial structure).
- **H4 (Material count accuracy across 2–4 materials & minority phases):** Our Verified Physical Regions (`VPR`) rule will outperform GMM BIC, Gap statistic, Silhouette, and the old 4-cluster baseline on exact material-count accuracy and within-range coverage across simulated 1–4 material maps and real known-recipe blends, while outputting honest `"not sure"` ranges when contrast is weak or ambiguous.

## 4. Pipeline Design (Fixed Architecture Before Tuning)
1. **Per-curve preprocessing & artifact handling:**
   - Remove per-curve far-from-surface baseline offset and linear baseline tilt (handles thermal deflection drift without erasing real spatial layers).
   - Flag bad/corrupted/non-contact curves (NaN/truncated curves, extreme baseline noise, failed contact trigger, extreme outlier features > 6 MAD) and impute/exclude from fitting (never let bad curves become a fake material!).
   - Extract physical + shape features per curve:
     * `adhesion` (pull-off minimum depth, nN)
     * `stiffness` (contact slope dF/dz or dF/d_drive in linear contact window, N/m)
     * `modulus_proxy` (DMT-like `(F + adh)^(2/3)` vs indentation slope proxy, robust to missing calibration)
     * `adh_work` (area of negative adhesive well over retract separation, aJ or relative units)
     * `dissipation` (hysteresis loop area between approach and retract, when both halves exist; else retract energy proxy)
     * `ringing` (high-frequency RMS energy on the far baseline / post-pull-off segment)
     * `pca_1..pca_4` (top 4 curve-shape principal components on baseline-corrected, amplitude-normalized or raw curves after bad-curve masking)
   - Flag/correct topography slope effect: compute local topographic gradient `|∇z|` from Height/Topography; compute robust linear regression of each feature against `|∇z|` (and `z` detrended locally) to measure slope sensitivity, and retain a slope-residualized feature set alongside raw features for artifact testing.
   - Measure slow row-drift diagnostic (correlation of features with scan-line index).
2. **Edge-preserving spatial smoothing:**
   - Bilateral filter on the 2D feature grid (spatial sigma ~1.2–1.5 px, range sigma scaled to feature noise/spread) so bulk domains denoise without blurring domain edges. Verify against unsmoothed and shuffled controls.
3. **Pass alignment & independent repeat passes:**
   - NHF (`SBS-PS`): Forward vs Backward passes, aligned via 2D cross-correlation over normalized adhesion+stiffness maps.
   - Bruker PeakForce (`PF_*`): `F` vs adjacent pixel `Nb` (aligned if needed) + even/odd row check.
   - Bruker Force Volume (`FV_*`): Even rows vs Odd rows (independent curves 1 row apart) + cross-scan repeat pairs where available.
   - Simulated maps: Forward vs shifted Backward passes.
4. **Number-of-materials rules compared:**
   - `Otsu-adhesion` (baseline, always `k = 2`)
   - `Old-1.13-k4` (baseline: 5 raw features from `t113_segment.py`, K-means `k = 4`)
   - `KMeans-Silhouette` (argmax silhouette over `k = 2..6`)
   - `GMM-BIC` (argmin BIC over `k = 1..6`, full covariance with small reg)
   - `Gap-Statistic` (Tibshirani 1-SE rule over `k = 1..6`)
   - `Resample-Stability` (max block-resampling ARI over `k = 2..6`)
   - `Pass-Agreement` (max aligned Pass A vs Pass B ARI over `k = 2..6`)
   - **`VPR` (Our Verified Physical Regions rule, `k ∈ {1..6}` + range `[k_low, k_high]` + `confident` / `not sure`)**:
     * Evaluates candidate clusterings `k = 1..6` (GMM on standardized, edge-preserving smoothed features, using a balanced feature set).
     * Tests `k = 1` vs `k >= 2` explicitly: rejects `k >= 2` if spatial coherence <= shuffled control, or aligned pass agreement is weak, or mechanical separation relative to within-cluster/repeat spread fails, or the split is purely a smooth unimodal row-drift ramp or pure topography-slope effect.
     * For each candidate `k >= 2`, matches Pass A and aligned Pass B clusters and evaluates four gates per cluster:
       1. *Repeatability gate*: per-cluster Pass A/B Dice overlap & overall aligned pass ARI.
       2. *Connected-region gate*: connected component size >= min pixels and area >= min fraction (tuned to detect 1–5% minority islands while rejecting isolated specks), spatial neighbor agreement significantly above shuffled chance.
       3. *Edge/rim gate*: bulk interior fraction after 1-pixel morphological erosion and non-interface geometry (rejects thin boundary rims sitting between two other clusters).
       4. *Slope/drift gate*: cluster is not explained by topographic slope `|∇z|` alone and not a smooth unimodal row-index ramp.
     * Artifact clusters (failing gate 3 or 4 while >=2 bulk clusters pass) are merged into their nearest verified bulk cluster in feature/spatial neighborhood, yielding the clean verified count and region map.
     * Uncertainty range `[k_low, k_high]` computed by sweeping gate stringency (strict / nominal / lenient) + spatial block resampling. If `k_low < k_high` or confidence score is marginal, output status `"not sure"` with `[k_low, k_high]`.
5. **Boundary uncertainty map:**
   - Per-pixel uncertainty combining: (a) GMM posterior entropy `H(p) / log(k)`, (b) Pass A vs aligned Pass B label disagreement indicator, and (c) local 3×3 neighborhood label disagreement.

## 5. Pass / Fail Criteria (Fixed Before Any Results)

### Primary Criteria (scored ONCE on `FINAL` locked maps)
1. **Negative controls (`k_true = 1`):**
   - **PASS** if `VPR` predicts `k = 1` on `FV_ZeroScan` (real single-spot control) AND on **all 3/3** simulated `FINAL` 1-material controls (flat, steep-topography slope artifact, strong row drift).
2. **Known multi-material simulated maps (`SIM_FINAL`, `k_true ∈ {2, 3, 4}`, 8 maps incl. minority 1.5–3.5%):**
   - **PASS** if `VPR` gets exact `k_true` on **≥ 6/8** maps, `k_true ∈ [k_low, k_high]` on **≥ 7/8** maps, and median segmentation **ARI ≥ 0.75** (excluding shuffled control), beating `GMM-BIC`, `KMeans-Silhouette`, and `Old-1.13-k4` on count accuracy.
3. **Real known-recipe `FINAL` maps (`FV_Fig4_1493`, `FV_Fig4_1472`, `FV_Fig1_dPS`, `FV_Fig5_dPS`):**
   - **PASS** if `VPR` predicts `k = 2` (or `2 ∈ [k_low, k_high]`) on **both** high-certainty PS-LDPE scans (`FV_Fig4_1493`, `FV_Fig4_1472`), and either `k = 2` or honest `"not sure"` containing `2` (or explains any physical 1-phase/3-phase discrepancy transparently) on the medium-certainty block copolymers (`FV_Fig1_dPS`, `FV_Fig5_dPS`).
4. **Shuffled-pixel control (`FINAL`):**
   - **PASS** if shuffling destroys spatial connectedness so `VPR` flags the map as spatially incoherent (`k_verified = 1` / `"spatially incoherent"`), and bilateral smoothing reduces rather than increases pass agreement on the shuffled map.
5. **Consistency on locked Bruker PeakForce (`PF_S15`, `PF_X15`, `PF_X1b`):**
   - Descriptive consistency test (not ground truth): report `k_est [k_low, k_high]`, aligned `F`/`Nb` repeatability ARI, and cross-section (`X15`, `X1b`) detecting ≥ 2 distinct regions when multiple zones/edges are present.

### Secondary Criteria (DEV & Diagnostics)
- On `SBS-PS` (DEV): aligned Forward/Backward repeatability ARI improves substantially over the old unaligned 4-cluster baseline (`0.397`), and `VPR` predicts `k = 2` (with any 3rd/4th edge-slope clusters flagged as artifacts).
- Runtime: `segment.py` runs in under ~30 seconds per map with ≤ 3 threads and < 4 GB RAM.

## 6. Execution Steps
1. Write `PLAN.md` and `STATE.md`.
2. Build `data_io.py` (unified readers for NHF, Bruker PeakForce `.npz`/`.pfc`+`.spm`, Bruker Force Volume `.spm`, and simulated `.npz`) + `sim_data.py` (realistic physics-based force-curve map simulator).
3. Build `features.py` (curve preprocessing, bad-curve flagging, physical + PCA + ringing features, slope & drift diagnostics, edge-preserving bilateral smoothing, pass alignment).
4. Build `methods.py` (baselines: Otsu, Old-1.13-k4, KMeans-Silhouette, GMM-BIC, Gap, Resample-Stability, Pass-Agreement + our `VPR` rule + boundary uncertainty).
5. Run development experiments on `DEV` real maps + `SIM_DEV` maps; inspect misses, tune `VPR` gates ONLY on `DEV`; update `STATE.md`.
6. Freeze code (`sha256sum` -> `frozen_hashes.txt`), run `eval_final.py` **once** on `FINAL` real maps + `SIM_FINAL` maps, save all outputs to JSON/CSV.
7. Build clean standalone CLI `segment.py`, verify on one file of each format, generate 1–2 publication-grade figures (SBS-PS, Bruker PeakForce CC BY-NC-SA with credit, and/or simulated data ONLY — zero Zenodo CC BY-NC-ND pixels/plots!), and write `REPORT.md` + final `STATE.md`.
