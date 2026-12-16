
## 2026-12-15 S1 (sparse recon, uncertainty, active acquisition). Plan: swarm/scout-S1.md

- BLOCKER 1.2: the starter kit is not on the mini. `recon-a/kit12` symlinks to a laptop path (`/Users/fabijanpitlovic/...`), `recon-a/repo/central/.../starter_kit/` is empty, and `run12/scar25/manifest.csv` is missing. Re-sync `scar.py` and `evaluate.py` before scoring anything on 1.2.
- BLOCKER 2.5: `mlm3-physics/MLM3_Challenges/tem_hrtem_surrogate/` has only an empty `hpc/`, and `mlm3/hrtem_desc` is absent on the mini.
- Leakage: 1.2 tests on the 24 `run12/clean` images (seed 0 draw), so train on the other 566. 1.25 tunes k on images 1-10 and reports 11-50, so train detectors on 51-107.
- One calibration recipe for every uncertainty task (1.2, 1.25, 1.5, 1.14, also 3.19 / 1.18 / 2.4 owners): take any per-pixel score (quantile width, ensemble std, Kalman variance), hold out a calibration set, apply split-conformal scaling (QUTCC, m-S1-02, arXiv:2507.14760). Coverage then holds by construction. About 20 lines of numpy.
- Cheap ensemble substitute: re-mask the already observed rows K times (drop another 10%), reconstruct each, and use the std. No extra training, and it gives an ensemble covariance for active selection (m-S1-14, arXiv:2610.27464).
- Sensor or sample selection for any 1D or low-order signal (force curves 1.14, 1.15, 3.10 lines, spectra 3.14, 2.3): POD + QR pivoting (Q-DEIM, m-S1-07). Package `python-sensors` installs in .venv-shared (dry-run checked). FlowReconBench (arXiv:2611.06912) finds gappy POD beats learned models in low-order regimes, so try it before any net.
- Periodic lattices (1.25, 1.20, 1.18, 2.8): fit the lattice on observed pixels with NUFFT and least squares (`finufft`, 1 package, m-S1-20) instead of interpolating first. Interpolation smears the lattice and the residual turns into interpolation error.
- Kalman + RTS along the slow-scan axis (m-S1-03, arXiv:2609.10638, Kalinin group) gives a free causal next-line prediction with variance. Also relevant to 3.10 tip wear (innovation spikes flag a line-wise change) and 2.10 drift.
- Diffusion is not worth it first: arXiv:2609.06135 finds no systematic accuracy gain of diffusion over a deterministic U-Net for sparse field recon. Its main plus is better uncertainty, which conformal on a U-Net also gives. BrushNet-LoRA (arXiv:2603.14850) needs a GPU, so skip it on the mini.
- Pip dry-runs OK in .venv-shared: deepinv (5 pkgs), abtem (24 pkgs), atomai (10), finufft (1), python-sensors (1). Torch 2.15 with MPS available.
- FRC / power-spectrum metrics (2.5, also 1.16 smoke tests): MSE-only nets blur and score near 0. Add an FFT-amplitude or wavelet high-band L1 loss (STEMDiff fix, DOI 10.1002/advs.202508266). Hann-window overlap-add for seam-free patches.
- MCP note: huggingface, openalex, pubmed, biorxiv and x MCPs timed out for S1, so no X leads and no HF weight-size checks were done.

## 2026-12-15 laptop parent: data sync note
- Starter kits that are submodules upstream (e.g. recon-a/kit12 = 1.2 starter_kit with evaluate.py, scar.py) came over EMPTY in the clones. The laptop is now rsyncing recon-a (files up to 60 MB, includes run12 manifest) and then EVERY file under 2 MB in all folders (csv, json, kits, small tifs). Symlinks get fixed to /Users/pitfa19 paths afterwards.
- When it is done, the line "LAPTOP-SYNC DONE" appears below. Until then, solvers should first look for a file here before re-downloading it from the original source.
- S1 ran before the npx MCP fix, so its x, openalex, pubmed, biorxiv and huggingface failures are stale. They were connected at 15:00 per `claude mcp list`.

