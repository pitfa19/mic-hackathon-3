# What only Frane can do · task 3.19

Form deadline: **Fri 18 Dec, 05:59 Zagreb**. Team target: 04:00. Everything here is local. Nothing has been published or sent.

Already done: frozen full-HCCI test code and compact predictions, one-command replay (`reproduce.py`), paper figures (including real HCCI SEM thumbnails), table, verified references, a 2-page paper PDF with empty text slots, a teammate review sheet (`REVIEW.md`), and a ready export copy in `~/mic-agents/export319`.

## Your list, in order

1. **Team review first.** Send [REVIEW.md](REVIEW.md) to Fabijan and Lovro so they can check the safety-failure framing, baseline fairness, and weak spots before prose and video.
2. **Fill in the names.** `shared/submission-kit/team.json`: team name, surnames, emails, affiliations, roles. The team shares this file, so agree on it first. Then replace the `TODO` names at the top of `paper/main.tex`.
3. **Write the paper text.** Open `paper/main.tex` and replace each red `\owner{...}`. There are 6. Facts are below and also above each slot in the file. **Headline must be the 124-pair test and the 18% safety failure; keep the earlier "0 wrong of 10" only next to it. Make no claim about new samples.**
4. **Write the description** in `submission.json`, field `description`. 500 characters at most. The paper summary can be the same text.
5. **Video (after the team review).** Skipped for now until Fabijan and Lovro finish reviewing the content. No storyboard, scenes, voice, or assembly were built yet. After review, build shots showing real quick vs slow SEM images and the decision, record ~300 words (`video/narration.m4a`), assemble, and upload as Unlisted titled `MIC Hackathon 3 · Task 3.19 · When to stop SEM imaging`.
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
- Frozen sequential U-Net disagreement rule cuts mean error from 5.12 to 3.32 pp at 75% answered (93/124) and 5.11 vs 12.26 M µs cost for always slow, beating equal-cost random (4.78 pp, p = 0.037).
- Safety FAILED: 18% of accepted answers (17 of 93, 95% CI 9-29%) are >5 pp wrong against our 5% limit (12 of 17 at 5 kV).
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
- Zero retraining or tuning on the 124 unused BSE pairs; all 95% CIs resample the 12 regions (10,000 draws); chance checked by region-exchange permutation (20,000 draws).
- Also pre-registered: familiarity S7 (versions F and C) and reference-mask edge offset check (Q3).

**4. Fig. 1 caption (one sentence)**
- Three real quick/slow BSE pairs from HCCI (Zenodo 21931379, CC BY 4.0): (a) accept quick at 10 kV (err 1.7 pp), (b) upgrade rescue at 5 kV (err 22.1 -> 0.3 pp), (c) 5 kV wrong accept where all 4 U-Nets agree on 0.0% vs 21.8% reference (risk 1.4 <= 5 pp; slow would give 1.9 pp).

**5. Results, including safety failure, familiarity, and masks**
- **124 unused BSE pairs (primary):** always quick 5.12 pp (37/124 = 30% wrong, cost 0.80M) -> current rule **3.32 pp** (CI 2.1-4.5; state-avg 3.38) at **75% answered** (93/124, CI 54-94%) and cost **5.11M** vs **12.26M** for always slow (2.83 pp, 21/124 = 17% wrong; rule vs slow diff +0.49 pp, CI -0.9 to +1.8).
- **Beats random (Q1c PASS):** 1.46 pp lower than equal-cost random (4.78 pp, CI -2.88 to -0.34, 0/20,000 draws as good; fair region-exchange p = 0.037; beats random within states by -1.24 pp, CI -2.52 to -0.31; sign holds leaving out any one region).
- **Safety FAILED (Q1a FAIL):** **17 of 93 accepted (18.3%, CI 9.2-28.6%)** are >5 pp wrong vs our 5% limit (upper CI <= 10%). Overall Q1 plan verdict: **FAIL**.
- **Where it fails (post-hoc):** 16 of 17 wrong accepts came straight from the quick image (only 1 of 14 after slow); **12 of 17 are at 5 kV** (12 of 33 accepted there, 36%); worst are Q980_0h_WC overviews at 5 kV on Zeiss/VEGA3 (17-26 pp too low, predicted risk only 1.4-4.1 pp); VEGA3 is 8 of 17. Without 5 kV and VEGA3 (post-hoc): 2 of 44 wrong (5%), error 1.82 pp. 18 of 31 refusals would have been <= 5 pp.
- **Earlier 12 known regions (Helios NanoLab 10 kV, ONLY beside the 124-pair result):** rule 1.68 pp state-avg (1.77 pooled), 10/12 answered, **0 wrong of 10**, cost 3.91M vs always quick 2.40 pp (1 wrong) and always slow 1.62 pp (0 wrong, 10.91M).
- **Familiarity S7 (Q2):** quick >3 pp AUC = 0.71 (CI 0.59-0.82, p = 0.008), barely over 0.70, not shown better than S0 (0.64, diff CI -0.23 to +0.38); drops to 0.62 without the 3 regions that inspired it (S0 = 0.81); for >5 pp errors AUC = 0.60; 5 kV looks as familiar (0.89) as 10 kV (0.90). Version F changed 0 decisions; version C gave 19 fewer answers, +32% cost, and higher wrong share (20%).
- **Reference masks (Q3):** NOT systematically too wide (mean -2.82 pp, CI -4.45 to -1.29, 2/12 positive). On the two Q980_9h_AC overviews, the missing 4.2-4.4 pp has matrix brightness (0.12-0.13) and lies >4 px from predicted carbide (whole patches, not rims).
- **Exploratory detectors:** SE (128 pairs) 1.58 pp (2.71 state-avg), 69% answered, 3/88 wrong (always slow 3.76); InLens (105 pairs, never in training) 3.48 pp, 68% answered, 11/71 wrong (always slow 4.57).

**6. Limits and next steps**
- **No claim about new samples:** all 774 images come from 12 regions across 3 states of one HCCI alloy (some may be one field etched twice). Independent sample size is at most 12 regions, so p = 0.037 is modest evidence.
- Shared bias beats ensemble disagreement: when all 4 U-Nets fail together at 5 kV (or on Q980_9h_AC overviews), S0 predicts low error and accepts up to 26 pp errors.
- "2 of 44 wrong without 5 kV and VEGA3" is post-hoc, not proven safe.
- Cost is dwell × pixels (not real acquisition time or electron dose); IoU is not the stopping objective; masks are approximate.
- Recommendation: treat the rule as "cheaper and better than chance, not a safety guarantee"; gate by microscope/voltage metadata (always take slow at 5 kV, untested post-hoc idea); do not add familiarity S7.
- Settling test: paired quick/slow SEM images on genuinely new steel specimens and alloys.

## Video narration (after the team review)

Video work is paused pending Fabijan and Lovro's review of [REVIEW.md](REVIEW.md). Once approved, build shots showing real quick vs slow HCCI SEM images and the decision rule, and record ~300 words (~2:00) covering: task & scope (124 pairs, same 12 regions), 4-U-Net disagreement rule, main result (5.1 -> 3.3 pp, cost 5.1 vs 12.3M, beats random), safety failure (18% wrong vs 5% limit, 12/17 at 5 kV), familiarity failure, and no-new-samples limit.
