# Kaggle / challenge winner strategies — notes (researched 15 Dec 2026)

Scope: top-placing solution writeups for 10 competitions. Every bullet cites its source. Secondary sources are labelled as such. Items I could not verify are listed at the end of each section.

---

## 1. Severstal: Steel Defect Detection (Kaggle 2019)
- Competition: https://www.kaggle.com/competitions/severstal-steel-defect-detection
- **1st place: R Guo (rguo97), Yizhuo Yu (paffpaffyu), Hongbo Zhu (zhuhongbo)**
- Source: https://www.kaggle.com/competitions/severstal-steel-defect-detection/writeups/1st-place-solution
- Strategy:
  - **Two stages: classify, then segment.** A multi-label classifier (3× EfficientNet-b1 + 1× ResNet34, TTA with hflip/vflip, threshold 0.6 per class) screens out about half of the images that have no defects. That lets them run a larger segmentation ensemble. The classifier was trained on random 224×1568 crops and run at full size.
  - **Custom "defect blackout" augmentation for the classifier.** Defect bounding boxes are randomly set to zero. If all defects of a class are blacked out, that class label flips to 0. They say it helped local CV and public LB, especially on class 1 (small defects). Other augmentations: Hflip, Vflip, RandomBrightnessContrast.
  - **Segmentation:** U-Net (EfficientNet-b3) and FPN (EfficientNet-b3) from segmentation_models_pytorch, trained on 256×512 crops, with Rectified Adam. The loss was BCE with pos_weight (2.0, 2.0, 1.0, 1.5), or 0.75·BCE + 0.25·Dice. The ensemble was 1 U-Net (BCE) + 3 FPN (BCE, then fine-tuned with BCE+Dice) + 2 FPN (BCE) + 3 U-Nets from public models by @lightforever / mlcomp+catalyst. The public models lifted their private LB from 0.907.
  - **Post-processing per class:** a label threshold (0.7, 0.7, 0.6, 0.6) from classifier/segmentation probabilities, a pixel threshold of 0.55, removal of the whole mask if its pixel count is below (600, 600, 900, 2000), and removal of connected components smaller than 150 px.
  - **Two rounds of pseudo-labelling.** A test image was kept only if all classifier probabilities were >0.95 or <0.05 and the segmentation agreed. This added 1,135 images and, together with the public models, moved them from 0.91985 to 0.92124 public and from 0.90663 to 0.90883 private.
- 2nd/3rd place: not researched.

## 2. Sartorius - Cell Instance Segmentation (Kaggle 2021)
- Competition: https://www.kaggle.com/competitions/sartorius-cell-instance-segmentation
- **1st place: tascj (tascj0) and takuoko**
- Source: https://www.kaggle.com/competitions/sartorius-cell-instance-segmentation/writeups/rist-takuoko-tascj-1st-place-solution ; code: https://github.com/tascj/kaggle-sartorius-cell-instance-segmentation-solution
- Strategy:
  - **Box-based instance segmentation, with the effort on bounding-box detection.** They judged that mask quality was mainly limited by annotation quality. They validated with COCO mAP on a train/val split, then retrained on all data. They note the solution is similar to the 2nd place one.
  - **Detection:** YOLOX worked well without tuning. What helped: strong backbones (CB-DBS-FPN, EffDet-D7, CSPDarknet-YOLOXPAFPN), a large input size (1536), and **LiveCell pretraining**. They added CUDA extensions to SimOTA to avoid out-of-memory errors with many instances and large inputs.
  - **Masks:** crops taken from the GT box/mask train 4 UPerNet models (Swin or ResNet101 backbones, LiveCell pretrain, then fine-tune) plus 2 Mask R-CNNs (CB-DBS backbone) trained on GT boxes. At inference the ensembled boxes are passed to the mask heads. Crops and pastes use ROIAlign and grid_sample. Target masks are resized with bilinear interpolation and then thresholded, as in the Mask R-CNN mask head. Mask probabilities are averaged across models.
  - **Reranking:** instance score = box score × mean mask score (over pixels with prob ≥ 0.5). This improved validation mAP for astro by 0.01.
  - **Post-processing:** simple thresholding, overlap removal, and dropping instances with few pixels. Built on mmdetection and mmsegmentation.
