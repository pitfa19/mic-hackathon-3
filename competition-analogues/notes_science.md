# Science challenge winner strategies (research notes)

Compiled 15 Dec 2026. Every claim comes from the linked source. Where no winner writeup exists, or a placement is unclear, the note says so. Local copies of most sources are in /workspace/hf44/src_sci and /workspace/hf44/src_sci2.

---

## 1a. AnDi Challenge 2020 (anomalous diffusion)
- URL / results paper: Muñoz-Gil et al., "Objective comparison of methods to decode anomalous diffusion", Nat Commun 12:6253 (2021), doi:10.1038/s41467-021-26320-w, PMC8556353: https://pmc.ncbi.nlm.nih.gov/articles/PMC8556353/ ; supplement (per-team method descriptions): https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-021-26320-w/MediaObjects/41467_2021_26320_MOESM1_ESM.pdf ; code: https://github.com/AnDiChallenge
- Winners / top methods: The paper does not declare one overall winner. It names clusters of top teams per task:
  - T1 (exponent α regression): a cluster of four top methods in each dimension; E, G and L were "consistently part of the top group in all dimensions". Team M (UPV-MAT) is shown as "best-in-class" in 1D.
  - T2 (model classification): team E (eduN) is "best-in-class" in 1D.
  - T3 (changepoint): teams E, J and B.
- Strategies:
  - Team E eduN, "RANDI": two LSTM layers (250, 50). Separate RNNs are trained per trajectory-length range, and a query is predicted by a distance-weighted mix of the two nearest length-specific models. Input is normalized increments, reshaped into blocks of higher dimension. Trained on 3e6 simulated trajectories with a batch-size curriculum; 20% recurrent dropout. For T3, separate RNNs predict the model of each segment and the switch time, and their predictions are averaged. 3D is handled as projections onto 1D/2D. [SI Note 1; main text §T3]
  - Team G HNU, "Just LSTM it": 3 stacked LSTMs (hidden 64). 43 length-specific models trained on about 330 GB of 1D data. A trajectory is truncated to the closest smaller trained length, once from the start and once from the end, and the two predictions are averaged. Uses a 3-fold average and multiplies predictions by 1.011, calibrated on an external 100k validation set. 2D/3D are split per dimension. [SI]
  - Team M UPV-MAT: conv feature extraction + bidirectional LSTM + dense layers; up to 12 length-interval models for T1. [SI]
  - Team L UCL, CONDOR: hand-crafted features (PSD, autocorrelation, TA-MSD, wavelet, ...) feed a feed-forward net, followed by hierarchical refinement classifiers/regressors. T1 averages an over-estimating and an under-estimating tree of networks. [SI]
  - General findings: all top teams used ML. Teams E, G, J and M used raw or lightly preprocessed trajectories; F and L used statistical features. Most top methods used length-specific training. T3 used RNNs (E), a CNN that outputs a per-position switch probability (J), and Bayesian inference (B). [main text]
- Sources: the two URLs above (main text sections "Task 1", "Task 3", "Challenge methods"; SI "Supplementary Note 1").

