# 2.4: largest normalized errors by parameter family (attempt, 16 Dec 2026)

**Not done: the estimator to analyse isn't saved anywhere.** The task's next decision asks for the largest
normalized errors by parameter family across the ten public columns (seeds 211–220) of the four-shot ridge
(0.431). The ridge code and its per-column outputs are not in the team repo or on this machine. 2.4-r4 also says
"No per-column access".

What was tried: `fit_attempt.py` is the team's saved lens-only fit (`tasks/2.4-lovro/baseline`) with a seed argument.
It was run in-process (`ColumnOracle`, not the TEM twin) on seed 211:
`PYTHONPATH=../ext/MLM3_Challenges python fit_attempt.py sub_211.json 211`.
It took 25 s and **scored 0.172**, below the nominal design (about 0.41). Its image analysis agrees with the public
model on only 5 of 17 settings (log-magnification offset 0.87 ± 1.10), so the fit runs away. All 12 lens parameters
score 0. So this script can't stand in for the ridge, and its errors say nothing about which families are hardest.

To answer the decision: rebuild the four-shot ridge (review 06 describes it: 64-design public bank at RNG 741185,
repeat 0.5, global 1.001, scale 0.65, family factors). Then run it on seeds 211–220 with `ColumnOracle` in-process,
and tabulate |error| / prior σ by family (z, half-width, gain, deflector gain, rotation).

## Second attempt (17 Dec, 01:40–02:20): `solve24.py` on seed 211, not finished

`solve24.py` (a MAP Gauss-Newton fit of the 18 hidden parameters to measured probe positions, written on 16 Dec) was
run in-process:
* It measured 185 settings in 161 s.
* It then **hit the 25-minute timeout inside the first finite-difference Jacobian**, so no `L1_211.json` was written.
  That Jacobian needs model images for each of 18 parameters × 185 settings × 5 probe states.
* The worker pool used only 19 % CPU overall, so it is bottlenecked or blocked, not compute-bound.

Two changes would make it usable:
* **Faster Jacobian:** analytic derivatives, or model features computed directly from the NominalModel without
  rendering images.
* **A reproduced four-shot ridge:** the task's decision is about that estimator.

The family-error table this task asks for still needs one of the two.

## Third attempt (17 Dec, 03:10–05:00): `solve24f.py`, a fast Jacobian, and the decisive check at the truth

**What changed in `solve24f.py`:** the measurement, image features and MAP objective are the same as in
`solve24.py`.
* The Jacobian now comes from the model's ray-traced `observables`: 3.5 ms per state instead of a 0.65 s render.
  They are mapped to the image features by a per-feature linear fit (corr 0.998 / 0.998 / 0.974 at nominal).
* Residuals remain image-based.
* Levenberg-Marquardt damping is added.
* **Why the second attempt "hung":** output was block-buffered into a pipe, so the timeout kill discarded the log.
  The pool itself runs fine: 185 model images in 54 s with 8 workers.

**Seed 211, 6 iterations: official score 0.337** (accuracy 0.332, interval 0.345). That beats the lens-only fit
(0.172) but is still below the four-shot ridge (0.431). The fit had not converged: the objective went
1.64·10⁸ → 0.68·10⁸, with every step at the 1.5 prior-σ clip.

| family (seed 211, this estimate) | n | mean \|error\| / prior σ | worst | accuracy | interval |
|---|---:|---:|---|---:|---:|
| z position (`z_mm`) | 6 | **3.44** | 7.63 (image deflector lower) | 0.00 | 0.15 |
| deflector gain (`gain_mT_per_unit`) | 2 | **2.63** | 3.30 (image deflector lower) | 0.00 | 0.06 |
| rotation | 2 | 0.56 | 0.58 | 0.44 | 0.16 |
| half-width | 4 | 0.37 | 0.66 (intermediate lens) | 0.63 | 0.55 |
| lens gain | 4 | 0.36 | 0.72 (projector lens 1) | 0.64 | 0.67 |

