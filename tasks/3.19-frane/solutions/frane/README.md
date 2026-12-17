# When to stop SEM imaging (task 3.19)

**Headline (124 unused BSE quick/slow pairs of the SAME 12 regions, no new samples):** the frozen sequential rule cuts error from **5.12 to 3.32 pp** at **75% answered** (93/124), with **5.11M vs 12.26M µs** cost for always slow. Its safety criterion fails: **17/93 accepted answers (18.3%)** exceed 5 pp error (planned limit 5%). A post-hoc metadata comparator, slow at 5 kV and quick otherwise, scores **3.18 pp**, full coverage, and **4.90M µs** cost (24/124 wrong); it outperforms the frozen rule on these aggregate measures. **However, 18% of accepted answers (17 of 93, 95% CI 9–29%) are >5 pp wrong against our 5% safety limit — safety FAILED.** 12 of 17 wrong accepts occur at **5 kV**. Familiarity (S7) is a weak warning and does not fix the rule. **No claim is made about new specimens or alloys.**

Data: HCCI SEM dataset, Bachmann et al. (2026), [Zenodo 21931379](https://doi.org/10.5281/zenodo.21931379), **CC BY 4.0**. The 4.3 GB raw dataset is not stored here; only compact prediction tables and 6 tiny 150×150 preview thumbnails are included.

## One-command reproduction

```sh
uv run reproduce.py          # verifies PLAN.sha1 and replays all 124 unused pairs + 12 known pairs (~1 s)
uv run reproduce.py --plot   # also saves result319full.png
```

Without `uv`: `pip install -r requirements.txt`, then `python3 reproduce.py`.
For the earlier 12-region Helios NanoLab 10 kV replay alone: `uv run --with numpy --with scipy --with matplotlib python3 policy.py`.

## Main results: 124 unused BSE pairs (same 12 regions, new microscopes / voltages)

Four U-Nets (ResNet34 + EfficientNet-B3, 2 seeds each) trained on two steel states and evaluated on the held-out third state. Nothing was retrained or tuned after freezing `full_test/PLAN.sha1`.

| Policy (124 unused BSE pairs) | Mean error, pp (95% CI) | Answered | Accepted >5 pp wrong | Cost (M µs) |
|---|---:|---:|---:|---:|
| Always quick | 5.12 (4.1–6.2) | 100% | 37 / 124 (30%) | 0.80 |
| Random, same slow count (expected cost) | 4.78 | 75% | 26.0 / 93 (28%) | 4.96 |
| Post-hoc: slow at 5 kV, quick otherwise | 3.18 | 100% | 24 / 124 (19%) | 4.90 |
| **Current rule (S0 disagreement)** | **3.32 (2.1–4.5)** | **75%** | **17 / 93 (18%, CI 9–29%)** | **5.11** |
| Rule + familiarity, line (F) | 3.32 | 75% | 17 / 93 (18%, unchanged) | 5.11 |
| Rule + familiarity, fixed alarm (C) | 3.29 (2.0–4.7) | 60% | 15 / 74 (20%) | 6.76 |
| Always slow | 2.83 (1.9–3.7) | 100% | 21 / 124 (17%) | 12.26 |

*Earlier 12-region Helios NanoLab 10 kV check (shown only alongside the 124-pair test):* current rule gave 1.68 pp (state-averaged; 1.77 pp pooled), 10/12 (83%) accepted, **0 wrong among 10 accepted**, cost 3.91M µs, vs always quick 2.40 pp (1 wrong) and always slow 1.62 pp (0 wrong, cost 10.91M µs); starter baselines scored 14.26–20.97 pp.

Decision rows and per-specimen metrics are exported to `full_test/results/decision_trace_124.csv` and `full_test/results/per_specimen_macro.csv` by `reproduce.py`. The trace labels each upgrade helped, hurt, or wasted.

## Where it fails (post-hoc and pre-registered)

- **Safety limit failed (Q1a):** 18% wrong accepts vs 5% planned limit (upper 95% CI 29% vs 10% limit). Overall Q1 plan verdict: **FAIL**.
- **Post-hoc comparator changes the story:** “slow at 5 kV, quick otherwise” beats the frozen rule on pooled MAE (3.18 vs 3.32 pp), coverage (100% vs 75%), and cost (4.90 vs 5.11 M µs). It has more wrong answers in absolute count (24 vs 17), so the selective rule still reduces the number of wrong outputs by abstaining.
- **Gate calibration is unstable:** fold slopes vary from 0.21 to 2.72 (about 13×), so 30/31 refusals land on AsCast while the gate is nearly silent on other held-out states.
- **5 kV unanimous empty-mask collapse:** all four networks can agree on near-zero carbide at 5 kV; low disagreement therefore misses catastrophic errors. The |BSE-SE| signal is exploratory and post-hoc only.
- **5 kV is the dominant failure mode:** **12 of 17** wrong accepts are at 5 kV (12 of 33 accepted there, 36%); 16 of 17 were accepted straight from the quick image. Worst cases: Q980_0h_WC overviews at 5 kV on Zeiss Gemini and VEGA3 (17–26 pp too low, predicted risk only 1.4–4.1 pp). VEGA3 accounts for 8 of 17 wrong accepts. Without 5 kV and VEGA3 (post-hoc): 2 of 44 accepted wrong (5%), error 1.82 pp.
- **Familiarity (S7, Q2) does not save the rule:** quick >3 pp AUC = 0.71 (CI 0.59–0.82, p = 0.008), barely over 0.70, not better than S0 disagreement (0.64, diff CI -0.23 to +0.38), drops to 0.62 without the 3 regions that inspired it (S0 = 0.81), misses >5 pp errors (AUC 0.60), and misses 5 kV (S7 = 0.89 vs 0.90 at 10 kV). Version F changed 0 decisions; version C dropped 19 answers, raised cost 32%, and raised wrong-accept share to 20%.
- **Reference masks (Q3):** mean edge offset -2.82 pp (CI -4.45 to -1.29, 2/12 positive) — not systematically too wide. On the two Q980_9h_AC overviews, the missing 4.2–4.4 pp has matrix-like brightness (0.12–0.13) and lies >4 px from predicted carbides (whole patches, not rims).
- **Exploratory detectors:** SE (128 pairs) 1.58 pp (2.71 state-avg), 69% answered, 3/88 wrong (always slow 3.76); InLens (105 pairs, never in training) 3.48 pp, 68% answered, 11/71 wrong (always slow 4.57).

## Files

`reproduce.py` (one-command replay) · `requirements.txt` · `full_test/` (`PLAN.md`, `PLAN_sha1.txt`, `analyse.py`, `fam.py`, `edge.py`, `test/run.py`, `posthoc.py`, `maskdiag/run.py`, `results/summary.json`, `results/per_image.json`, `results/maskdiag.json`, `results/examples_thumbs.json`) · `policy.py`, `policy.json`, `roi_results.csv`, `selection.csv`, `out/res_gpu*.json` (earlier 12-region check).