## 1b. 2nd AnDi Challenge (held Dec 2023 – Jul 2024; motion-change / changepoint analysis)
- Results paper: "Quantitative evaluation of methods to analyze motion changes in single-particle experiments", Nat Commun (2025), doi:10.1038/s41467-025-61949-x: https://www.nature.com/articles/s41467-025-61949-x ; SI (team descriptions, Supplementary Table 2 with rankings): https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-61949-x/MediaObjects/41467_2025_61949_MOESM1_ESM.pdf
- Winners: Trajectory track, Single-trajectory (ST) task: team I (UCL SAM) ranked 1st, and the paper says it "clearly outperformed the others". Next were team E SPT-HIT (2), HNU (3) and M3 (4). Trajectory track, Ensemble task: team I again 1st, DeepSPT 2nd. Video track ST: team Q SU-FIONA 1st. Video track Ensemble: SPT-HIT 1st. [SI Table 2]
- Strategies:
  - UCL SAM "U-AnD-ME": a UNet3+-inspired network makes per-timestep predictions: changepoint probability (sigmoid), 5-way model softmax, α, K and diffusion type. Trajectories are differenced and padded to 224 steps, with the padding labelled as confined. Training alternates between generating 50k fresh simulated samples and training until the validation loss stagnates. After segmenting at the predicted changepoints, the per-timestep outputs are averaged within each segment. For the ensemble, it builds a GMM. A key trick: it retrains experiment-specific networks on trajectories simulated from the model and GMM inferred for that experiment. [SI]
  - SPT-HIT "U-LSTMFormer": a U-shaped net combining LSTM and Transformer over multi-lag coordinate differences, predicting K and α per point. Changepoints come from kernelCPD (ruptures). Training uses a point-wise MAE weighted by segment lengths and CP positions. For video, TrackMate does the tracking. The ensemble uses GMM + BIC. [SI]
  - M3 (Oxford): separate BiLSTM models for α, K and state, built on ten engineered time-series features with augmentation (noise, rotations, flips, truncation). Outputs are smoothed with median filtering, and changepoints come from PELT on α and K. [SI]
  - Organizers' observations: the top methods are sequence-to-sequence models that mostly combine convolutional and transformer layers. The best single-trajectory methods exceed 95% accuracy on segment boundaries. Every Video-track team tracked first and then reused its trajectory method. In the Ensemble task every team post-processed single-trajectory outputs (GMM or clustering). [main text]
- Sources: the URLs above.