**The check that settles the cause (`diag_truth.py 211`).** The same objective was evaluated on the same
measurements at three points:

| parameters | χ² (555 features) | rms residual x / y / log r |
|---|---:|---|
| nominal | 1.64·10⁸ | 1172 µm / 1468 µm / 1.65 |
| this estimate | 0.68·10⁸ | (from the fit log) |
| **truth** | **129** | **1.4 µm / 0.9 µm / 0.001** |

* **The model and image chain is exact.** At the truth the residuals are at the noise floor (χ² ≈ 0.23 per
  feature), so the measurement fully identifies the column.
* **The failure is purely optimization.** Starting from nominal, the clipped Gauss-Newton steps slide along a
  z-position / deflector-gain valley: the two families with errors of several prior σ.

**Answer to the board decision, for this estimator:** the largest normalized errors are the **z positions**
(lower image deflector worst) and the **deflector gains**. Lens gains and half-widths are already within ~0.4 σ. The
four-shot ridge itself still isn't available, so its own table can't be produced.

**Surrogate first stage (`SURROGATE = True`, seed 211, 1 h 52 min, `runs_s/`).**
* Stage 1 runs a full nonlinear least-squares MAP fit on the ray-traced surrogate (54 evaluations, 26 min). This
  takes the image objective from 1.64·10⁸ to 3.98·10⁵.
* Six image-based polish iterations then bring it to **619** (the truth gives 129).
* **Official score 0.374** (accuracy 0.353, interval 0.406), up from 0.337.

| family (seed 211, surrogate + polish) | mean \|error\| / prior σ | worst |
|---|---:|---|
| z position | **1.87** | image deflector upper +3.73, intermediate lens −2.45 |
| lens gain | **1.00** | diffraction lens +1.47, projector lens 1 −1.36 |
| deflector gain | 0.77 | upper +0.81 |
| half-width | 0.34 | projector lens 1 +0.58 |
| rotation | **0.00** | both exact (accuracy 1.00) |

* The rotations are now exact and the deflector-gain error is down from 2.6 σ to 0.8 σ.
* **The remaining error is a z-position / lens-gain valley.** The data are fitted almost as well as by the truth
  (χ² 619 vs 129), yet z and gain are off by up to 3.7 σ in compensating directions.
* **The intervals are overconfident there.** The claimed σ is far below the error (interval scores 0.05–0.12 on the
  worst parameters). INFLATE = 2 is too small for the valley directions.
* **Continuing the polish does not escape the valley.** `--init runs_s/L1_211.json` ran 2 more iterations
  (`runs/seed211_s2.log`): χ² 619 → 474 → 466, with steps of only 0.006 σ. It was stopped there, still far above the
  truth's 129.
* The local polish, using the observable-based Jacobian (its log-radius scale drifts 0.36–1.05), is trapped. To
  reach the truth's basin, the next attempt needs one of:
  * multi-start on the surrogate;
  * an exact image Jacobian for the final steps;
  * a design that separates z from gain, e.g. lens steps at two probe heights.
* **Machine note:** late in the night, memory pressure slowed each 185-image model evaluation from 53 s to ~15 min,
  which limited how far this could go. Only seed 211 was run; seeds 212–220 were not attempted.

## Fourth attempt (17 Dec): the four-shot ridge rebuilt, and its family table (`ridge24.py`)

**The board decision is answered:**
* the ridge was rebuilt from its documented method (`research/methods/2.4.md`, review 06);
* it was run on all ten practice columns (seeds 211–220) with the official `score`;
* the per-family errors are tabulated below.

**Rebuild, as documented:**
* a bank of 64 clipped-Gaussian designs (±2 prior units, RNG 741185) on the public `NominalModel`;
* shots: specimen out, image deflector upper x = 0.1, then lower x = 0.1, at bin 16 and 0.01 s;
* features: log centroid lengths, both directions, their difference modulo π, both log radii; standardized;
* ridge with penalty 0.04 × 64, clipped to ±2;
* four shots on the column = two passes, averaged;
* sd = residual RMS on the bank, clipped to [0.15, 1].