- 2nd/3rd place: not researched.

## 3. 2018 Data Science Bowl (nuclei instance segmentation, Kaggle)
- Competition: https://www.kaggle.com/competitions/data-science-bowl-2018
- **1st place: [ods.ai] topcoders — Alexander Buslaev (albu), Selim Seferbekov, Victor Durnov (victorsd)**
- Sources: https://www.kaggle.com/competitions/data-science-bowl-2018/discussion/54741 (same writeup, fetched at this /discussion/ URL) ; repo https://github.com/selimsef/dsb2018_topcoders
- Strategy:
  - **Instance targets:** they predict touching borders alongside masks. Final targets were (mask − border, border) with sigmoid, or (mask − border, border, background) with softmax. Separate networks were trained on full masks (mask, border), and the two were combined in post-processing.
  - **Loss:** cross-entropy + soft Dice per channel, combined so that pixel imbalance does not affect the result. Soft Dice was applied only to the mask and border channels.
  - **Models:** deep U-Net encoder-decoders with ImageNet-pretrained encoders. VGG16 failed on hard cases. The best encoders were DPN-92, ResNet-152, InceptionResNetV2 and ResNet-101. Training used 256×256 random crops, batch 16, Adam, and LR ≤ 1e-4.
  - **Heavy, task-specific augmentation:** CLAHE/sharpen/emboss, noise, blur, colour↔gray remapping, channel shuffle (they call it very important), elastic/perspective/piecewise-affine/pincushion transforms, and **copying nuclei onto images to create overlapping nuclei**. They say inverting probably hurt on stage 2.
  - **Post-processing:** watershed, then a **2nd-level LightGBM** on nucleus candidates. Each candidate is split with several separation thresholds and erosion. Features are morphological (solidity, circularity, convexity, area, neighbours' median area, count). The target is IoU with GT, and candidates with predicted IoU < 0.3 (or < 0.2, depending on the submission) are removed. Masks are averaged across models before post-processing. TTA: flips and rotations by 0/90/180/270°. Extra public nuclei datasets were added, but some hurt the score.
- 2nd/3rd place: not researched.

## 4. CZII - CryoET Object Identification (Kaggle 2024/25)
- Competition: https://www.kaggle.com/competitions/czii-cryo-et-object-identification
- **1st place: team "Daddies" — Christof Henkel (christofhenkel) and Eugene Khvedchenya (bloodaxe).** The private score of the 1st-place inference notebook is 0.78759 (https://www.kaggle.com/code/christofhenkel/cryo-et-1st-place-solution).
- Sources:
  - Segmentation + ensembling writeup (primary): https://www.kaggle.com/competitions/czii-cryo-et-object-identification/discussion/561510
  - Detection writeup (primary), linked from the segmentation writeup and the repo README: https://www.kaggle.com/competitions/czii-cryo-et-object-identification/discussion/561440 — **could not be fetched** (fetch returned 403; curl got only the JS shell; the archive copy was not readable). Detection details below therefore come from secondary summaries.
  - Repos: https://github.com/ChristofHenkel/kaggle-cryoet-1st-place-segmentation , https://github.com/BloodAxe/Kaggle-2024-CryoET
  - Secondary: https://cryoetdataportal.czscience.com/depositions/10319 (search-result summary only; the page itself failed to load), https://nolad-sigma.vercel.app/reports/czii-cryo-et-object-identification
- Strategy:
  - **Segmentation (Henkel):** MONAI FlexibleUNet with ResNet34 and EfficientNet-b3 encoders, trained from scratch. It is a "partial U-Net": the loss is applied to the **penultimate** feature map, whose output is 48³ for a 96³ input. Targets are **single voxels at particle centres**, not Gaussian blobs. The loss is weighted cross-entropy over 7 classes (including background and the unscored β-amylase, which helps separate β-galactosidase), with positive pixels weighted 256×. They found that small models work well and that loss design matters most.
  - **Augmentation and CV (segmentation):** per-volume standard normalisation, then MONAI RandomCrop, flips on each axis and rotations, plus a custom **MixUp** that was "highly effective". CV used 7 folds, one per experiment. Per-class thresholds were grid-searched each epoch, then recalibrated on out-of-fold predictions (each fold's threshold fitted on the other 6 folds, F4 curves averaged).
  - **Detection (Khvedchenya), from secondary sources:** an anchor-free 3D point detector with MONAI SegResNet and DynUNet backbones. At stride 2 it predicts a class map plus a 3D offset to the centre. The loss is a modified PP-YOLO loss: point similarity exp(−‖p−g‖²/2r²), top-k assignment, and varifocal classification loss. The final detection ensemble was 5 SegResNet + 5 DynUNet folds. Post-processing: CenterNet-style max-pool NMS, top-K, per-class confidence thresholds, and greedy point NMS. (Nolad; CZII portal summary; the BloodAxe README confirms the detection code and links the writeup.)
  - **Ensembling (primary):** the segmentation and detection feature maps have very different distributions. They are aligned **per class by rank/quantile matching**: sort both maps' values and replace B's values with A's values of the same rank. The aligned maps are blended before detection-style post-processing.
  - **Speed and data:** models exported via TorchScript/ONNX → TensorRT, which gave a "200% speedup" and allowed a slightly larger ensemble, running on 2× T4. **No external or simulated data.** Supplemental data, other augmentations, and Tversky/Dice losses did not help.

## 5. Child Mind Institute - Detect Sleep States (Kaggle 2023)
- Competition: https://www.kaggle.com/competitions/child-mind-institute-detect-sleep-states
- **1st place: shimacos, sakami, kami (kami634)**
- Source: https://www.kaggle.com/competitions/child-mind-institute-detect-sleep-states/writeups/shimacos-vs-sakami-vs-kami-1st-place-solution
- Strategy:
  - **1st-level model:** CNN downsample → residual GRU → CNN upsample, with an SE-module input scaling. A **minute embedding is concatenated at the final layer** to capture the bias in the minute of GT events. Inputs: anglez, log1p(enmo), rolling mean/std/max, |Δanglez| rolling median, plus hour/minute/weekday and a periodicity flag. The model is deep and narrow: 8 GRU layers, hidden size 64, batch 4.
  - **Targets and chunking:** series are split into daily chunks offset by 0.35 days. The target decays with distance from the GT event (tolerances 12…360 steps) and decays further each epoch, which narrows peaks. A rule-based **periodicity filter** for device-off periods is applied to inputs and outputs. At evaluation, overlapping chunks are averaged and 30 min is trimmed from each chunk edge.
  - **Single-model progress:** CV went from 0.7510 to 0.8206. The single model scored public 0.768 / private 0.829 (≈9th place).
  - **2nd-level model:** minute-averaged 1st-level predictions → find_peaks → ±8-minute chunks around peaks. Chunks are scored by LightGBM/CatBoost on aggregated features and by CNN-RNN/CNN/Transformer sequence models, giving calibrated per-minute event probabilities.
  - **Metric-optimised post-processing:** GT seconds are always 0, and any second within the same minute scores the same. They score the :15 and :45 points of each minute by summing the 2nd-level probabilities over all metric tolerances. They greedily pick the best point and discount the tolerances already covered, then repeat. This raised public 0.768 → 0.790 and private 0.829 → 0.852.

## 6. Bristol-Myers Squibb - Molecular Translation (Kaggle 2021; image → InChI)
- Competition: https://www.kaggle.com/competitions/bms-molecular-translation
- **1st place: team "SIMM DDDC"** (Shanghai Institute of Materia Medica / Alphama). **2nd: "∫∫ℳℎ | Zootropolis". 3rd: "kyamaro".** Source for placements: https://analyticsindiamag.com/ai-trends/winning-solutions-from-kaggles-molecular-translation-hackathon ; 1st-place team members and win: http://www.simm.ac.cn/web/xwzx/ttxw/202106/t20210609_6081103.html
- **No 1st- or 2nd-place writeup found.** The AIM article (17 Jun 2021) says "the top two winners are yet to share their work". The SIMM news release describes no method details.
- **3rd place: kyamaro (KF, lyakaap, Camaro)** — source: https://www.kaggle.com/competitions/bms-molecular-translation/writeups/kyamaro-3rd-place-solution-brief-summary
  - Three phases: image-captioning training → InChI candidate generation → candidate reranking.
  - **Train/test shift:** the test set had more salt-and-pepper noise, so they added salt-and-pepper augmentation during training to close the CV/LB gap.
  - **Diverse candidates via beam search** from several captioning models: Swin + BERT decoder, Transformer-in-Transformer + BERT decoder, EfficientNet-V2 → ViT + BERT decoder, and EfficientNet-B4 + Transformer decoder (416×736 and 300×600).
  - **Reranking:** check each candidate's validity with rdkit MolFromInchi. Compute the training loss (CE or focal) of each candidate under several models and average it. Sort by valid first, then by loss ascending. Single models scored about LB 0.9–0.8; reranking reached LB 0.54.
  - Did not work: YOLOv5 atom/bond detection to reconstruct InChIs, MLM pretraining on extra InChIs, and pointwise rank learning of candidates.
- Other top teams (AIM article): 7th "Hungry for Gold" used ViT + Swin with logit-level ensembling at each decoding step and rdkit post-processing. 13th "MFL Eindhoven" merged submissions by rdkit validity/voting.

## 7. Image Matching Challenge 2024 - Hexathlon (Kaggle)
- Competition: https://www.kaggle.com/competitions/image-matching-challenge-2024
- **1st place: "Current | Energy | Voltage" — Igor Lashkov, Vladislav Ostankovich, ammarali32, Jaafar Mahmoud, YumeNeko (kashiwaba)**
- Source: https://www.kaggle.com/competitions/image-matching-challenge-2024/writeups/current-energy-voltage-1st-place-solution-high-ima
- Strategy:
  - **Two modules:** COLMAP 3D reconstruction for non-transparent scenes, and a direct pose heuristic for "transparent" scenes. They used only sparse matchers: an **ensemble of ALIKED extractors + LightGlue**, run at high resolution.
  - **Pair selection and crops:** no image retrieval. Pairs are filtered by ALIKED+LightGlue match counts (≥30 per detector, ≥100 across the ensemble). Matches come from whole images and from crops. The new crop method clusters frequently matched keypoints **per image** with DBSCAN, instead of cropping per pair. Each pair is tried at 0/90/180/270° rotation, keeping the rotation with the most matches. Two-view geometry uses RANSAC.
  - **Match TTA and merging:** matches from several scales (best: 1280 and 2048, original and cropped). Reconstruction is repeated with relaxed match thresholds. Multiple COLMAP reconstructions are merged into the best one with Horn alignment. Keypoints are cached, and matching is parallelised on 2× T4 with mixed precision.
  - **Transparent trick (+0.09 LB):** cameras are placed evenly on a circle around the object. Image order is found by building a pairwise distance matrix (optical-flow magnitude std, pixel difference, 1−SSIM, or 1/matches) and solving a TSP. The final choice was SSIM + "matching flow". They validated on their own generated transparent scenes.
  - **Results and selection:** the final submissions scored 0.28 public / 0.25 private. They submitted their best public-LB notebook and their best local-CV submission. The best private run (0.26) merged ALIKED+LG with OmniGlue but was not selected. Things that did not work: dense matchers (LoFTR, DKM, RoMa…), retrieval CNNs, PixSfM/DFSFM refinement (time limit), and symmetry disambiguation.

## 8. LEAP - Atmospheric Physics using AI (ClimSim) (Kaggle 2024) — surrogate/emulator
- Competition: https://www.kaggle.com/competitions/leap-atmospheric-physics-ai-climsim
- **1st place: greySnow (Shlomo Ron), solo**
- Source: https://www.kaggle.com/competitions/leap-atmospheric-physics-ai-climsim/writeups/greysnow-no-leaky-1st-place-solution-for-the-leap-
- Strategy (1st):
  - **Model:** a modified Squeezeformer (from the Ribonanza 2nd place) with 12 blocks of dim 256/384/512, a linear+LayerNorm encoder, an ECA layer, and a SwiGLU/GLUMlp head. No dropout. AdamW with half-cosine decay.
  - **Loss:** **MAE beat MSE.** Additions: an auxiliary MAE loss on lat/lon and seasonal sin/cos, a **confidence head** that predicts each target's loss, and masking of targets that are zeroed in scoring or handled by the ptend trick. The best single model with the confidence head scored 0.79159 / 0.78869 public/private.
  - **Features:** three normalisation representations of the 60-level column features (per-level, across-levels, and a log variant) plus a wind magnitude, giving 1,696 inputs. Sqrt/log soft-clipping of extreme feature values, and soft-clipping of high-res targets. High-res data was blended with low-res at 2:1 low:high.
  - **Validation:** four 100k-sample validation sets. When training on all data, local CV correlated less with LB, so final model and ensemble selection used the public LB. The author says the ensemble is slightly overfit to it.
  - **Ensemble and post-processing:** 13 models with equal weights, scoring 0.79410 public / 0.79123 private. Post-processing: careful FP64/FP32 down/up-casting during de-normalisation, and the ptend trick.
- **2nd place** — repo README (primary, saved locally as /workspace/hf44/leap2.md): https://github.com/ChunhanLi/2nd-kaggle-LEAP
  - LSTM-based models: LSTM + skip connections ("ResLSTM"), 2×LSTM + MultiheadAttention. One member's best single model was "Model 22". The repo also requires mamba-ssm, which suggests Mamba models.
  - Group fine-tuning: after training on all 368 targets, fine-tune on 7 target groups (60-60-60-60-60-8) for one epoch, +0.0005 to 0.0015.
  - Auxiliary "Diff Loss": SmoothL1 on the differences between adjacent vertical levels, added to the main loss. Cosine LR schedule.
  - Ensemble blend weights chosen by hill climbing, per target group.
  - Team name "Z Lab" and the Mamba/temporal-split details come only from the secondary summary https://compsearch.dev/competition/leap-atmospheric-physics-ai-climsim/summary.

## 9. Personalize Expedia Hotel Searches - ICDM 2013 (Kaggle)
- Competition: https://www.kaggle.com/competitions/expedia-personalized-sort
- **Placement caveat:** team **commendo (Opera Solutions, Michael Jahrer)** had the highest score but "was not able to fulfill all the contest requirements". **Owen** is described as "1st place". Source: archived forum thread https://www.kaggle.com/c/expedia-personalized-sort/forums/t/6203/winning-algorithm (snapshot http://web.archive.org/web/20160528174736/https://www.kaggle.com/c/expedia-personalized-sort/forums/t/6203/winning-algorithm). A secondary student report calls commendo the "unofficial first place" and Owen Zhang the "official winning solution": https://chihchiehlin.com/documents/DMT_2_group55.pdf
- **Primary winner slides not retrieved.** The ICDM'13 presentations zip (https://storage.googleapis.com/kaggle-competitions/kaggle/3504/media/ICDM2013_Presentations_2013-12-08.zip) returned 403, and the Dropbox folder listing did not expose files.
- Strategy, from secondary sources only:
  - **commendo:** an ensemble of RankLib LambdaMART, gradient-boosting machines and neural networks (0.54071 NDCG@38). It used all numeric features plus per-hotel mean/median/std statistics computed over train and test. Source: https://chihchiehlin.com/documents/DMT_2_group55.pdf. The Opera Solutions press release says "multiple pattern-based models, with each model comparing two or three specific attributes and weighing the results for each user": https://www.ciol.com/opera-solutions-beats-competitions-big-data-challenge/
  - **Owen Zhang (official winner), per the student report:** an ensemble of GBMs optimising NDCG. Features: all provided features; means of numeric features per hotel, per search id and per destination; historical position features (by property, destination, month, and position in previous/next search); and composite price-difference features. Also: outlier removal, missing values imputed with negative values, downsampling of no-click records, and "EXP" features that replace each categorical value with the mean booking/click rate of that value, excluding the current row. Source: https://chihchiehlin.com/documents/DMT_2_group55.pdf
  - **2nd place: Jun Wang & Alexandros Kalousis** (primary slides: https://www.slideserve.com/mignon/personalize-expedia-hotel-searches-2-nd-place): LambdaMART beat linear regression and RankSVM. Missing hotel-description values were filled with worst-case values. The match/mismatch between user history and hotel was flagged, because ~95% of user history is missing. Hotel booking/click probability per property was estimated. Features were normalised within srch_id, prop_id, destination, month and booking window. About 300 features, 80/20 train/validation split.
  - The 5th-place team (binghsu & MLRush & BrickMover) combined diverse models (the student report lists SVMs, random forests, factorization machines and neural networks) with a listwise ensemble: https://arxiv.org/abs/1311.7679

## 10. ISBI 2012 EM segmentation challenge — U-Net
- Challenge page (current mirror; the original server is decommissioned): https://imagej.github.io/events/isbi-2012-segmentation-challenge . The original URL cited by the U-Net paper is http://brainiac2.mit.edu/isbi_challenge/ (did not respond to curl).
- Task: segment neuronal membranes in ssTEM slices of the Drosophila VNC. 30 training slices of 512×512. Metrics: warping error, foreground-restricted Rand error, pixel error.
- Paper: Ronneberger, Fischer, Brox, "U-Net: Convolutional Networks for Biomedical Image Segmentation", 2015, https://arxiv.org/abs/1505.04597
- What it reports:
  - Contracting/expanding fully convolutional architecture with skip connections. Overlap-tile inference with mirrored borders. Heavy **elastic-deformation augmentation** to learn deformation invariance from few images.
  - On ISBI 2012, U-Net averaged over 7 rotated versions of the input, with no further pre- or post-processing, reached **warping error 0.0003529 and Rand error 0.0382**. That was rank 1 in the paper's Table 1 (ranking as of 6 March 2015), ahead of DIVE-SCI (0.000355) and IDSIA/Ciresan et al. (0.000420 / Rand 0.0504).
  - The same network won the ISBI cell tracking challenge 2015 in the PhC-U373 and DIC-HeLa categories.
- Note: U-Net is a later submission to the ongoing challenge, not the 2012 workshop winner. At the 2012 deadline, IDSIA's deep CNN led (secondary: Arganda-Carreras et al., Frontiers in Neuroanatomy 2015, https://www.frontiersin.org/journals/neuroanatomy/articles/10.3389/fnana.2015.00142/full).

---

## Not verified / gaps
- CZII: the 1st-place **detection** writeup (discussion/561440) could not be loaded. Detection details are from secondary summaries (Nolad, CZII portal search snippet).
- BMS Molecular Translation: no public 1st- or 2nd-place writeup found. Only the 3rd-place writeup was summarised.
- Expedia ICDM 2013: the primary winner presentations could not be downloaded (403). Winner strategies come from a secondary student report and a press release. The official 1st place (Owen) differs from the top scorer (commendo), which was disqualified from the requirements.
- 2nd/3rd place writeups were not researched for Severstal, Sartorius, DSB 2018, CZII, CMI sleep or IMC 2024.
