# What only Frane can do · task 3.19

Form deadline: **Fri 18 Dec, 05:59 Zagreb**. Team target: 04:00. Everything here is local. Nothing has been published or sent.

Already done: frozen full-HCCI test code and compact predictions, one-command replay (`reproduce.py`), paper figures (including real HCCI SEM thumbnails), table, verified references, an executed notebook, the 124-pair decision trace and per-specimen tables, a 2-page paper PDF with empty text slots, a teammate review sheet (`REVIEW.md`), and a ready export copy in `~/mic-agents/export319`.

## Your list, in order

1. **Team review first.** Send [REVIEW.md](REVIEW.md) to Fabijan and Lovro so they can check the safety-failure framing, baseline fairness, and weak spots before prose and video.
2. **Fill in the names.** `shared/submission-kit/team.json`: team name, surnames, emails, affiliations, roles. The team shares this file, so agree on it first. Then replace the `TODO` names at the top of `paper/main.tex`.
3. **Write the paper text.** Open `paper/main.tex` and replace each red `\owner{...}`. There are 6. Facts are below and also above each slot in the file. **Headline must be the 124-pair test and the 18% safety failure, and it must say that a free post-hoc baseline (slow scan at 5 kV) is about as good as the rule. Keep the earlier "0 wrong of 10" only next to it. Make no claim about new samples.**
4. **Write the description** in `submission.json`, field `description`. 500 characters at most. The paper summary can be the same text.
5. **Video (after the team review).** Skipped for now until Fabijan and Lovro finish reviewing the content. Only the empty template storyboard (`video/storyboard.md`, `video/shots.txt`) exists; no scenes, clips, voice or assembly were built, and the narration points below are for you to write. After review, build shots showing real quick vs slow SEM images and the decision, record ~300 words (`video/narration.m4a`), assemble, and upload as Unlisted titled `MIC Hackathon 3 · Task 3.19 · When to stop SEM imaging`.
6. **Check three things** nobody else can confirm:
   - The AI tools list in `submission.json`. If the team used Claude API credits, add the tag `"Claude API credits"`.
   - The list of what existed before 15 Dec 16:30 (`prior_work`).
   - Data credit: HCCI SEM dataset by Bachmann et al. (2026), Zenodo 21931379, CC BY 4.0. We redistribute only 6 tiny 150×150 preview thumbnails (for Fig. 1) and compact prediction tables with full attribution.
7. **Say yes or no to publishing.** A ready copy of the public code is in `~/mic-agents/export319`. It goes online only after your yes. Pick a licence for our code too, there is none yet.
8. **Send the form.** `python3 tools/submission.py form 3.19` prints the answers. You tick the two agreement boxes yourself.

An agent can do the steps in between: put in the links, rebuild the paper (`tectonic main.tex` from `paper/`), build the video after review, and run the check.

## Words used here

- **124 unused BSE pairs (primary test)**: quick + slow backscattered electron (BSE) pairs of the **same 12 HCCI regions** imaged on other microscopes (Helios G4, Helios NanoLab, VEGA3 XMH, Zeiss Gemini) and voltages (5, 10, 20 kV) that were never used in training or rule selection. **No new samples or alloys.**
- **Carbide fraction error (pp)**: absolute difference in percentage points between predicted and reference carbide area share.
- **Wrong accept**: an answer the rule accepts whose true error is > 5 pp. Our pre-registered safety limit was <= 5% of accepted answers (upper 95% CI <= 10%).
- **Disagreement (S0)**: how much our 4 U-Nets (2 ResNet34 + 2 EfficientNet-B3) and 3 test-time zoom scales disagree on the image already taken. A non-negative line (`a + b * S0`, fitted only on inner training-state splits) turns S0 into predicted error.
- **Familiarity (S7)**: distance in 8 thumbnail texture/quantile features to the nearest training image of the same view (tested in versions F and C).
- **Cost (M µs)**: dwell time × 1024² pixels in millions of microseconds; taking the slow image adds to the quick image.
- **Region-exchange p**: permutation test exchanging whole decision patterns across the 12 regions (the fair chance test since all 124 pairs come from 12 regions).

