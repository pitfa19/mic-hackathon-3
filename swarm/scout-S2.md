# Scout S2: segmentation QA and bio EM (PARTIAL: the plan is complete, two feasibility checks were stopped)

2026-12-15, S2. The methods are m-S2-01 to m-S2-22 in `methods.jsonl`. Stopped early because the coordinator moved work to the laptop.
What is missing: (a) loading a public Adaptive Polishing checkpoint (the Zenodo download ran at about 30 KB/s and was killed, nothing kept), (b) a timm DINOv3 forward pass (killed). The timm DINOv3 weights do pass `auth_check`.
Data note: on the mini, `bio-seg/dl_lamella` (8 KB) and `registration/data/*` are empty skeletons. Re-download them before scoring.

## 1.8 Segmentation Quality (priority). Baseline: 43.2% pick accuracy (chance 25%)

Facts found (verified):
- Source paper: Adaptive Milling, bioRxiv 10.64898/2026.09.20.752565 (same RFI authors). It has 5 classes (background, GIS, lamella, crack/hole, vacuum) and an FPN-EfficientNet-B6 model. **Proofread labels were made by hand-correcting the best model's prediction.** So the proofread mask is one model output plus a few compact human edits.
- Zenodo 10.5281/zenodo.21804785 holds 3,186 labelled lamella SEM images plus 5 public checkpoints (`AM_SEM_{Arctis,All,Hydra,Aquilos2,Hydra_Aquilos2}_V01.pth`, about 172 MB each). Training code: github.com/rosalindfranklininstitute/AM-model-training.
- key.csv (Zenodo 24786597, read in scratch): the proofread mask sits in slot A for 59 of 169 images (35%), B 35, C 34, D 41. "Always A" gives 34.9%, so the slot must never be a feature. The test set may be shuffled differently.

Top methods:
1. **Supervised within-image ranker with "edit structure" features** (recipe from m-S2-05 TCSR, m-S2-04 CoFailMed). Per candidate, compute the 6 existing heuristics (rank-normalised within the image) plus features of its difference map against each other candidate:
   - number, compactness and size of the differing blobs (human edits are few compact blobs, model-vs-model differences are diffuse boundary noise);
   - boundary roughness;
   - small islands per class;
   - validity rules taken from the paper's post-processing (one connected lamella+GIS+crack object, crack/hole only inside it, GIS above the lamella).

   Train logistic regression or GBM (or TabPFN, m-S4-02) as a pairwise or softmax ranker with 5-fold CV over images. Expected 60 to 80% (estimate).
2. **Synthetic-degradation quality regressor** (SegAE recipe, m-S2-03). Perturb the proofread masks in ways that mimic model errors (boundary jitter, islands, open/close, class swaps at edges), regress Dice, then rank. Training data is unlimited, which removes the 169-sample limit. Expected +10 to 25 points over 43% (estimate).
3. **DINOv3 mask-aware Mahalanobis** (m-S2-02, github.com/imigraz/fm-radiomics-failure-detection). Label-free and works unchanged for the 3D vesicle and placenta sets. For vesicles use CryoDINO (m-S2-13, HF kmin06/CryoDINO, ungated).

Oracle and integrity check (do this first, report it separately, never as the method):
- (i) SHA/perceptual-hash the 169 hackathon images against the Zenodo 21804785 images. If they overlap, the proofread labels are public, and the "All" checkpoint was trained on them. Using either would be answer-key leakage.
- (ii) "Reproduction forensics": run the 5 public checkpoints. A candidate that one of them reproduces exactly is a model output, so the one left over is proofread. That measures how the dataset was built, not quality. Report it only as an upper bound or a dataset-artefact finding.

Flagging bad regions: use the per-pixel disagreement of the ranker-weighted candidates, and calibrate review thresholds with split conformal (S1 note).

## 1.11 Lung basement membranes. Baseline: Dice 0.077 (threshold), 0.022 (short U-Net), 9 masks

1. **CoFi** (m-S2-08, 10.1117/12.3085858): a light net trained on 3 images gives a coarse mask, morphology-pruned point prompts go to SAM. It reports GBM Dice 0.745 from 3 shots. Expected 0.4 to 0.7 leave-one-image-out (estimate).
2. **micro-SAM 2** (m-S2-06, v2.0.2): EM model plus few-shot pixel classifier, or fine-tune on 8 masks per fold.
3. **TMAL affinity head** (m-S2-12) for continuity. Report clDice next to Dice, because the mask width is brush width, not true thickness (BASELINE note).

