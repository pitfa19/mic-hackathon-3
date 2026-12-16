# Scout S5 (PARTIAL): inverse problems and SBI

Stopped early on coordinator order. Done: 2.3 diagnosed and fixed on dev, 14 methods appended (m-S5-00 to m-S5-13). Not done: per-task sketches for 2.4, 3.7, 3.21, 3.18, 2.8, 2.6, 2.9, 2.10, 2.7 beyond the one-line bets below. arXiv and OpenAlex returned HTTP 429 all session. Paper IDs m-S5-01..13 come from the Hugging Face papers index, and their abstracts were NOT read, so treat their claims as title-level leads.

## 2.3 Cascade Hunters (measured)

- **The 0.917 baseline is stale.** The HF dataset was replaced on 15 Dec 2026 12:36 UTC (commit 1f0c22f3: "pseudo/ generated from a secret seed, new ids"). Upstream README now says: baseline 0.842 on test, 0.833 on dev. `llm-ml/t23data/pseudo` holds the OLD ids. The current set (theory/ipt plus dev only, 128 MB) is now in `llm-ml/t23data_v2/` (gitignored). I reproduced 0.833 on it. Test must be re-downloaded (`pseudo/test`).
- **The hard-tier error:** every baseline miss sits in the `miscalibrated` or `mixed` profiles. On dev, noisy-tip and warm-broad are 100%. The baseline assumes nu = V_g / 9.5 V, but the generator distorts the gate map (V_cnp offset, lever-arm error, quadratic c_nl), the bias offset and the tip gating (`_pseudo_set.FAMILIES`). Misses put the true cascade at rank 2 to 18 by correlation.
- **Fix, measured (m-S5-00, `llm-ml/t23_s5_gatefit.py`):** for each candidate, take the max correlation over a grid of V_cnp in ±1.6 V, lever arm ±9% and c_nl ±0.14. The ranges come from the public generator priors at hard ×2, not from dev. Official scorer: **0.833 → 0.975** (easy 1.00, medium 0.75 → 1.00, hard 0.85 → 0.95, 376 s). One hard miscalibrated case is still missed.
- Next steps for P5, in order:
  1. Add dE0 (±1.3 meV) and gamma_tip (±1.3 meV/nu) to the profile. These are the remaining miscalibrated families.
  2. Amortized classifier: train a CNN on unlimited pseudo-experiments from the public generator (`make_pseudo` + `params_for`, all 86 cascades × 4 profiles × 3 levels). Output an 86-way softmax, then use it for sigmas.
  3. Report `theta_sigma` and `eps_sigma` from the profile-likelihood spread for the coverage column.
  Do not tune to dev (60 items, noisy, upstream warns). Submission needs a public repo (form in upstream README).

## One-line bets for the other tasks (not feasibility-checked)

- 2.4 Column: sequential design that picks the next shot by expected information gain (TestBED m-S5-04), plus a Laplace/Fisher ±2σ from the fit Jacobian for the interval score (40% of the score).
- 3.7 Calibration: fit all 11 parameters by least squares of the twin against the data (diffraction ellipse, STEM lattice, Thon rings), then robust NPE (m-S5-01) on summaries for the sigmas.
- 3.21 TwinLitho: no 2025-26 paper found. Best bet is more physics-optimiser steps plus a learned warm start (ML + refine at 35 steps instead of 5), and plan under a randomised process for the shift split.
- 3.18 AtomFab: no RL atom-fab paper found. Beat greedy with greedy plus lookahead (MCTS over the simulator, ~1 ms per step).
- 2.8: retrieval baseline already meets a < 0.3 A. Next is formula-constrained structure retrieval with RMSD; UniSTEM (m-S5-12) is a lead only.
- 2.2: fit a pair NN, distil it with SymTorch (m-S5-08), validate against a foundation MLIP (m-S5-10).
- 2.1, 2.10, 2.9: LLM-guided law discovery (m-S5-06, m-S5-07) on the measured wall speeds and drift curves.
- 2.6: lattice-equivariant features (m-S5-11).