## Facts for each paper slot

**1. Summary and description (2-3 sentences, <= 500 chars)**
- Headline: 124 unused quick/slow BSE pairs of the SAME 12 HCCI regions across 4 SEMs and 5/10/20 kV (no new samples).
- Frozen sequential U-Net disagreement rule cuts mean error from 5.12 to 3.32 pp at 75% answered (93/124) and 5.11 vs 12.26 M µs cost for always slow, beating random with the same slow count (4.78 pp, expected cost 4.96 M µs, p = 0.037; **always add:** the reviewer reports a within-state region-exchange p = 0.237 (and 0.051 for the macro-specimen version); this was not reproduced here).
- Safety FAILED: 18% of accepted answers (17 of 93, 95% CI 9-29%) are >5 pp wrong against our 5% limit (12 of 17 at 5 kV).
- Honest comparison (post-hoc, found after seeing the results): "slow scan at 5 kV, quick otherwise" scores 3.18 pp, 100% answered, 4.90 M µs, 24 of 124 wrong (19%). The rule's remaining edge is abstaining (17 wrong answers instead of 24; 31 refused).
- Earlier 12-region check (Helios NanoLab 10 kV only, shown only beside this): 1.68 pp, 0 wrong of 10 accepted.

**2. Problem**
- Task 3.19 (Bashir Kazimi, `michack3-reliable-sem`) asks for a carbide-fraction estimator and a sequential stopping rule on quick/slow SEM pairs: accept quick, pay for slow, or abstain when error may exceed 5 pp.
- Data: HCCI SEM dataset (Bachmann et al. 2026, Zenodo 21931379, CC BY 4.0) — 774 matched image/mask pairs across 4 SEMs, 5/10/20 kV, BSE/SE/InLens, and low/high dwell.
- Scope discovered from the files: all 774 images share only **12 distinct masks** (one per region: 3 heat-treatment states × 2 scales × 2 etchants of one alloy). There are NO new specimens or alloys in the dataset.
- Starter baselines on the 12-region Helios NanoLab 10 kV subset: training mean 14.26 pp; fitted low/high 20.06 / 20.97 pp; Otsu low/high 15.67 / 14.41 pp.

**3. Approach**
- Four U-Nets (2 ImageNet-pretrained ResNet34 + 2 EfficientNet-B3 via SMP) trained on 2 steel states and tested on the held-out 3rd state (48 known Helios NanoLab 10 kV BSE/SE images). Prediction = mean hard carbide share across 4 nets × 3 zooms × 8 dihedral flips.
- Uncertainty signal S0: combined model + zoom disagreement. Predicted error `a + b * S0` fitted only on inner single-state cross-fits of the 2 training states (never touching the held-out state).
- Frozen sequential rule (`PLAN.md`, `PLAN_sha1.txt`): take quick BSE; if predicted error > 5 pp, take slow BSE; accept if final predicted error <= 5 pp, else abstain.
- Zero retraining or tuning on the 124 unused BSE pairs; all 95% CIs resample the 12 regions (10,000 draws); chance checked by region-exchange permutation (20,000 draws). The 124-pair audit adds a training-mean baseline computed from the training folds only, per-specimen rows with the equal-weight mean of 3 specimens, both wrong-stop denominators, IoU over accepted pairs, and a per-pair decision trace (`decision_trace_124.csv`).
- Also pre-registered: familiarity S7 (versions F and C) and reference-mask edge offset check (Q3).

