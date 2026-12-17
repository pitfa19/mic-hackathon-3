# Teammate review sheet · Task 3.19 (When to stop SEM imaging)

**Status:** Code, frozen full-HCCI predictions/results, and the 2-page paper draft (`paper/main.pdf`, with real HCCI SEM thumbnails) are ready for review. Video is paused until Fabijan and Lovro review this.

## What the task asks
Given paired quick (low-dwell) and slow (high-dwell) SEM images of high-chromium cast iron (HCCI), estimate the carbide area fraction and decide **sequentially** whether to accept the quick scan, pay for the slow scan, or abstain when error may exceed **5 percentage points (pp)**.

## What we did
1. **Trained a 4-U-Net ensemble** (2 ImageNet-pretrained ResNet34 + 2 EfficientNet-B3) on 2 of the 3 steel heat-treatment states and evaluated on the held-out 3rd state (48 known Helios NanoLab 10 kV BSE/SE images).
2. **Built a sequential stopping rule** from model + multi-zoom disagreement (`S0`): a non-negative line `a + b * S0` fitted only on inner training-state splits predicts error; if quick risk > 5 pp, take slow BSE; if final risk > 5 pp, abstain.
3. **Audited the full Zenodo 21931379 dataset (774 image/mask pairs) and ran a frozen pre-registered test (`PLAN.md`, `PLAN_sha1.txt`) with zero retraining or tuning:**
   - First discovered from the files that all 774 images share only **12 distinct masks** (one per region). **There are NO new regions, specimens, or alloys in this dataset** — only new microscopes (4 SEMs), voltages (5/10/20 kV), and detectors (BSE, SE, InLens) of the same 12 regions.
   - Tested the frozen rule once on all **124 unused BSE quick/slow pairs**, plus pre-registered tests of a thumbnail familiarity warning (`S7`, Q2) and whether reference masks are systematically too wide (Q3). All 95% CIs resample the 12 regions, not images.

## Main result (124 unused BSE pairs of the SAME 12 regions; no new samples)
- **Always quick:** **5.12** pp MAE, 100% answered, 37/124 (**30%**) wrong (>5 pp), cost **0.80 M µs**.
- **Equal-cost random:** **4.78** pp MAE, 75% answered, 26.0/93 (**28%**) wrong, cost **5.11 M µs**.
- **Our frozen rule:** **3.32** pp MAE (CI 2.1–4.5), **75%** answered (93/124), cost **5.11 M µs** vs **12.26 M µs** for always slow (**2.83** pp, 17% wrong). Beats equal-cost random by **-1.46 pp** (CI -2.88 to -0.34; 0/20,000 random draws as good; region-exchange **p = 0.037**; within-state -1.24 pp).
- *Earlier 12-region check (Helios NanoLab 10 kV only, shown only beside this):* 1.68 pp state-avg, 10/12 answered, **0 wrong of 10**, cost 3.91M (starter baselines scored 14.26–20.97 pp).

## What failed (stated plainly)
- **Safety FAILED (Q1a):** **18.3% of accepted answers (17 of 93, 95% CI 9–29%)** are >5 pp wrong against our pre-registered **5% limit** (overall Q1 verdict: **FAIL**).
- **5 kV broke ensemble disagreement:** 16 of 17 wrong accepts were taken straight from the quick image; **12 of 17 are at 5 kV** (12 of 33 accepted there, 36%); 8 of 17 are on VEGA3. Worst cases: Q980_0h_WC overviews at 5 kV on Zeiss/VEGA3 predict 0–2% instead of 22% (17–26 pp too low), yet all 4 U-Nets agree so predicted risk is only 1.4–4.1 pp.
- **Familiarity (`S7`, Q2) failed to fix the rule:** quick >3 pp AUC = 0.71 (barely over 0.70, not better than S0 = 0.64), drops to 0.62 without the 3 regions that inspired it (S0 = 0.81), gets 0.60 for >5 pp errors, and fails to flag 5 kV (0.89 vs 0.90 at 10 kV). Version F changed 0 decisions; version C cut coverage to 60%, raised cost 32%, and raised wrong-accept share to 20%.
- **Reference-mask hypothesis (Q3) rejected:** masks are NOT systematically too wide (mean -2.82 pp, 2/12 positive). On the two Q980_9h_AC overviews, the missing 4.2–4.4 pp has matrix brightness (0.12–0.13) and sits >4 px from predicted carbide (whole patches, not rims).

## Weakest points we know of
1. **No new samples:** 124 pairs come from only 12 regions of 3 states of 1 alloy (and some may be one field etched twice). Region-exchange p = 0.037 is modest evidence.
2. **Ensemble disagreement cannot see shared bias:** when all 4 U-Nets fail together under a contrast shift (5 kV), disagreement is low and the rule accepts huge errors confidently.
3. **Earlier 12-region rule was not blind:** the choice of `S0` and the `5 pp` gate was made after seeing the 12-region errors (though weights never used the held-out state).
4. **"2 of 44 wrong without 5 kV and VEGA3" is post-hoc:** we cannot claim the rule is proven safe even near training conditions.
5. **Proxy cost & masks:** cost = dwell × pixels (no stage/overhead/dose); reference masks are approximate.

## Concrete questions for the reviewer (Fabijan / Lovro)
1. **Does the "honest safety failure" framing read as a strong scientific submission** (pre-registered stress test exposing when U-Net disagreement breaks under 5 kV contrast shift), or does the 18% failure rate need stronger emphasis on what *did* work (14.3 -> 1.7 pp on starter split; 5.1 -> 3.3 pp at <half cost, beating random p = 0.037)?
2. **Is the baseline comparison fair?** On the 124 unused pairs we compare against always quick, always slow, and equal-cost random using our own U-Nets, rather than re-running Kazimi's Otsu/fitted starter on all 124 pairs (we cite starter's 14.3–21.0 pp on the 12 known regions). Should we mention why we didn't rerun the starter on the 124 pairs?
3. **Is an obvious stronger stopping signal missing?** For example, checking simple image contrast / histogram saturation at 5 kV, or gating directly on SEM metadata (voltage + microscope) before trusting the quick scan?
4. **What would make a judge doubt the result most?** Is it the fact that all 124 pairs come from the same 12 regions, or that we couldn't fix the 5 kV wrong accepts without post-hoc slicing?
5. **Should we keep the Q3 mask-width diagnostic in the 2-page paper**, or shorten it to 1–2 sentences so there is more room for the main stopping-rule results and 5 kV failure analysis?