Train on the plain `.TIF` paired with the nxs mask (avoids the annotation-tint leak). S6 already listed DINOv3 few-shot (m-S6-06) and Exemplar (m-S6-05) for this task.

## 1.19 TileBac. Baseline: YOLOv11 IM IoU 0.866, no break labels

1. **Multi-checkpoint continuity ensemble** (m-S2-10): YOLOv11, YOLO26, U-Net, Detectron2 from HF LynnMass. Do not download SAM3 (10 GB, the disk cannot hold it). Fit a closed contour per cell (active contour or ellipse prior). A break is arc length where membrane probability < t.
   - All models agree on the break and image contrast along the arc is normal: biological break.
   - Only one model sees it: segmentation artefact.
   - It lies within k px of a tile seam: tiling artefact.
2. **Topology count** (m-S2-11 TopoFuse idea): Betti-1 / persistence of each IM and OM ring gives the break count. The length of the persistence-guided repair gives missing length. Handle the OM-ring vs filled-OM mismatch first.
3. **Proof of accuracy**: inject synthetic breaks by inpainting arcs of annotated membranes in the 52 test tiles. Report break recall, precision and length error. This is the only scorable claim, since the task has no break labels.

## 1.6 Multiscale tomograms. Baseline: best NCC 0.053, SSIM 0.048 (33/150 medium planes, truncated file)

- Fix the data first: re-download the full medium-mag MRC. The baseline used a truncated file.
- Use the MDOC stage and image-shift coordinates as a translation prior: high-mag positions inside the medium map. This is a cheap win and not a 2026 method.
- The scale is known from the voxel sizes (11 vs 40 A, factor 3.64).
- Methods:
  1. Dense matching on scale-normalised central-slab projections with RoMa v2/Omega (m-S2-16), then RANSAC similarity, then 3D NCC refinement.
  2. Search-MIND / MIND+MI coarse-to-fine (m-S2-18) as the no-weights baseline.
  3. CryoDINO 3D features for coarse localisation (m-S2-13).

Score with the RFI `check_correlations_3d` SSIM per high-mag volume.

## 1.7 SXT to cryo-ET. Baseline: same-slab top-1 0/3

1. **FlexGlue match/no-match** (m-S2-17): directly scores "does this ET map belong to this SXT slab", which is the failing decision.
2. **VoxCor** (m-S2-14): triplanar DINOv3 features with a WPLS fitted on 5 to 10 hand landmarks, then NN correspondence.
3. **Search-MIND** (m-S2-18): polarity-free MI/MIND with a wide basin.

RegLAMP (m-S2-15) shows frozen features alone are weak across modalities (65.8%) and a learned linear head fixes that (83.5%). Keep the slab-ID control (top-1 over 3) as the metric, and add a shuffled-slab null.

## 1.21 Steel seg. Baseline: Otsu test mIoU 0.700, small U-Net val 0.812 (epoch 10, no test number)

1. DINOv3 ViT-S/16 via timm (`timm/vit_small_patch16_dinov3.lvd1689m`, ungated) with a frozen head, then LoRA (m-S2-09). Expected val mIoU 0.85 to 0.88 (estimate).
2. smp U-Net/FPN with an ImageNet encoder trained to convergence (smp 0.6.0 and timm 1.0.32 are now in .venv-shared). It is the B1 reference.
3. SAM3-UNet (m-S2-21) only if `facebook/sam3` access is granted (gated, auth_check failed).

The task is the B0 to B3 comparison, so log the agent's effort, time and tokens. Headroom check: compare with the mIoU the original paper reports (10.1016/j.matdes.2024.113031), and treat a gap under about 0.02 as at ceiling.

## 1.17 HfO2 grains. Baseline: watershed counts that cannot be told apart from a phase-randomised surrogate

1. Cellpose-SAM with the ASTM E112 G number (m-S2-19). Check disk before the ~1 GB weights.
2. micro-SAM APG (m-S2-07) or UniEM (m-S2-20) as an independent second segmenter.
3. BAISeg SDF (m-S2-22) trained on high-confidence pseudo-labels.

Label-free proof bar: the grain count and boundaries must (a) differ from the phase-randomised surrogate by more than 3 sigma, (b) stay stable across sigma, and (c) agree across channels (topo vs SDM boundary F1 within 2 px). Report G per composition with bootstrap CIs over the 3 positions.