**4. Fig. 1 caption (one sentence)**
- Three real quick/slow BSE pairs from HCCI (Zenodo 21931379, CC BY 4.0): (a) accept quick at 10 kV (err 1.7 pp), (b) upgrade rescue at 5 kV (err 22.1 -> 0.3 pp), (c) 5 kV wrong accept where all 4 U-Nets agree on 0.0% vs 21.8% reference (risk 1.4 <= 5 pp; slow would give 1.9 pp).

**5. Results, including safety failure, familiarity, and masks**
- **124 unused BSE pairs (primary, pooled):** training mean 14.17 pp (all 124 wrong); always quick 5.12 pp (37/124 = 30% wrong, cost 0.80M) -> current rule **3.32 pp** (CI 2.1-4.5; mean of 3 specimens 3.38) at **75% answered** (93/124, CI 54-94%) and cost **5.11M** vs **12.26M** for always slow (2.83 pp, 21/124 = 17% wrong). IoU over accepted pairs only: quick 0.750, rule 0.809, slow 0.843. Wrong share of all 124 pairs: rule 13.7%, quick 29.8%, slow 16.9%.
- **Beats random (Q1c PASS):** random with the same slow count and refusals scores 4.78 pp, 28% wrong, expected cost **4.96M** (not 5.11M); difference -1.46 pp (CI -2.88 to -0.34), fair region-exchange p = 0.037 (the reviewer reports a within-state region-exchange p = 0.237 (and 0.051 for the macro-specimen version); this was not reproduced here); within states -1.24 pp (CI -2.52 to -0.31); sign holds leaving out any one region. Do not quote "0 of 20,000 draws": those draws permute pairs, not regions.
- **Post-hoc baseline (found after seeing the results):** slow at 5 kV, quick otherwise: 3.18 pp, 100% answered, 24/124 wrong (19%), 4.90M, IoU 0.827. If nothing were refused the rule would score 3.82 pp. So the rule's edge is only that it abstains: 17 wrong answers vs 24, per accepted answer 18% vs 19%.
- **Per specimen (mean of 3):** rule answered 75.4%, wrong of accepted 21.9%, wrong of all 13.8%; AsCast 12/42 answered (33% of accepted wrong), Q980_0h_WC 42/42 (14%), Q980_9h_AC 39/40 (18%).
- **Decision trace:** of 45 upgrades, 20 helped, 21 were wasted (quick and slow both within 5 pp), 4 hurt. Of 31 refusals, 18 were unneeded.
- **Safety FAILED (Q1a FAIL):** **17 of 93 accepted (18.3%, CI 9.2-28.6%)** are >5 pp wrong vs our 5% limit (upper CI <= 10%). Overall Q1 plan verdict: **FAIL**.
- **Where it fails (post-hoc breakdown):** 16 of 17 wrong accepts came straight from the quick image (only 1 of 14 after slow); **12 of 17 are at 5 kV** (12 of 33 accepted there, 36%); worst are Q980_0h_WC overviews at 5 kV on Zeiss/VEGA3 (17-26 pp too low, predicted risk only 1.4-4.1 pp); VEGA3 is 8 of 17. Without 5 kV and VEGA3 (post-hoc): 2 of 44 wrong (5%), error 1.82 pp. 18 of 31 refusals would have been <= 5 pp.
- **Earlier 12 known regions (Helios NanoLab 10 kV, ONLY beside the 124-pair result):** rule 1.68 pp state-avg (1.77 pooled), 10/12 answered, **0 wrong of 10**, cost 3.91M vs always quick 2.40 pp (1 wrong) and always slow 1.62 pp (0 wrong, 10.91M).
- **Why it failed, 1 (calibration):** the gate line a + b*S0 is fitted per held-out specimen on 16 inner points; slopes 2.72 / 0.58 / 0.21 (12.9x), so an upgrade needs S0 above 1.6 / 6.3 / 18.1 pp. 30 of 31 refusals and 35 of 45 upgrades are on AsCast (coverage 29%); the other two specimens accept large errors. Raw S0 warns better than the fitted risk (AUC 0.71 vs 0.64 for errors > 3 pp, 0.79 vs 0.73 for > 5 pp). Likely cause (not tested): one very different specimen in the inner fit.
- **Why it failed, 2 (shared blind spot):** at 5 kV three Q980_0h_WC overviews (reference 21.8, 21.8, 26.5%) were predicted 1.8, 0.0 and 0.6% by the ensemble (IoU 0.07, 0.00, 0.02). All four networks agree, so S0 is only 0.03-2.2 pp and errors of 20.1, 21.8 and 26.0 pp are accepted. Their slow scans were 0.1-4.2 pp off and the SE quick images 0.7-2.2 pp off. **Post-hoc idea only (no rule built):** |BSE quick - SE quick| has AUC 0.82 for quick error > 5 pp on 123 pairs.
- **Familiarity S7 (Q2):** quick >3 pp AUC = 0.71 (CI 0.59-0.82, p = 0.008), barely over 0.70, not shown better than S0 (0.64, diff CI -0.23 to +0.38); drops to 0.62 without the 3 regions that inspired it (S0 = 0.81); for >5 pp errors AUC = 0.60; 5 kV looks as familiar (0.89) as 10 kV (0.90). Version F changed 0 decisions; version C gave 19 fewer answers, +32% cost, and higher wrong share (20%).
- **Reference masks (Q3):** NOT systematically too wide (mean -2.82 pp, CI -4.45 to -1.29, 2/12 positive). On the two Q980_9h_AC overviews, the missing 4.2-4.4 pp has matrix brightness (0.12-0.13) and lies >4 px from predicted carbide (whole patches, not rims).
- **Exploratory detectors:** SE (128 pairs) 1.58 pp (2.71 state-avg), 69% answered, 3/88 wrong (always slow 3.76); InLens (105 pairs, never in training) 3.48 pp, 68% answered, 11/71 wrong (always slow 4.57).

