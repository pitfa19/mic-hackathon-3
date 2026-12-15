# Scout S4: LLM decision forensics (task 1.3) and the PRH question

S4, 2026-12-15, on the mini. Methods m-S4-01 to m-S4-13 are in `methods.jsonl`. All numbers below are feasibility probes, not `results.jsonl` entries. Reproduce them with `cd llm-ml && ../.venv-shared/bin/python t13_s4_probe.py` (about 2 min).

## Bottom line

- Best bet for 1.3: the task author's own model family (m-S4-01) plus two cheap fixes the baseline lacks. The fixes are (a) the paper's 16 patch descriptors and (b) a per-slot position-bias term. Then add drifting weights (m-S4-01 continuous filter) or a set-aware TabPFN (m-S4-02). Probe: the 16 descriptors alone lift GPT top-1 from 32.8% to 35.8% and sims from 60.6% to 70.9% (same clogit, same 5-fold CV, mean of 2 seeds). Expected after all fixes: GPT about 36 to 40%, sims 80% or more. One GPT trace has n=100, so the standard error is about 2.7 points on the pooled 300 decisions. Report NLL as well, not only top-1.
- PRH: `prh13.py` does not yet answer "which representation explains GPT". Its backbone choice-accuracy differences are within noise, and its agreement table compares backbones with each other, not with GPT. The clean experiment is below.

## Data and provenance (verified)

- `llm-ml/t13/data/` was empty. S4 downloaded the organisers' Drive folder (from the starter notebook) with gdown and put the 11 files there (38 MB, gitignored). Files: 3 GPT traces, 7 simulated traces (sim 0 to 6, the notebook lists 8) and `scan_main_0000.ibw`.
- The task author's paper and repo are public: arXiv:2611.29814 and https://github.com/kbarakati/infer-microscopy-objectives (commit acdc03f, 2026-11-22). They have the same image, the same protocol and saved result tables. md5 matches: hackathon `gpt_decision_trace_1` = repo `gpt_1.pkl`, `gpt_decision_trace_0` = `gpt_2.pkl`. `gpt_decision_trace_2` and all sims are not in the repo. The sims reuse the GPT candidate sets (same index-feature statistics as gpt_0).
- The sims' `score` field is 1.0 at every step, so it carries no information.
- The paper's held-out numbers on the overlapping traces: Linear16 top-1 is 50% on gpt_1 and 15% on gpt_2, with n=20 each, seeded 80/20 split (`results/stationary_heldout_metrics.csv`). On the GPT 1+2 concatenation, chronological test top-1 is stationary 1.7%, HMM 15%, continuous 25% (`temporal_gpt_concatenation_metrics.csv`). Do not compare these directly with our 5-fold numbers.

## Forensic findings from the probe (cheap, interpretable, judge-friendly)

1. **The three GPT traces follow different policies.** gpt_0 and gpt_1 saw identical candidate sets at every step but picked the same patch at only 1 of 100 steps. Two runs of any one history-free stochastic policy would agree at least 5% of the time in expectation, because the sum of p_i^2 is at least 1/20. So P(1 or fewer agreements) is at most 0.037. Either the prompts or objectives differed, or GPT conditions on its own path. This fits the baseline's 1 to 11% cross-trace transfer and the paper treating GPT 1 and GPT 2 as two regimes in its HMM. Consequence: fit one model per trace, and never pool GPT traces without a trace or state term.
2. **Position bias.** Pooled over 300 GPT picks, the chosen slot is not uniform (chi2 p=0.002). Slots 10 to 19 got 185 picks and slots 0 to 9 got 116. Slot 15 is the top pick in all three traces. The slot index does not correlate with patch content (all |Spearman| ≤ 0.05), so this is a real order effect. One 2026 study finds position bias fades in larger and thinking models (m-S4-10, arXiv:2610.22807), so the effect is also a weak hint about the GPT setup. Model it with 20 shrunk per-slot offsets. Separate it from content with a within-step permutation test (m-S4-11).
3. **History matters for GPT.** The best single rule in gpt_0 and gpt_2 is "near already-visited sites" (−dist_nearest_visited, 32% and 36% in-sample). The selected patch has mean rank 13 to 16 of 19 for closeness to the visited set, but about 10 for closeness to the previous pick. GPT revisits neighbourhoods, not the last step.
4. **The sims are mostly simple rules, and the baseline clogit underfits them.** sim_0 is "brightest" (99% with 1 rule vs 83% clogit). sim_1 is "darkest" (99% vs 85%). sim_2 is −std − grad_energy (96% in-sample, 2 rules). sims 4 to 6 mix image terms with −dist_nearest_visited. A sparse rule search (m-S4-13) or an L1 clogit should take sims from 61% to about 85% or more. That would show the method recovers known objectives, which the judges ask for.