## 2. fastMRI reconstruction challenges 2019 and 2020
- 2019 results paper (knee): https://pmc.ncbi.nlm.nih.gov/articles/PMC7719611/
- 2020 results paper (brain): https://pmc.ncbi.nlm.nih.gov/articles/PMC8428775/
- 2019 winners (ranking by radiologists over the top-4 by SSIM):
  - Multi-coil R=4: tie between Philips & LUMC (Adaptive-CS-Net) and MSDC-RNN (pyramid convolutional RNN).
  - Multi-coil R=8: Philips & LUMC.
  - Single-coil R=4: AImsterdam (i-RIM).
  - The paper notes that the winners of all three tracks "used a combination of a learned prior and a data-fidelity term that encodes information about the MR physics", i.e. unrolled / iterative networks. Top teams were within <1% SSIM of each other.
  - Method papers: Sigma-Net (holykspace) arXiv:1912.09278; i-RIM arXiv:1910.08952; pyramid conv RNN arXiv:1912.00543; Adaptive-CS-Net arXiv:1912.01259 (these arXiv IDs are as listed in the results paper's references).
- 2020 winners: AIRS Medical won all three tracks (4X, 8X, 4X Transfer). Neurospin (XPDNet) and ATB (Joint-ICNet) were close 2nd/3rd in 4X/8X; MRRecon was 2nd in Transfer.
  - AIRS: a data-consistency cascade with 4 U-Net stages. At each conv layer the channels are split between image-space and k-space processing, with data consistency enforced. Input is initialized with a GRAPPA estimate (multiple kernels because of pseudo-equispaced sampling); coil sensitivities come from ESPIRiT. A normalization routine puts all coil configurations into a consistent format. Trained with Adam and an SSIM loss for 20 epochs. It was the largest model (about 200M parameters). Code not public.
  - Neurospin XPDNet: unrolls Chambolle-Pock for 25 iterations and uses a multi-level wavelet CNN as the regularizer. Coil sensitivities come from a U-Net-refined center estimate. Loss is L1/MS-SSIM (98% MS-SSIM). Code: https://github.com/zaccharieramzi/fastmri-reproducible-benchmark
  - ATB Joint-ICNet: a 10-iteration unrolled model with U-Nets and dual-domain (KIKI-style) processing; SSIM loss.
  - MRRecon Momentum_DIHN: unrolled Nesterov momentum with a hierarchical CNN; ensembles several hyperparameter settings for the Transfer track.
  - Organizers: "cascaded models with a data fidelity term and CNN regularization continue to dominate". A bigger model was not always better. On the Transfer track, many models failed on GE data because of missing frequency oversampling and a different FLAIR contrast.
- Sources: https://pmc.ncbi.nlm.nih.gov/articles/PMC7719611/ (Tables of rankings, §3.1, Discussion); https://pmc.ncbi.nlm.nih.gov/articles/PMC8428775/ (§finalist model descriptions, Table IV, Discussion).

## 3. Learn2Reg (MICCAI 2020/2021 registration)
- Results paper: Hering et al., Learn2Reg, IEEE TMI 2022; arXiv version: https://ar5iv.labs.arxiv.org/html/2112.04489 ; code: https://github.com/MDL-UzL/L2R
- Winners: ConvexAdam ranked 1st overall and won Abdomen CT-CT and Abdomen MR-CT. LapIRN was 2nd overall (best on Hippocampus MR and OASIS). MEVIS was 3rd overall. corrField was 4th overall and won CuRIOUS and Lung CT, the best method for intra-patient registration.
- Strategies:
  - ConvexAdam (https://github.com/multimodallearning/ConvexAdam): decouples learned semantic features from classical optimization. It runs a single-level dense discretized displacement correlation with a large capture range, solved by convex global optimization, then a local instance refinement with Adam. It uses MIND similarity, diffusion regularization and an inverse-consistency constraint. For inter-patient tasks it swaps in learned, label-supervised feature representations. GPU optimization takes a few seconds per 3D registration. The paper calls training a segmentation network and using its outputs in the registration cost function a "successful strategy for inter patient registration".
  - LapIRN (https://github.com/cwmok/Conditional_LapIRN): Laplacian-pyramid registration networks; the 2021 version adds a conditional module for the regularization hyperparameter. It is mostly a feed-forward CNN, with instance optimization only for CuRIOUS and Lung CT.
  - corrField: non-learning; sparse correspondences on Förstner keypoints with message passing on a minimum spanning tree, using MIND-SSC features.
  - Multimodal (MR-CT): "a multimodal distance metric, as used by most participants, is essential". Label supervision helped mainly inter-patient tasks; a Dice loss on some structures can overfit them in MR-CT.
- Sources: the ar5iv link (method descriptions, §results per task, discussion).

## 4. EMDataBank CTF Estimation Challenge (2015)
- Results paper: Marabini et al., J Struct Biol 190:348–359 (2015), doi:10.1016/j.jsb.2015.04.003. Data: http://i2pc.cnb.csic.es/3dembenchmark/LoadCtfInformation.htm
- Winners: this was a benchmark with anonymous uploads, ranked against a consensus of the participants, not a contest with declared winners. CTFFIND3 (upload 287) was the top-ranked upload for all experimental datasets and for Pool 1 (datasets 3, 4, 5, 7). For Pool 2 (datasets 1, 2, 6) it was statistically indistinguishable from Appion (upload 310). The University of Delft software (upload 337) ranked top on the synthetic dataset but low on experimental data. Conclusion: "CTFFIND3 consistently excels, except ... for the synthetic data set."
- Strategies: the paper does not describe the algorithms of the top uploads in the text I reviewed. No ML methods appear. Only outcome-level observations are given.
- Sources: local PDF text in /workspace/hf44/src_sci/ctf.txt (§3.4, Table 2, conclusions).

## 5. DIC Challenge 2.0 and deep-learning DIC
- DIC Challenge 2.0: Reu et al., Exp Mech (2022), doi:10.1007/s11340-021-00806-6. Images: https://sem.org/dicchallenge/
  - No winners: "Rather than functioning as a competition, it has always been the mission of the DIC Challenge board to encourage a healthy code development environment". Codes are anonymized (Local.Affine.A, Global.A, ...). The paper compares the noise vs spatial-resolution trade-off through the Metrological Efficiency Indicator (MEI). It notes that one affine local code performs "as well as quadratic kinematics", possibly because of post-processing such as deconvolution.
- StrainNet: Boukhtache et al., "When Deep Learning Meets Digital Image Correlation", Opt Lasers Eng 136:106308 (2021), doi:10.1016/j.optlaseng.2020.106308. Code/data: github.com/DreamIP/StrainNet
  - Strategies:
    - Starts from optical-flow CNNs. Fine-tuning FlowNetS/FlowNetC/LiteFlowNet was not enough, so the authors enhanced FlowNetS by adding decoder levels to reach full (StrainNet-f) or half (StrainNet-h) resolution output.
    - Loss: a weighted sum of the average endpoint error at each decoder level.
    - The synthetic speckle dataset matters most. Dataset 2.0 uses random displacement regions from 4×4 to 128×128 px, bicubic interpolation and DIC-Challenge-like heteroscedastic noise.
    - Accuracy is similar to DIC, with a much shorter computing time (GPU). The limitation is displacements larger than one pixel.
- Sources: local PDFs /workspace/hf44/src_sci/dic2.txt and strainnet.txt.

## 6. Open Catalyst Challenge (NeurIPS 2021 / 2022 / 2023)
- 2021 report: Das et al., PMLR 176:29–40 (2022): https://proceedings.mlr.press/v176/das22a.html
  - Winner: Microsoft Research Asia, Graphormer, energy MAE 0.5474 eV (14.6% better than the GemNet-dT baseline). 2nd: Innopolis AI (CatGNNs). All teams entered the IS2RE-only track.
  - Graphormer: a 48-layer Transformer with parameters shared across each 12-layer block. Gaussian-kernel spatial encoding; centrality encoding is the sum of spatial encodings. The output attention is projected to x/y/z for equivariance. Code: github.com/microsoft/Graphormer
  - Innopolis CatGNNs: message-passing GNNs (EdgeUpdateNet, OFMNet, a DimeNet++ variant) with physics-informed edge attributes (Coulomb, Ewald, sine matrices) and orbital-field-matrix node features. Code: github.com/AI4Materials-lab/catgnns
- 2022: I found no official results paper. Team sources: https://www.thepaper.cn/newsDetail_forward_21209140 and http://ai.ruc.edu.cn/xwgg/xyxw/20221219001.html
  - Winner: team TTRC (Tencent AI Lab, Renmin Univ., Tsinghua, CUHK), "GeoEnsemble", 0.396 eV, reported as 27.6% better than the 2021 best.
  - GMN-OC: an O(3)-equivariant message-passing GNN derived from GMN (ICLR 2022), plus a global shared representation module and a multi-head memory optimization.
  - Training: pretrain-finetune and multi-task learning over the IS2RE and S2EF (force) data, mixed precision.
  - Ensemble of GMN-OC, SCN and GemNet.
- 2023: the task changed to predicting the global-minimum adsorption energy. The NeurIPS 2023 competition overview says "the winners were team CausalAI from the University of Adelaide": https://joltml.com/neurips-2023/competitions/ . Challenge proposal: https://neurips.cc/virtual/2023/competition/66588
  - Winner talk: "Energy-focused finetuning for open Catalyst Challenge" (Li, Zhang, van den Hengel, Shi): https://slideslive.com/39015004/energyfocused-finetuning-for-open-catalyst-challenge (not recorded; no details available). The winner's LinkedIn post mentions an "Energy Focused Model". I found no paper, so the winner's strategy is NOT verified.
  - Related team talk, placement unknown: "The Italian Job" (IIT Genoa), https://pietronvll.github.io/talks/Nov23_OCP_Challenge.pdf
    - Candidate configurations are searched with constrained BFGS and minima hopping, using Hookean constraints built from a covalent-radii contact matrix to prevent dissociation, desorption or reconstruction.
    - Energies are estimated by averaging EquiformerV2, GemNet-OC and eSCN.
    - Configurations where the spread of the models' predictions exceeds 0.1 eV are filtered out.
    - The lowest minimum is taken.
    - On their validation set, the share of configurations within 0.1 eV of DFT went from 75.1% (EquiformerV2) to 92.4% after ensembling plus filtering.

## 7. NeurIPS 2020 Black-Box Optimization Challenge
- Results paper: Turner et al., PMLR 133:3–26 (2021). Local copy: /workspace/hf44/src_sci/bbo.pdf
- Winners: 1st Huawei Noah's Ark Lab (HEBO, score 93.519); 2nd NVIDIA RAPIDS.AI (92.928). AutoML.org would have been 3rd (92.551) after fixing a bug. Then JetBrains Research, Duxiaoman DI, Optuna.
- Strategies:
  - All top-10 methods used some form of ensembling: multiple surrogates, multiple acquisition functions or whole optimizers.
  - HEBO (https://arxiv.org/abs/2012.03826, code https://github.com/huawei-noah/HEBO): non-linear input and output warping for non-stationarity and heteroscedasticity. It combines several acquisition functions in a multi-objective scheme and picks suggestions from the Pareto front.
  - NVIDIA RAPIDS.AI: an unaltered open-source ensemble that takes 50% of its suggestions from TuRBO and 50% from Scikit-Optimize. It scored 92.928, versus 88.921 for TuRBO alone and 88.085 for Scikit-Optimize alone, mainly by avoiding cases where one optimizer stalls.
  - Six of the top 10 used TuRBO (trust regions). JetBrains combined TuRBO with k-means partitioning. Some teams switched to differential evolution in the final batches. Optuna adapted the trust-region size for discrete parameters.
  - Teams used the feedback leaderboard to tune their meta-parameters.
- Sources: the BBO report (Table 2, §4.4–4.7); the HEBO abstract.

## 8. ICCAD 2013 CAD Contest, Problem C: Mask Optimization (inverse lithography / OPC)
- Contest slides with winners: local /workspace/hf44/src_sci/iccad2013.pdf. Contest paper: Banerjee, Li, Nassif, "ICCAD-2013 CAD contest in mask optimization and benchmark suite", ICCAD 2013.
- Winners: 1st cada080 "Dawn" (CUHK: Jian Kuang, Wing-Kai Chow, Kwun Ping Lai, E. F. Y. Young); 2nd cada045 "UTOPC" (UT Austin: Gao, Bei Yu, Xu, Pan); 3rd cada039 "NTUopc" (NTU).
- Winner strategies: I found no public writeup of the winning method. Related papers by the same groups:
  - MOSAIC (Gao et al.), which the MOSAIC abstract describes as the 2nd-place team: ILT with process-window awareness. It reports beating the 1st-place contest winner by 7% (fast) and 11% (exact). Local copy: src_sci/mosaic.pdf.
  - Kuang, Chow & Young, "A Robust Approach for Process Variation Aware Mask Optimization", DATE 2015 (local src_sci/date2015.pdf). Three-stage edge-based flow: adaptive corner fragmentation, rule-based SRAF insertion, intensity-difference optimization (first iterations at defocus), EPE minimization with a gradually tightened limit, then PVBand optimization.
- ML methods benchmarked on the ICCAD13 suite (these are later papers, not contest entries):
  - GAN-OPC: Yang et al., IEEE TCAD 39(10), 2020, doi:10.1109/TCAD.2019.2939329. A GAN learns the target-to-mask mapping, with ILT-guided generator pretraining, a U-Net generator and sub-pixel upsampling. The GAN output is refined by an ILT engine. Reported: about 9% lower L2 error, and more than 50% less runtime on average because ILT converges earlier. PVB was only comparable.
  - Neural-ILT: Jiang et al., ICCAD 2020, doi:10.1145/3400302.3415704. A U-Net predicts the mask and a differentiable CUDA lithography simulator supplies the ILT gradients, with a mask-complexity loss. Reported: 30–70× turnaround speedup with comparable printability.

## 9. LightMyCells challenge (ISBI 2024; transmitted light → fluorescence)
- Results: https://lightmycells.grand-challenge.org/results/
- Winners: 1st tle1302 (modified VQGAN); 2nd eternalaudrey ("Bag of experts (UNet and UNETR with ViT encoder)"); 3rd IWM (modified RUNet).
- 1st place strategies (repo https://github.com/trangle1302/lmc_GenCellPaint ; paper Le & Lundberg, bioRxiv 2024, doi:10.1101/2024.05.31.596710):
  - A simplified VQGAN (no transformer) based on the Stable Diffusion codebase: encoder, vector quantizer, and a decoder 1.5× larger than the encoder. Loss = L1 pixel + codebook + discriminator.
  - The ImageNet LPIPS perceptual loss is dropped so the model can take arbitrary input and output channels.
  - One model per organelle. Organelle-specific models beat a combined model on JUMP CellPaint.
  - Preprocessing: 2–99.8 percentile normalization; flips, 90° rotations, random crop/resize (70–95%); 256×256 input.
  - Actin had only 27 training images, so the Actin model was pretrained on JUMP (BF2 → AGP) and then fine-tuned with 1/5 of JUMP plus LMC.
  - The authors tried latent diffusion, but it was worse than the per-organelle models on this dataset.
- 2nd place (repo https://github.com/MMV-Lab/LightMyCells): a ViT-B encoder initialized from MAE pretraining, the Lion optimizer and a cosine warm-restart schedule. It mixes models trained on all modalities with models trained per modality (actin and mitochondria use the all-modality models; nucleus and tubulin use the per-modality models).
- 3rd place: repo https://github.com/MWod/LightMyCells (pipeline figure only; no method text).
- Organizers: the top methods after the winner were modified U-Nets (CNN or ViT encoders); lower ranks used Pix2pix/U-Net with or without GAN.

## 10. MVTec AD benchmark and the VAND challenge (CVPR 2023)
- MVTec AD is a benchmark, not a competition, so it has no "winners".
  - PatchCore: Roth et al., CVPR 2022, https://arxiv.org/abs/2106.08265 ; code https://github.com/amazon-research/patchcore-inspection
    - ImageNet-pretrained backbone features (no training on the target data).
    - A memory bank of neighbourhood-aggregated (locally aware) patch features.
    - Greedy coreset subsampling keeps 1–25% of the bank with almost no loss.
    - Locally aware patch scoring; the image score is the maximum patch score.
    - Up to 99.6% image AUROC on MVTec AD.
  - MVTec AD 2 (2025, https://arxiv.org/abs/2503.21622) reports mean AU-PRO on the original MVTec AD of RD++ 95.0, RD 93.9, EfficientAD 93.5, PatchCore 92.7, MSFlow 91.2, DSR 90.8 and SimpleNet 89.6. On MVTec AD 2, EfficientAD is best at 58.7. This shows the original benchmark is close to saturated for segmentation.
- VAND 2023: https://sites.google.com/view/vand-cvpr23/challenge
  - Zero-shot winner: April-GAN (Zhejiang Univ. / Tencent Youtu). Runner-up: SegmentAnyAnomaly.
    - Report: https://arxiv.org/abs/2305.17382 ; code https://github.com/ByChelsea/VAND-APRIL-GAN
    - Frozen CLIP ViT-L/14. The layers are split into 4 stages, and one trained linear layer per stage maps patch features into the joint image-text space.
    - Anomaly maps are the summed softmax similarities to ensembled normal/abnormal text prompts.
    - The linear layers are trained with focal + dice loss on MVTec AD test masks. Augmentation: with 20% probability, four same-category images are concatenated.
    - Few-shot: adds multi-stage memory banks of reference features.
  - Few-shot winner: Scortex, "Optimizing PatchCore for Few/many-shot AD", https://arxiv.org/abs/2307.10792 ; code https://github.com/scortexio/patchcore-few-shot
    - Keeps PatchCore and tunes its hyperparameters. The feature extractor and input resolution matter most; WideResNet50 and anti-aliased WideResNet50 beat ConvNeXt and EfficientNet.
    - Image augmentations help only when chosen with domain knowledge.
    - Coreset subsampling does not change accuracy but shrinks the memory bank.
- Sources: the URLs above.