The archived code isn't saved, so this is a rebuild, not a byte replay. Run time is 2 minutes for all ten seeds.

**Score: mean 0.426 over the ten seeds,** against the documented 0.431 for the ridge and 0.410 for nominal.

| seed | 211 | 212 | 213 | 214 | 215 | 216 | 217 | 218 | 219 | 220 |
|---|---|---|---|---|---|---|---|---|---|---|
| total | 0.456 | 0.446 | 0.435 | 0.440 | 0.408 | 0.426 | 0.388 | 0.410 | 0.455 | 0.398 |

**Largest normalized errors by parameter family** (rebuilt ridge, 10 columns):

| family | n | mean \|error\| / prior σ | max | accuracy | interval | worst parameter (mean \|e\|/σ) |
|---|---:|---:|---:|---:|---:|---|
| z position | 60 | **0.83** | **2.64** | 0.351 | 0.506 | projector lens 1 (1.17) |
| rotation | 20 | **0.87** | 1.62 | **0.247** | 0.521 | image deflector upper (0.89) |
| half-width | 40 | 0.79 | 2.09 | 0.355 | 0.523 | intermediate lens (1.10) |
| lens gain | 40 | 0.68 | 1.70 | 0.387 | 0.532 | projector lens 2 (0.82) |
| deflector gain | 20 | 0.62 | 1.83 | 0.483 | 0.541 | image deflector lower (0.83) |

* **Every family sits at 0.6–0.9 prior σ.** That's barely better than nominal (about 0.8 σ, by the scorer's
  definition). Two deflector shots carry too little information for 18 parameters, so the ridge mostly shrinks
  toward nominal.
* **Z positions have the largest single errors**, up to 2.6 σ, with projector lens 1 the worst.
* **Rotations have the lowest accuracy** (0.25). Their error is spread evenly rather than concentrated.
* **Comparison with the MAP fit (`solve24f.py`, seed 211):** the families invert.
  * The MAP fit pins the rotations exactly and gets the deflector gains to 0.8 σ.
  * Its errors concentrate in the z / lens-gain valley (1.9 σ and 1.0 σ).
  * So the two estimators fail on different families. Taking the rotations from the MAP fit and the rest from the ridge
    would be the natural combination.

**A richer regression design doesn't help (`ridge24b.py`, negative).**

* **Setup:**
  * 9 shots: undeflected; both image deflectors in x and in y; each hidden lens stepped to 1.02 excitation.
  * 27 features and a bank of 512 designs.
  * Model chosen by 5-fold CV on the bank only: linear or quadratic ridge, λ grid.
  * Run time 76 min, slowed by other jobs on the machine.
* **CV picked linear ridge with bank accuracy 0.378.** The quadratic features were no better (0.376).
* **On seeds 211–220: mean 0.4215, below the four-shot ridge's 0.4264.**

  | family | four-shot ridge, mean \|e\|/σ | 9-shot design, mean \|e\|/σ |
  |---|---:|---:|
  | lens gain | 0.68 | **0.60** |
  | half-width | 0.79 | 0.74 |
  | z position | 0.83 | 0.82 |
  | deflector gain | 0.62 | 0.73 |
  | rotation | 0.87 | 0.90 |

  The lens-step shots help the gains a little, but every other family stays at prior level.
* **Conclusion for 2.4:** at bin 16, a linear map from a few centroid shots to 18 parameters is near its ceiling
  (about 0.43).
  * The full-image MAP fit has more information. At the truth its residual is at the noise floor.
  * But it gets trapped in the z / lens-gain valley.
  * The open route is to make that fit converge: multi-start on the surrogate, started from the ridge estimate. More
    regression shots won't do it.