## Task 1.3: top methods

| # | method | sketch | expected vs baseline (GPT 31.7%, sim 61.0%) |
|---|---|---|---|
| 1 | m-S4-01 author model family + fixes | Features: 16 descriptors (paper list, in `t13_s4_probe.py: desc16`), the baseline's history features (x, y, dprev, dnear) and 20 per-slot offsets with an L2 penalty. Fit a conditional logit per trace, then the continuous drifting-weight filter (process variance chosen on a chronological validation window) and a K=1..3 HMM. Score by top-1 and NLL in two protocols: the baseline's 5-fold (comparable) and prequential (train on steps before t, predict t, which matches "only information available before the decision"). | GPT +3 points measured from descriptors alone, +1 to 2 more expected from slot offsets. Drift: the paper shows +5 points chronological mean. Sims about 71% measured, 80% or more with sparsity. |
| 2 | m-S4-02 set-aware TabPFN (TabPFN from m-S6-04) | One row per (step, candidate), with raw features + within-step z-scores and ranks + slot + history. Target is chosen. Per step, take the argmax of P(chosen). Fit per trace in-context, 80 train steps (1600 rows). | Nonlinear and interaction-aware for the 100-decisions-per-trace regime the paper targets. Likely the top raw accuracy but less interpretable. Pair it with #1 for the explanation. |
| 3 | m-S4-13 + m-S4-12 interpretable reward search | (a) Formula search: an LLM proposes closed-form rewards over descriptors and history, each scored by inner-CV choice NLL, and the Pareto front of complexity vs NLL is kept. (b) SAE concepts: features from the best frozen backbone (see PRH) → SAE with about 32 sparse units → L1 clogit → name the 2 to 5 chosen units by showing their top patches. | Sims at or near the rule ceiling (95% or more on sim 0 to 2). This is the "interpretable mathematical reward function" deliverable. Accuracy on GPT is about #1. |

Also usable: the equivariant set utility (m-S4-03) for context effects (odd-one-out), and debiased CIs on reward coefficients (m-S4-04), which replace the baseline's uncertainty-free full-data weights.

Ceiling: there is no repeated-history GPT rerun, so the true noise ceiling cannot be measured. Proxy: give HMM/drift models the GPT trace and check that held-out NLL stops improving. Also quote the sims, whose rules are deterministic, as a recoverability check. Report top-3 (baseline clogit top-3 is computed in `t13_baseline.py`) next to top-1.

Leakage rules for P6: standardise and PCA on training steps only (or on label-free image crops). History features use only earlier picks, as in `build()`. Do not use `position` or `selected_patch` of the current step. Do not tune on the test fold. Pick hyperparameters in an inner loop.

## What `llm-ml/prh13.py` does and what it measured

What it does: it reuses the baseline loader. Each candidate gets 4 spatial and history features (x, y, distance to previous pick, distance to nearest visited site). It then fits a conditional logit with 5-fold CV over steps, per trace, for 5 feature sets: spatial only, hand (9) + spatial, raw pixels, ResNet18-ImageNet and random-init ResNet18. Each set is PCA-16 + spatial, with patches upsampled to 112 px. Then, on 2000 unique patches, it computes the mutual kNN (k=10) and linear CKA between hand, pixels and the two ResNets, each minus one permutation.

Measured 2026-12-15 on the mini (628 s, log in S4 scratch). Top-1, mean over 3 GPT traces and 7 sims:

| features | GPT | sim |
|---|---|---|
| spatial only | 23.0% | 40.3% |
| hand + spatial | 29.7% | 63.3% |
| pixels PCA16 + spatial | 20.3% | 46.6% |
| ResNet18-ImageNet PCA16 + spatial | 30.7% | 56.4% |
| ResNet18-random PCA16 + spatial | 27.0% | 53.3% |

Backbone agreement (score minus a single permutation): mKNN 0.15 to 0.30 and CKA 0.18 to 0.59 between all pairs. The largest are hand vs ImageNet on mKNN (0.243) and hand vs pixels on CKA (0.594).