**6. Limits and next steps**
- **No claim about new samples:** all 774 images come from 12 regions across 3 states of one HCCI alloy Independent sample size is at most 12 regions, so p = 0.037 is modest evidence; the reviewer reports a within-state region-exchange p = 0.237 (and 0.051 for the macro-specimen version); this was not reproduced here.
- Shared bias beats ensemble disagreement: when all 4 U-Nets fail together at 5 kV, S0 predicts low error and accepts up to 26 pp errors. The per-specimen gate is also unstable (slopes differ 12.9x).
- The "slow at 5 kV" baseline and the BSE-vs-SE check were found after seeing the results; neither is a pre-registered result.
- "2 of 44 wrong without 5 kV and VEGA3" is post-hoc, not proven safe.
- Cost is dwell × pixels (not real acquisition time or electron dose); IoU is not the stopping objective; masks are approximate.
- Recommendation: treat the rule as "cheaper and better than chance, not a safety guarantee"; take the slow scan at 5 kV (post-hoc, untested prospectively); do not add familiarity S7.
- Settling test: paired quick/slow SEM images on genuinely new steel specimens and alloys.

## Video narration (after the team review)

Video work is paused pending Fabijan and Lovro's review of [REVIEW.md](REVIEW.md). Once approved, build shots showing real quick vs slow HCCI SEM images and the decision rule, and record ~300 words (~2:00). Points to cover, all from the numbers above: task and scope (124 pairs, same 12 regions, no new samples); the 4-U-Net disagreement rule and its result (5.12 -> 3.32 pp, 75% answered, cost 5.11 vs 12.26M, beats random with the same slow count); **safety failed (18% wrong vs 5% limit, 12/17 at 5 kV)**; **a free post-hoc rule, slow scan at 5 kV, scores 3.18 pp at 100% answered for 4.90M, so the rule's real edge is abstaining**; why it failed (gate slopes differ 12.9x; all four networks agree on about 0% carbide at 5 kV); familiarity did not help; next step is the prospective 5 kV test on new specimens.
