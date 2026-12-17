# Teammate review sheet · Task 3.19 (When to stop SEM imaging)

**Status:** Code, frozen full-HCCI predictions, the executed notebook, the 124-pair decision trace and the 2-page paper draft (`paper/main.pdf`, real HCCI SEM thumbnails) are ready for review. Video is paused until Fabijan and Lovro review this. An independent AI review of the first package found real problems; this sheet reflects the corrected story.

## What the task asks
Given paired quick (low-dwell) and slow (high-dwell) SEM images of high-chromium cast iron (HCCI), estimate the carbide area fraction and decide **sequentially** whether to accept the quick scan, pay for the slow scan, or abstain when error may exceed **5 percentage points (pp)**.

## What we did
1. **4-U-Net ensemble** (2 ResNet34 + 2 EfficientNet-B3, ImageNet-pretrained) trained on 2 of the 3 steel states, evaluated on the held-out third state.
2. **Sequential stopping rule** from model + multi-zoom disagreement `S0`: a non-negative line `a + b * S0`, fitted only on inner training-state splits, predicts error; quick risk > 5 pp -> take slow BSE; final risk > 5 pp -> abstain.
3. **Frozen, pre-registered test** (`PLAN.md`, `PLAN_sha1.txt`) on all 124 unused BSE quick/slow pairs, zero retraining or tuning. All 774 images share only **12 distinct masks**, so there are NO new regions, specimens or alloys: only new microscopes (4), voltages (5/10/20 kV) and detectors.

## Main result (124 unused BSE pairs of the SAME 12 regions; no new samples)
| Policy | MAE pp | Answered | Wrong / accepted | Wrong / all | Cost M µs |
|---|---:|---:|---:|---:|---:|
| Training mean (training folds only) | 14.17 | 100% | 124/124 | 100% | 0 |
| Always quick | 5.12 | 100% | 37/124 (30%) | 29.8% | 0.80 |
| Random, same slow count (expected) | 4.78 | 75% | 25.9/93 (28%) | 20.9% | 4.96 |
| *Post-hoc:* slow at 5 kV, quick otherwise | 3.18 | 100% | 24/124 (19%) | 19.4% | 4.90 |
| **Our frozen rule** | **3.32 (CI 2.1–4.5)** | **75%** | **17/93 (18%, CI 9–29%)** | 13.7% | **5.11** |
| Always slow | 2.83 | 100% | 21/124 (17%) | 16.9% | 12.26 |

Beats random with the same slow count by −1.46 pp (CI −2.88 to −0.34, region-exchange p = 0.037; reviewer-reported within-state p = 0.237, not reproduced; within-state difference −1.24 pp). Averaged over the 3 specimens the rule's wrong share of accepted answers is 21.9% (AsCast 33%, 0h 14%, 9h 18%). IoU over accepted pairs only: 0.75 / 0.81 / 0.84 (quick / rule / slow), not comparable across policies with different coverage (the rule's 0.81 covers the 93 accepted pairs, quick and slow all 124). *Earlier 12-region check (Helios NanoLab 10 kV only, shown only beside this):* 1.68 pp, 10/12 answered, 0 wrong of 10.

## What changed after review (please read)
- **The rule is not better than a free baseline.** After seeing the results we tried "slow at 5 kV, quick otherwise" (post-hoc, voltage from the file header only): 3.18 pp, 100% answered, 4.90 M µs, 24/124 wrong. It matches the rule on error and cost and answers every pair. If nothing were refused the rule would score 3.82 pp. The rule's only remaining edge is **abstaining** (17 wrong answers vs 24, with 31 pairs refused); per accepted answer it is no safer (18% vs 19%). "Beats equal-cost random" was too easy a bar.
- **Random's cost corrected:** the equal-slow-count random baseline costs 4.96 M µs, not 5.11. "0 of 20,000 random draws as good" is dropped: those draws permute pairs, not regions; only the region-exchange p = 0.037 counts (reviewer-reported within-state p = 0.237, not reproduced).
- **Training mean computed properly** (training folds only): 14.17 pp pooled, all 124 wrong.

## What failed, and why
- **Safety FAILED (Q1a):** 17 of 93 accepted (18.3%) are > 5 pp wrong against our 5% limit. 16 of 17 came straight from the quick scan; **12 of 17 at 5 kV**; 8 of 17 on VEGA3.
- **Mechanism 1, unstable gate:** the per-specimen slopes are 2.72, 0.58 and 0.21 (12.9×), so an upgrade needs S0 above 1.6, 6.3 or 18.1 pp. 30 of 31 refusals and 35 of 45 upgrades land on AsCast (coverage 29%) while the other two specimens accept large errors. Raw S0 warns better than the fitted risk (AUC 0.71 vs 0.64 for errors > 3 pp).
- **Mechanism 2, shared blind spot:** at 5 kV three Q980_0h_WC overviews (reference 21.8–26.5%) were predicted 0.0–1.8% by all four networks, so S0 stayed 0.03–2.2 pp and 20–26 pp errors were accepted. Post-hoc idea only: the BSE-vs-SE quick disagreement has AUC 0.82 for these errors (123 pairs); no rule was built on it.
- **Upgrades:** of 45 slow scans, 20 helped, 21 were wasted (quick already within 5 pp) and 4 hurt; 18 of 31 refusals were unneeded.
- **Familiarity (`S7`, Q2) failed to fix the rule:** AUC 0.71 for quick errors > 3 pp (not better than S0 0.64), 0.62 without the 3 regions that inspired it, 0.60 for > 5 pp, and 5 kV looks as familiar (0.89) as 10 kV (0.90).
- **Reference masks (Q3):** not systematically too wide (mean −2.82 pp, 2/12 positive).

## Weakest points we know of
1. **No new samples:** 124 pairs come from only 12 regions of 3 states of one alloy (3 specimens). Region-exchange p = 0.037 is modest evidence; the reviewer-reported within-state p = 0.237 was not reproduced here.
2. **Two post-hoc findings** (the 5 kV baseline, the BSE-vs-SE check) were found after seeing the results; neither is a pre-registered result. "2 of 44 wrong without 5 kV and VEGA3" is post-hoc too.
3. **The earlier 12-region rule was not blind:** `S0` and the 5 pp gate were chosen after seeing those errors.
4. **Proxy cost and masks:** cost = dwell × pixels (no overhead, no dose); masks are approximate.
5. **Reviewer-reported, not re-computed here:** a within-state region-exchange test (p = 0.237) and a macro-specimen version (p = 0.051) suggest the p = 0.037 mostly separates AsCast from the rest; we only report p = 0.037 and the within-state difference.

## Questions for the reviewer (Fabijan / Lovro)
1. Does the framing "strong in-domain segmenter + a pre-registered stress test showing exactly where ensemble-disagreement stopping fails" read as a strong submission now that the free 5 kV baseline is in the main table?
2. Should the paper lead with the post-hoc baseline in the abstract, or only in Results?
3. We did not re-run Kazimi's Otsu/fitted starter on all 124 pairs (only the 12-region numbers are cited). Is the training-mean row enough?
4. Should the Q3 mask diagnostic shrink to one sentence so the failure analysis has room?