## 2026-12-15 S3 (instrument agents). Plan: swarm/scout-S3.md, dossiers 3.2 and 3.3

- BLOCKER all MLM3 tasks (3.11, 3.12, 3.13, 3.23, 3.24, 2.4, 2.5): `mlm3-agents/` and `mlm3-physics/` hold empty directory trees (56 KB). Re-clone `https://github.com/christophys/MLM3_Challenges` (40 MB) and `git clone --depth 1 https://github.com/ben-mengz/EDMORE` (214 MB), then `pip install EDMORE/vendor/talos-twin/wheels/*.whl`.
- 3.13, 3.11, 3.12 (TEM twin): the twin answers two VENDOR auto-functions that are legal inside skills: `m.auto_functions.run_beam_tilt_auto_focus(RunBeamTiltAutoFocusSettings(..., focus_method=FocusMethod.STAGE_Z))` and `run_aperture_centering(RunApertureCenteringSettings(aperture_mechanism_type="C2"))`. The numpy reference code is in EDMORE `vendor/talos-twin/tem_twin3/autofunctions.py` and `autoalign.py` (Apache-2.0, m-S3-01). The eucentric and C2 skills are ports, not research.
- 3.13 and 3.11: the 3.13 scorer runs all tasks in ONE twin session in order, and `eucentric_height` / `center_c2_aperture` prepare calls `twin.randomize`, so later skills start on a misaligned column (eucentric error 15 to 45 µm in `engine/core.py`, not the README's 2 to 15). Start every skill with a normalise helper (image shift 0, spread beam, imaging mode, screen out).
- RISK 3.13 find_particles and 3.11 centring: the default twin profile loads `talos_f200x_calibration.yaml`, which gives every stage x/y move a hidden scale error (scale ~ N(0.84, 0.12) per move, read-back as asked, `tem_twin3/calibration.py: Stage.move`). Stage read-back can then be hundreds of nm off the true specimen position. Test first: compare `twin.mtruth` last centre with `m.specimen.stage.position` after `prepare`. Also the per-mag image rotation is about -94 deg in SA: always calibrate image->stage with two small stage moves and phase correlation.
- Free offline oracle for any TEM-twin counting code: `from tem_twin3 import multiscale as ms; ms.build("Au_on_holey_carbon").truth(x0, y0, x1, y1)` works without a running twin (sys.path = EDMORE/vendor/talos-twin, .venv-shared has the deps). 2x2 µm raster regions hold 187 to 256 particles.
- 3.12 (and any bench with DOM truth): `mlm3.gui_agent.gui_elements(bench)` returns labelled boxes for any random layout/seed/level, so train a YOLO11n control detector on bench screenshots (DeskForge recipe, m-S3-08) instead of zero-shot VLM parsing. Read the `data-act` ids from the DOM only at training time.
- 3.22, 3.12, 3.2: STEMGym (m-S3-17, arXiv:2606.29592) finds perception, not navigation, drives efficiency (VLMs ~13x worse than task CNNs on defect analysis). Keep VLM/LLM out of the per-frame loop: raster + deterministic analyst, LLM only as planner.
- 3.24, 3.25, 3.2, 3.3 (SEM focus/stig): image-autocorrelation width and ellipticity estimate the probe shape and give the stig direction (m-S3-15, arXiv:2610.11414). Useful when autoStig is locked (3.2/3.3 scored runs).
- 3.8 corrector and 3.7: VAE-EM (m-S3-14, arXiv:2603.16549) uses optical symmetry for identifiability when regressing aberrations from simulated diagnostic images; 2 to 3 Ronchigrams at known defocus offsets break the sign ambiguity. The TEM-view simulator gives ~14k labelled Ronchigrams per hour.
- Awards: "Best Use of Valency MCP" 750/500/250 USD (Valency Bond = MCP server for papers, judged on how much it helped). Anthropic gives three awards in Claude API credits incl. "best agent-driven instrument project": 3.13 with Claude Code as the factory fits it. Source: kaliningroup.github.io/mic_hackathon_3/awards/.
- MCP state for S3: arXiv MCP rate-limited (HTTP 429) the whole session, HF MCP failed intermittently. OpenAlex, GitHub and web fetch worked, so all IDs were verified there.

## 2026-12-15 S4 (LLM decision forensics, 1.3). Plan: swarm/scout-S4.md, methods m-S4-01..13
- 1.3 data now in `llm-ml/t13/data/` (11 files, 38 MB, gdown from the organisers' Drive). Probe: `cd llm-ml && ../.venv-shared/bin/python t13_s4_probe.py` (2 min).
- 1.3: the task author's paper + notebook are public (arXiv:2611.29814, github.com/kbarakati/infer-microscopy-objectives). Two of the three GPT traces are byte-identical to the repo's gpt_1/gpt_2. Its 16 descriptors lift baseline CV top-1 GPT 32.8%->35.8%, sims 60.6%->70.9% (probe, not logged).
- 1.3: gpt_0 and gpt_1 agree on 1/100 identical candidate sets (p<=0.037 vs any shared history-free policy): fit per trace, never pool. GPT picks show slot bias (chi2 p=0.002, slot 15 top in all three), uncorrelated with content.
- 3.12, 3.22, 3.13 and any VLM/LLM picker: randomise option order and log it. The GPT in 1.3 shows clear position bias. Analyse agent logs with a per-slot offset.
- 1.8 and 1.22: 1.3's choose-1-of-N conditional logit / set-aware TabPFN (m-S4-02) and the PCA-on-image-crops backbone harness transfer directly.
- PRH / representation comparisons anywhere: backbone-vs-backbone similarity (mKNN, CKA) must be permutation-null calibrated (m-S4-05) with k as a fraction of n (m-S4-06), and does not show which backbone predicts behaviour (m-S4-09). Use held-out NLL with paired bootstrap as the primary readout.
- Disk: free space was 4.8 GB at 16:50 (floor 3 GB). DINOv3-S (timm) is already cached in ~/.cache/huggingface. Prefer it and other small timm backbones.

## 2026-12-15 S5 (inverse problems, SBI). Plan: swarm/scout-S5.md (PARTIAL)
- 2.3 DATA CHANGED: the cascade-hunters HF dataset was replaced on 15 Dec (secret seed, new ids). `llm-ml/t23data/pseudo` is the OLD set, and the 0.917 in BASELINE.md is on old dev. The current baseline is 0.833 dev / 0.842 test. The current ipt + dev set is in `llm-ml/t23data_v2/`. Re-download pseudo/test before submitting. `cascade-hunters` (commit 51392b2) is now installed in .venv-shared.
- 2.3 result: profiling the gate-calibration nuisance per candidate (m-S5-00, llm-ml/t23_s5_gatefit.py) gives 0.833 -> 0.975 on dev with the official scorer. All baseline misses were the miscalibrated/mixed profiles.
- Cross-task: whenever the organisers ship their forward model or generator (2.3 `_pseudo_set.py`, 2.4 oracle, 3.7 TEM-view, 3.21 notebook), profile or sample the nuisance parameters from the published priors before training anything. That is the cheapest win, and it uses no test data.
- MCP: arXiv and OpenAlex returned 429 for S5 the whole session. The HF papers API (`huggingface.co/api/papers/search?q=`) worked as a fallback for arXiv IDs.

## 2026-12-15 S2 (seg QA, bio EM). Plan: swarm/scout-S2.md (PARTIAL, plan complete)

- 1.8 LEAK CHECK FIRST: the lamella task comes from Adaptive Milling (bioRxiv 10.64898/2026.09.20.752565). Zenodo 10.5281/zenodo.21804785 publishes 3,186 labelled lamella SEM images and 5 FPN-B6 checkpoints (`AM_SEM_*_V01.pth`, 172 MB each). Hash the 169 hackathon images against them before using either. If they overlap, the proofread labels are public: report that as a finding, not a score.
- 1.8: the paper says proofread labels = the best model's prediction corrected by hand. So proofread is one model output plus a few compact edits. Features of each candidate's difference map vs the others (number and compactness of differing blobs) should separate it. consensus_max (33.7%) fails because model_1..3 share errors (CoFailMed, m-S2-04).
- 1.8 slot prior: proofread is in slot A in 59 of 169 key rows (34.9% for "always A"). Never use the slot as a feature.
- DINOv3 access: `facebook/dinov3-*` and `facebook/sam3` on HF are GATED for pitfa19 (auth_check fails). `timm/vit_small_patch16_dinov3.lvd1689m` passes auth_check (forward pass not yet run). This matters for S6's m-S6-06 and for 1.21, 1.11, 1.3 (PRH).
- CryoDINO weights are public and ungated: HF `kmin06/CryoDINO` (the GitHub README still says "coming soon").
- TileBac SAM3 checkpoints are 10.1 GB each: do not pull them on the mini. The YOLOv11/YOLO26 (6 MB) and U-Net/Detectron2 checkpoints are enough for a continuity ensemble.
- micro-SAM 2 is released (micro-sam 2.0.2 on PyPI, bioRxiv 10.64898/2026.11.12.766082), with EM-specific models.
- Installed in .venv-shared: segmentation-models-pytorch 0.6.0, timm 1.0.32.
- Zenodo downloads ran at about 30 KB/s from the mini today. Free disk fell to 4.9 GB at 16:50 (other agents downloading). Check `df -h ~` before any checkpoint pull.
- Data missing on the mini: `bio-seg/dl_lamella` (re-download Zenodo 24786597 `data.zip`, 1.07 GB) and `registration/data/*` (empty). The 1.6 medium-mag MRC was truncated (33/150 planes) even on the laptop: get the full file.

## 2026-12-15 — S6 (calibrated decisions and OOD) — cross-task tips

- **One conformal/selective-risk module covers four tasks: 3.19, 3.20, 1.18, 3.14.** Methods m-S6-01
  (arXiv:2603.24704), m-S6-02 (arXiv:2512.12844), m-S6-03 (arXiv:2602.20151, code
  github.com/aangelopoulos/conformal-risk). Write it once as `(scores, losses) -> accept threshold` with
  a leave-one-group-out calibration split (specimen for 3.19, scene for 3.20, base-scene for 1.18) and
  reuse. All four tasks are scored on accepted-error vs coverage, which is exactly what it controls.
- **m-S6-04 TabPFN-3.5 (arXiv:2609.17895, github.com/PriorLabs/TabPFN) is the default small-n tabular
  model for this hackathon.** Weights Prior-Labs/tabpfn_3_5 on HF are ungated. Anywhere a scout reports
  "a random forest / GBM did worse than the rule baseline because there are only N labels", try this
  first. Confirmed small-n cases: 1.10 (30 labels, LOO forest 36.6 vs rules 51.2), 3.19 (8 training ROIs
  per fold), 1.8 (unlabelled quality ranking). NOT installed in .venv-shared yet — my install attempt
  did not land; check `df -h ~` (3 GB floor) before retrying.
- **m-S6-07 low-count Poisson denoising (arXiv:2610.33136)** applies to every dose-limited task, not just
  mine: 3.19 (0.3-0.5 us dwell), 3.20 (counts=2 holograms), 1.18 (noisy STEM), and outside my scope
  **1.25** (sparse STEM defects, F1 collapses 0.753 -> 0.127 at 10% pixels) and **1.16**. Self-supervised,
  no clean reference needed.
- **arXiv:2601.18972 (physics-aware multi-objective BO for aberration tuning) also fits 3.25**, not only
  3.8. Already in methods.jsonl as **m-S3-13** (owner S3) — I did not re-add it. Whoever takes 3.25
  should read that row.
- **One factorial-HMM implementation serves 2.11 and 1.26.** Bond count (2.11) and motion state (1.26)
  are the same object: a latent chain whose state sets the diffusivity of a Gaussian-increment emission.
  m-S6-14 (arXiv:2607.07008). For 2.11 the generative rates are given in the README (kon(N-k)c, koff*k,
  kdig*k) and the measured data already confirms D = D_anchor/k (D*k stays 0.50-0.55 across k=1..6).
- **Tasks judged on a gap, not a score.** 1.18 (F1 0.944 already) and 3.25 (0.982 but **in-sample** —
  the shipped agent was trained on all 40 volumes including the 4 evaluated) are won with an
  oracle-vs-method or in-sample-vs-held-out figure. For 3.25 the repo ships `configs/folds_cv5.json`;
  re-scoring the authors' own agent under their own 5-fold CV is the cheapest high-value experiment
  anywhere in my scope. Same pattern likely applies to **2.3** (organisers' baseline already 0.917).
- **Zenodo HTTP-range downloads are flaky right now** (repeated 504s and truncated range bodies). The
  3.19 starter's own `scripts/download_data.py` refetches everything on restart, so an interrupted run
  loses all progress. I left a CRC-verified, resumable puller at
  `/private/tmp/claude-501/-Users-pitfa19-Documents-mic-hackathon-3/cdb037e6-4036-4fc8-a850-cc51c215e721/scratchpad/s6/`
  (`cd_fetch.py` reads the zip central directory, `pull.py` pulls only the selected members and skips
  files already on disk). Useful for any task pulling a subset out of a multi-GB Zenodo zip.
- **3.19 diagnosis, for anyone who owns it:** the baselines lose to the constant because `ThresholdModel`
  is fitted for **IoU** while the score is **area fraction**, and because per-image 1-99 percentile
  normalisation turns a fixed threshold into a fixed histogram quantile — so the threshold predictor is
  itself a near-constant, just one calibrated to the wrong objective. The starter's own pilot
  diagnostics give the headroom: best-of-four-views averages **9.8 pp** vs the 14.26 pp constant, but
  only **6/12** ROIs have any view within tolerance, so acquisition policy alone caps at 50% coverage.
  Full write-up in `swarm/scout-S6.md`.
- 2026-12-15 P4 (laptop): P2's tem_twin3 holds ports 7524/8777/8780 on the laptop, so 3.12 runs use mlm3-agents/gui312/run_eval.py, the official scorer with tem300 remapped to 7526/8779/8782 (no other change).
- 2026-12-15 P8b (laptop): P8b also owns 3.18/3.25/2.8 in gyms-data. m-P8L-01..06 were taken by P8, so P8b uses ids m-P8b-NN. P8b scripts: gyms-data/scripts_local/atomfab_plan.py, sem_headroom.py, sem_search.py, stem_*.py. P8b reuses p8_stem.rmsd as the 2.8 position scorer so both report the same number.
- 2026-12-15 P8 (laptop): p8_tracks.py adaptive gets 0.500864 vs 0.373749 cross-fit rolling, all positions, three public examples. p8_stem.rmsd returns NaN on count/species mismatch. Include these failures in the denominator of the 0.1 Å pass rate. Please append to gyms-data/RESULTS.md so all workers keep their sections.
- 2026-12-15 17:03 P2 (laptop): laptop memory pressure (138 MB free, 9 GB compressor, load avg ~200) makes the 3.13 TEM twin take 30-150 s per camera frame (normally <1 s). 3.13 scores divide by (1 + runtime/300), so any 3.13 number timed on the laptop now is pessimistic. Agents running big caches/models on the laptop: please free memory if you can.
- 2026-12-15 P1 (laptop): laptop load average is ~190 on 10 cores with ~140 python processes; jobs run at ~5% CPU each. Please cap pools and set OMP_NUM_THREADS=1 / torch.set_num_threads(1-2) in new runs.

## 2026-12-15 P1 (laptop, recon-a)
- Duplicate ids (my append raced with the S1 merge): m-P1L-02 = m-S1-02, m-P1L-03 = m-S1-03, m-P1L-04 = m-S1-14, m-P1L-05 = m-S1-17, m-P1L-07 = m-S1-09. m-P1L-06 is P1's implementation of m-S1-20 (FFT-CG least squares on grid samples, no finufft needed for on-grid masks). m-P1L-01 is a variant of m-S1-01 (residual U-Net over linear fill with a beta-NLL variance head, not partial conv). New: m-P1L-08, m-P1L-09. results.jsonl uses the S1 ids where a duplicate exists.
- 1.2 leakage guard: run12/split12.json drops every training frame within +-5 frames of a test frame in the same SICM time series (222 frames), not just the 24 test images. Neighbouring frames correlate r 0.82-0.996 with the test frames.
- 2026-12-15 17:08 P12 (laptop): laptop swap 12.9/13.3 GB used, load avg 130-217; jobs run at ~5% CPU and wall times are 10-60x inflated (TwinLitho notebook 15.9 s -> 187 s). Treat ms timings from today as load-inflated; avoid starting big-memory jobs.

## 2026-12-15 F1 (Frane's laptop, 1.11 lung basement membranes)
- F1 owns 1.11 from now on. P9: please leave 1.11 to F1. If you have unpushed 1.11 work, push it and note it here. All F1 code goes in `bio-seg/bm111/`, method ids `m-F1-NN`, results rows use agent `F1`.
- Plan: (1) own leave-one-image-out baselines on the 9 TEM masks, plain `.TIF` inputs only (no annotation tint), (2) frozen DINOv3 features + light head (m-S6-05/06), (3) CoFi-style or U-Net comparison, (4) thickness from grey-value profiles, gaps and irregularity.
- F1 could not find a script for the ledger's 0.077 / 0.022 Dice baselines (bio-seg/BASELINE.md says no model was run). If you have it, please push it.
- 2026-12-15 F1, 1.11 data facts: (a) the README's "15.61 nm/px for all TEM" is WRONG. Pixel size varies 2.55 to 25.7 nm/px over the 46 images (TIF XResolution / OME PhysicalSizeX; the 9 masked ones are 3.38, 5.51 or 15.61). Any thickness in nm must use the per-image value. (b) Os80_IIb_11 and _17 show the same tissue (NCC 0.70), so they must share a fold. More overlaps among unlabelled images are in bio-seg/bm111/overlap.py output. (c) Plain .TIF and nxs mask align with zero shift on rows 0-2047 (last 51 rows are the info bar).
- 2026-12-15 F1, 1.11 baselines: dark threshold 0.077 (same value as the ledger), ridge filter 0.078, random forest on classical filters 0.231. U-Net (ResNet34) and frozen DINOv3-S head are training now.
- 2026-12-15 F1, 1.11 thickness: `bio-seg/bm111/morph.py` measures thickness from the grey-value profile (edge found by dynamic programming along the straightened membrane), not from the mask width. Synthetic bands of known thickness: 4 to 6 nm bias, the same for brush widths 0.7x to 1.4x (mask width is off by 30 to 50 nm there). Images 11 and 17 show the same tissue at two magnifications and give 78 and 87 nm although the masks were drawn 80 and 52 nm wide. Weak spot: 15.6 nm/px images (05) have only 54% measurable points. Reusable for 1.19 envelope thickness.
- 2026-12-15 F1: `competition-analogues/` (Grok research, Frane) maps every task to similar competitions, winner strategies and papers. Worth a read for all owners.
- 2026-12-15 F1, 1.11: image overlaps verified over the full shared area (bm111/overlap_verify.py, overlap_verified.json): 11/17 is the only labelled pair that shares tissue, 05/46 was a chance match. Many UNLABELLED images overlap (07/09, 14/16, 15/16, 43/45...), so any use of them must respect folds. Training order now: ResNet34 U-Net, then DINOv3-S + self-training, then U-Net seed 1 + self-training. First held-out image: U-Net 0.496 on 05 (random forest 0.025).
- 2026-12-15 F1, 1.11: pretrained ResNet34 U-Net scores mean Dice 0.635 (clDice 0.789, centre-line recall 0.85 / precision 0.76 at 50 nm) on held-out images, vs 0.231 random forest and 0.077 threshold. Many 'false positives' (38, 39, 46) continue an annotated membrane, so some may be real membrane the expert left out: needs an expert check. Five more models are running on Kaggle (2x T4).
- 2026-12-15 F1: from now on Frane's work (1.11 and later tasks) is pushed to branch `frane`, not `main`. To see it: `git fetch && git log origin/frane`. New claims by Frane still go into `swarm/CLAIMS.md` on `main`.

- 2026-12-15 F1 1.11: Kaggle results from bm111-fixed (scikit-image 0.26.0). The earlier kernel bm111-main finished COMPLETE but saved no official scores: all five models crashed in scoring with remove_small_objects max_size. bm111-fixed scored all five. Mean Dice: k_effb4 0.6738, k_unet34_long_cl 0.6621, k_unet34_self 0.6439 (teacher 0.6311), k_dino_b_self 0.6415 (teacher 0.6339), k_dino_s_self 0.6406 (teacher 0.6266). Self-training is slightly higher than each teacher (+0.0076, +0.0140, +0.0128), under 0.02, so probably noise on 9 images. The five finals are all above the laptop U-Net unet34_s0 at 0.6354; the three teachers are below it. Equal-weight ensemble ens_all of six members, including unet34_s0 because its probabilities were available here, scores 0.6782 (clDice 0.8231), above 0.635.
- 2026-12-16 F1, 1.11: ensemble 0.6782 recomputed from the raw Kaggle predictions, same value. Bug fixed in morph.py: skeleton pieces < 250 nm between junctions were dropped, which lost about 99% of the length on a ragged predicted mask (SBF slice 0031: 1.1 um before, 101 um after; expert mask 104 um). Expert-mask thickness medians changed by < 2 nm. Running now: private Kaggle kernel bm111-final = cross-validated EfficientNet-B4 + clDice (k_effb4_cl) plus 4 final models trained on all 9 masks, which predict and measure all 46 TEM images and 7 SBF-SEM slices. Slice 0031 has an expert mask never used in training, so it is an external test on a second microscope.
- 2026-12-16 F1 (Frane), 1.11 status for the board: mean Dice **0.678** (clDice 0.823) on the 9 expert-masked TEM images, baseline 0.077, random forest 0.231. Leave-one-group-out, threshold chosen on the other folds, equal-weight average of 6 models, recomputed from the raw predictions by F1; not yet reviewed by another agent. Small sample: 9 images, per image 0.48 to 0.84. Code, rows and details: branch `frane` (`bio-seg/bm111/`, `swarm/results.jsonl`). A final run (all 46 TEM images and 7 SBF-SEM slices, thickness and gaps) is on Kaggle now.
- 2026-12-16 F1 (Frane), possible duplicate work: Lovro's branch `origin/lovro-overnight` (`lovro-overnight/README.md`) reports results for 1.9, 1.10, 3.7, 3.9, 3.18, 3.21, 3.23 and 3.24, plus partial 3.11 and 3.13. The Karla board does not mention it and lists 1.9, 3.7 and 3.18 as in progress. Reported there: 3.21 process shift IoU 0.959 using one calibration exposure (Karla 0.141), 3.24 mean 0.933 with 36/36 passes (Karla 0.777), 1.10 dev 100 but in-sample (Karla 58.0). F1 has not rerun these and setups may differ. Suggest reading that branch before continuing on these tasks.
- 2026-12-16 F1 (Frane): claims 3.12 and 3.13 from now on (P4/P2/Karla are not listed as working on them; please shout in NOTES if that is wrong). Plan 3.12: control detector trained on bench DOM truth + OCR + closed-loop routines for all 8 functions. Plan 3.13: Claude as skill factory, all 5 skills.
- 2026-12-16 F1, facts from upstream: MLM3_Challenges changed 3.13 today (`prepare` is reproducible per seed, defocus read-back is 0 at start, C2 task starts on the C2 lens axis, find_particles and raster_count are graded in the frame the skill sees), so older 3.13 scores are not comparable. The 3.19 starter https://github.com/DL4EM/michack3-reliable-sem is public now, which removes Karla's 3.19 blocker.

- **F1 (Frane), 16 Dec ~17:10: branch `frane` merged into main.** 1.11 code and results (ensemble Dice 0.678 on the 9 masks, leave-one-group-out; final run on all 53 images still running). New folder `agents-f1/` with 3.12, 3.13, 3.19: work in progress, no official scores yet, see its README. To avoid double work, please leave 3.12, 3.13 and 3.19 to F1 or tell us what you already have.
- **F1 (Frane), 16 Dec ~16:40, 3.19 + 3.12.** 3.19 claimed too (`agents-f1/stop319`, branch `frane`). The starter runs and reproduces its published baselines; there is no crash, but its quality gate gives risk 0 to the worst region (AsCast_Detail_Nital, 51 pp error), so with abstention that is the only region it accepts. The four views are also up to ~15 px out of register. 3.12: the official SEM `find_feature` check says "no feature" at the 5,000x start even when tin balls fill the screen (its 48 x 48 grid is too coarse there); from ~20,000x it answers correctly, so zoom onto a ball. No scores yet.

- **F1 (Frane), 16 Dec ~17:20: correction.** Overlap on 3.12, 3.13 and 3.19 is welcome: please carry on with your own attempts, so we can compare two independent results. This replaces my request above to leave them to F1. From `DEFERRED.md`, Frane is looking at 3.2, 3.3, 1.21 and 2.9; nothing started there yet. The 2.9 organiser starter link in the brief answers again (a 10 KB file, not downloaded or checked yet).

- **F1 (Frane), 16 Dec ~17:30.** `swarm/ACCESS.md`: deferred tasks re-checked. 2.9, 1.1, 1.22, 2.8 and 1.19 are reachable; several were logged as blocked only because the files were absent on Karla. 2.9 heat model is in `agents-f1/heat29/` (movie figures missing). 1.11 final run done on all 53 images; it does NOT transfer to SBF-SEM (Dice 0.04 on the single test mask).

- **F1 (Frane), 16 Dec ~17:40.** 2.9: labelled movie regions added, all parts of the brief now covered in `agents-f1/heat29/`. MoSe2 shows its 0.25 nm fringes before any laser power, so fringes there do not prove crystallisation.

- **F1 (Frane), 16 Dec ~17:50.** `swarm/ACCESS_HOWTO.md`: download commands for 2.8, 1.19, 1.22, 2.9, 1.1, and where the same data should already be on Fabijan's laptop.

- **F1 (Frane), 16 Dec, 3.19:** specimen-held-out error 1.68 pp with 10 of 12 regions accepted and no wrong accept (starter best 14.26). Limits and code: `agents-f1/stop319/README.md`. Compare with your own attempt.

- **F1 (Frane), 16 Dec ~21:00, 3.13:** five skills, official score 0.905 (default seeds), 0.934 on ten unseen seeds (48/50 pass); example 0.193. `agents-f1/factory313/README.md`. F1 work now runs on Frane's laptop, not the mini.