Reading: ImageNet features at 30.7% vs hand features at 29.7% on GPT is a 1-point gap on 300 decisions from one fold seed. That is noise, not evidence. Hand features clearly win on the sims, as expected, because the sim rules are written in hand features. Problems:
- the PCA is fit on all patches, including test steps (label-free, but transductive);
- only one seed and no paired test;
- only the last layer of one small CNN;
- no language-aligned encoder (the main PRH contrast for a GPT agent);
- the agreement table is backbone vs backbone, so it cannot say which representation matches GPT. This is exactly the gap m-S4-09 (arXiv:2610.04130) warns about: shared geometry is not shared predictive content.

## The clean PRH experiment (for P6)

Question: which frozen vision representation best explains GPT's picks, and is that different for rule-based sims? Falsifiable PRH prediction: language-aligned encoders (CLIP, SigLIP) explain GPT better than SSL or ImageNet features, and those beat pixels and random-init nets. On sims, the hand descriptors win (a crossover interaction between trace type and backbone).

1. **Backbones**, all frozen and timm (installed):
   - pixels (400-d) and the hand-16 descriptors;
   - random-init ResNet18 (architecture prior);
   - ResNet18-ImageNet;
   - DINOv2-S/14 (`vit_small_patch14_dinov2.lvd142m`, about 90 MB);
   - DINOv3-S/16 (`vit_small_patch16_dinov3.lvd1689m`, **already in the HF cache**);
   - CLIP ViT-B/16 (`vit_base_patch16_clip_224.openai`);
   - SigLIP2 B/16 (`vit_base_patch16_siglip_224.v2_webli`);
   - the author's VAE-8 trained on AFM crops (domain, label-free).

   Check each file size before download: free disk was 4.8 GB at 16:50 and the floor is 3 GB.
2. **Inputs**: patch values as given in [0,1], gray to 3 channels, bicubic to 224, then each model's own normalisation. Take features at 4 depths (25/50/75/100%).
3. **Equal capacity**: fit PCA to d=16 (and d=32 as a check) on the 56,169 sliding 20x20 crops of the AFM image. This needs no trace data, so there is no leakage, and every backbone gets the same budget.
4. **Choice model**: a conditional logit on [backbone PCA-d] + a shared nuisance block (x, y, dprev, dnear, 20 slot offsets). Backbones then compete only on content. Also run a content-only variant.
5. **Held-out protocol**: (a) prequential chronological (fit on steps before t, test t ≥ 30); (b) 5-fold blocked CV with contiguous blocks of 20 steps, so drift between neighbouring steps cannot leak. Pick the layer, d and L2 in an inner loop on training steps only, which corrects for the search over depth (m-S4-09). Use 5 fold seeds. Cross-trace transfer: train on gpt_0, test on gpt_1 (same candidates).
6. **Primary metric**: held-out NLL per decision, plus top-1 and top-3. Compare each backbone with hand-16 by a paired bootstrap over the 300 GPT decisions, with Holm correction over backbones. Claim "A explains GPT better" only if the CI on ΔNLL excludes 0.
7. **Alignment readout, secondary and null-calibrated** (m-S4-05 arXiv:2602.14486, m-S4-06 arXiv:2604.18572, m-S4-07 arXiv:2609.27252):
   - *GPT-backbone*: winner-neighbourhood purity. For each held-out winner, take the share of its k nearest training candidates in backbone space that were winners. Compare with 1000 nulls that move the winner uniformly within each step. Report a z-score at k = 1%, 2% and 5% of n.
   - *backbone-backbone*: mutual kNN (reference code `minyoungg/platonic-rep`), H0 skeleton overlap and CKA, each with a 1000-permutation null.
   - PRH test: across backbones, does consensus alignment (mean calibrated mKNN to the other backbones) correlate with the GPT ΔNLL? Use layer sweeps as in m-S4-08 (https://github.com/ExplainableML/prh-closer-look).
8. Cost: embedding 300 steps x 20 patches + 56k crops for 9 backbones is about 10 to 20 min on MPS. Choice fits take seconds each.

## Agent tasks that reuse this

- **1.8** (rank N candidate segmentations): the same choose-1-of-N structure. The conditional logit / Plackett-Luce and the set-aware TabPFN rows (m-S4-02) carry over, and so does the backbone harness from step 1 to 3.
- **1.22** (rank features, suggest where to measure next): a fitted 1.3 reward scored over all image crops is a "where next" acquisition map (the paper's spatial reward field).
- **3.12, 3.22, 3.13** (VLM/LLM agents choosing among options): position bias (finding 2) and trace-to-trace policy drift (finding 1) are the failure modes to log and control. Randomise option order and keep a per-slot offset when you analyse agent logs.
- **3.19** (accept / re-image / reject): the same discrete-choice likelihood with debiased CIs (m-S4-04).
