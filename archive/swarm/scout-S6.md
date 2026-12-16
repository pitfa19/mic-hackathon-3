# Scout S6 — calibrated decisions and OOD (PARTIAL, stopped by coordinator 2026-12-15)

Scope: 3.19, 3.20, 1.18, 3.14, 3.10, 2.11, 1.26, 1.10, 3.25.
20 methods appended to `swarm/methods.jsonl` as `m-S6-01` .. `m-S6-20`. Every ID was returned by the
arxiv or openalex tool in this session, none invented.

**What is partial.** No measured numbers of my own. The 3.19 data (HCCI, 290 MB out of a 4.3 GB Zenodo
zip, pulled by HTTP range) was still downloading when I was told to stop: 8 of 96 image/mask members on
disk. The 3.19 "why does a constant beat every baseline" explanation below is read off the starter's own
source and `docs/baseline-results.md`, not off a rerun. Everything else is paper work plus reading the
measured BASELINE.md files. Nothing was run on data. See "What is missing" at the end.

Reproduction aid left behind for whoever picks 3.19 up:
`/private/tmp/claude-501/-Users-pitfa19-Documents-mic-hackathon-3/cdb037e6-4036-4fc8-a850-cc51c215e721/scratchpad/s6/`
holds `cd_fetch.py` (reads the Zenodo zip central directory, 1,570 members, written to `cd.json`) and
`pull.py` (pulls only the 96 selected members by byte range, verifies CRC32, writes `data/raw/{Images,Masks}`).
The starter's own `scripts/download_data.py` works but is too fragile for this link: Zenodo returned
HTTP 504 and truncated range bodies repeatedly, and the starter refetches everything on restart. After
`data/raw` is complete, `python scripts/download_data.py --prepare-only` builds `data/processed` offline.

---

## 3.19 Know When to Stop (priority) — why every baseline loses to a constant guess

Measured (dl4em/BASELINE.md): training_mean 14.26 pp MAE, always_low 20.06, always_high 20.97,
random_upgrade 19.48, quality_gate 22.35. Abstention accepts 1/12 ROIs at 50.90 pp.

This is not noise, it is three concrete properties of the scorer and the data.

1. **The scored quantity is an area fraction, but the model is fitted for IoU.**
   `ThresholdModel.fit` (src/reliable_sem/core.py) picks one threshold and one bright/dark polarity per
   view by maximising **mean IoU over training ROIs**. The score is `100*|mask.mean() - truth.mean()|`.
   IoU and area fraction are not the same objective: a threshold that is slightly too permissive keeps a
   good IoU while inflating the fraction on every ROI, and the inflation is systematic, not averaging out.
   Fixing the fit target to the fraction (or calibrating fraction = a + b * mask.mean() per view on
   training ROIs) is a one-line change that should already move the 20.06 pp number.

2. **Percentile normalisation makes the threshold predictor itself a near-constant, just a worse one.**
   `normalize` rescales each image by its own 1st/99th percentiles. A fixed threshold t on that scale is
   a fixed *quantile-like* cut of each image's own histogram, so `mask.mean()` varies much less across
   ROIs than the true carbide fraction does. The baseline is therefore competing with `training_mean`
   as a constant predictor and losing, because its constant is set by IoU on two specimens instead of by
   the label mean. That is the whole story of 20.06 vs 14.26. Any method that makes the prediction
   actually track the image (a learned segmenter) breaks the tie.

3. **The data cannot support one global grey level.** 12 ROIs = 3 specimens (AsCast, Q980_0h_WC,
   Q980_9h_AC) x 2 etchants (Nital, Vilella) x 2 magnifications (Overview, Detail), with SE/BSE and
   0.3-0.5 us vs 10 us dwell. Etchant and detector change contrast polarity and carbide-matrix separation;
   a single threshold per view is asked to generalise across all of it from 8 training ROIs.

**Measured headroom, already in the starter's own pilot diagnostics (summary.json):**
- best of the four views per ROI averages **9.8 pp** — an oracle *view chooser* with the unchanged
  threshold model beats the 14.26 pp constant. So acquisition decisions alone are worth ~4.5 pp.
- only **6 of 12** ROIs have any view within the 5 pp tolerance — so a view chooser alone tops out at
  50% coverage; past that the segmenter has to improve.
- low BSE is already sufficient for 3/12 ROIs, high dwell rescues 2/12 — meaning 7/12 upgrades are
  wasted cost. A correct accept-at-low rule saves most of the 5.66e6 cost proxy for free.
- the gate is anti-correlated with error (quality_gate 22.35 is worse than random_upgrade 19.48), so
  the ranking, not just the threshold, is broken.

### Top 3 for 3.19

| rank | method | sketch | expected gain vs measured |
|---|---|---|---|
| 1 | **m-S6-05 Exemplar** (arXiv:2609.03080, repo github.com/michalprusek/Exemplar) — closed-form readout on frozen DINOv3 features | Per fold: extract DINOv3 patch features for the 8 training ROIs at 1024 px, solve the closed-form readout against the binary carbide masks, predict on the 4 held-out ROIs. Report fraction as the **soft** mask integral, not a hard argmax. Fits in seconds per fold, so all 3 folds x 4 views is one script. | Target MAE **under 8 pp**, i.e. beat the 14.26 pp constant and the 9.8 pp oracle-view bound. A learned segmenter is the only thing that can; a Dice around 0.6-0.7 on carbides already implies fraction error of a few pp. |
| 2 | **m-S6-01 / m-S6-03 conformal (selective) risk control** (arXiv:2603.24704, arXiv:2602.20151, code github.com/aangelopoulos/conformal-risk) | Calibrate the accept threshold on the two training specimens so that P(error > 5 pp \| accepted) <= alpha, with the risk defined on the **non-monotonic** (coverage, cost) path. Report the full error-coverage-cost curve, which is literally what the task asks for. | Replaces `quality_gate_abstain` (coverage 0.08, wrong-stop-of-accepted 1.00) with a rule carrying a stated error rate. Realistic target: **coverage >= 0.5 at wrong-stop <= 0.2**, since 6/12 ROIs are genuinely within tolerance on some view. |
| 3 | **m-S6-07 low-count denoising** (arXiv:2610.33136) applied to the low-dwell view | Denoise the 0.3-0.5 us BSE view before segmentation. If the denoised low view segments as well as the 10 us view, the upgrade is never needed. | Direct attack on the cost proxy: the 2/12 "rescued by high" ROIs are the ones a denoiser should recover, and the always_high arm costs 10.9e6 vs 0.42e6 for always_low — **a 26x cost cut** if low-only becomes sufficient. |

Also: **m-S6-04 TabPFN** as the risk head (8 training ROIs per fold is exactly its regime), and
**m-S6-20 weighted Bayesian conformal** for the honest version of "calibrated on 2 specimens, deployed
on a third" — the jury will ask about exchangeability with n=3.

Sequential-policy note the evaluation doc (point 5) explicitly invites: the starter is a **batch**
allocator (all low views acquired, then ranked, then upgrades). A per-ROI sequential rule
(acquire low -> conformal accept/reject -> upgrade only if rejected) is a different and better policy and
is unclaimed.

---

## 3.20 Trust the Field

Measured: quality_gate accepts 1/6 scenes with 0 wrong accepts; always_16 accepts 6/6 with 0.33-0.50
wrong accepts; interval coverage 1.0 everywhere. 6 synthetic scenes per split, 128 px.

Reading the starter (`src/holo_challenge/core.py`): `estimate()` builds a Student-t interval on the
**scatter of per-pair scalar measurements** with a Bonferroni alpha/planned_looks correction, and accepts
when the half-width <= 0.03 rad. That interval only sees shot-noise scatter. It cannot see
**reconstruction bias** — the fixed carrier (0,28) and radius-8 cosine aperture bias every pair the same
way, so averaging more pairs shrinks the interval around the wrong value. That is exactly how always_16
gets 0.33-0.50 wrong accepts at interval coverage 1.0: the interval covers the *scalar it is estimating*,
not the truth. The low-counts scenes (counts=2) and the visibility=0.0 / 0.04 scenes are the designed
failure cases.

### Top 2 for 3.20

1. **m-S6-03 conformal risk control under non-monotonic loss** (arXiv:2602.20151). Calibrate the accept
   rule on the validation split's 6 scenes against the real loss (wrong accept) rather than on the
   half-width proxy. Expected gain: coverage above 1/6 at the same zero wrong accepts, which is the
   stated win condition. Honest caveat to put in the writeup: 6 scenes is a tiny calibration set, so
   report the finite-sample slack rather than an asymptotic claim, and generate many more scenes with
   `synthetic.simulate` (it is procedural and free) before claiming anything.
2. **m-S6-07 low-count denoising** (arXiv:2610.33136) before the Fourier step, for the counts=2 and
   counts=5 scenes where shot noise dominates the sideband. Pair with carrier refinement (sub-bin
   carrier estimate instead of the forced integer bin) to attack the bias term the interval misses.

**Near-ceiling marker: no.** 3.20 is not near ceiling, it is near-zero-coverage. The headroom proof is
cheap: the scenes are generated procedurally, so run 200 scenes instead of 6 and show the wrong-accept
rate of always_16 with a confidence interval. Lowest priority of my nine all the same (physics-heavy,
synthetic-only scoring).

---

## 1.18 Trust the Atoms — NEAR CEILING, and here is how to prove the headroom

Measured: experimental F1 0.9436 raw / 0.9274 gaussian; synthetic test 0.8429 raw -> 0.9692 gaussian;
position error 0.73 -> 0.45 px. Per-image experimental F1 only ranges 0.89-0.97.

**Why it is near ceiling and what is actually open.** The detection number has little room. But the task
is not "raise F1", it is "does confidence identify failures". Two measured facts set the agenda:
- On synthetic test raw, accepted-failure rate is 0.19 at 25% coverage versus 0.26 at 100%. A perfect
  ranker would drive the 25%-coverage number toward 0. **The ranking is doing almost nothing**, and that
  gap (0.19 vs 0.00) is the headroom, stated in the scorer's own units.
- On the 10 experimental images, every image has F1 >= 0.89, so **image-level failure detection cannot
  be demonstrated on experimental data at all**. Say this explicitly instead of reporting 0.00 failure
  rate at every coverage as if it were a result.

**How to prove the headroom (the oracle check the swarm rules ask for):** rank held-out images by
*true* per-image F1 and plot failure-rate-vs-coverage for that oracle alongside the confidence ranking
and a random ranking. The area between oracle and confidence is the exact prize. Run it on synthetic
test (252 images), where failures exist. This is CPU-cheap (the baseline runs in 14 s) and is the single
most defensible figure for this task.

### Top 3 for 1.18
1. **m-S6-18** (DOI 10.21203/rs.3.rs-11485423/v1) — a published protocol for precisely this question:
   fixed finder, controlled corruption ladder, propagation of localization error into nearest-neighbour
   spacing, synthetic->experimental transfer, and the finding that clean-image ranking does not predict
   reliability. Copy the experiment design; it maps onto the 1.18 ladder (`--kind ladder`, 500 scenes)
   one-to-one.
2. **m-S6-02 selective conformal risk control** (arXiv:2512.12844) — turn the confidence column into a
   per-image accept rule with a controlled accepted-failure rate at each of the scorer's 25/50/75/100%
   coverage points.
3. **m-S6-07 low-count denoising** (arXiv:2610.33136) as the replacement for Gaussian smoothing. The
   measured trade is explicit: Gaussian lifts synthetic F1 0.8429 -> 0.9692 but costs position accuracy
   on experimental (0.4103 -> 0.2609 px is an improvement there, but experimental F1 drops 0.944 ->
   0.927). A Poisson-matched denoiser should keep both.

Data caution: the full 1.18 training set is 5.98 GB and was not downloaded; 30 of 500 ladder scenes are
prepared. Do not claim ladder numbers on 30 scenes without saying so.

---

## 3.14 Novelty or Artifact

Measured (active-a/BASELINE.md, injected labels, mean of 10 seeds): end2end 1.000 at s=1.0, **0.478 at
s=0.5**, 0.242 at s=0.25, 0.004 at s=0.1. At s=0.5, rec_art 0.964 but **rec_nov 0.003** — the detector
finds the isolated spike artifacts and misses the coherent novelty patch almost completely, while
rule_acc stays 0.988 because nearly everything it detects is an artifact.

Two structural weaknesses, both fixable:
- **The flag budget is handed to it.** `flag_top(..., 72/(h*w))` uses the known injected count. In a real
  active-learning loop that number is unknown, so the measured 0.478 is optimistic.
- **The only novelty-vs-artifact signal is spatial clustering** (>=2 flagged 8-neighbours). PCA
  reconstruction error is a linear, per-spectrum score; a 6x6 patch whose loop is scaled 0.3x is a
  *shape* change that a 5-component PCA reconstructs well, so it never gets flagged and clustering never
  gets a chance.

### Top 3 for 3.14
1. **m-S6-12 quality-controlled active learning with a physics filter** (arXiv:2603.29135). Same group
   and the same BEPS PbTiO3 data family as the 3.14 organiser (Yongtao Liu, Rama Vasudevan). The
   simple-harmonic-oscillator fit residual is a physics channel the current baseline ignores entirely and
   it is exactly the artifact/novelty discriminator the task wants: an artifact breaks the SHO form, new
   physics does not. The bundled `.npz` files carry `spectra` and `vstep`, which is all an SHO fit needs.
   Expected gain: rec_nov from 0.003 to something non-trivial at s=0.5, which is where end2end lives.
2. **m-S6-11 adaptive conformal anomaly detection on a frozen TSFM** (arXiv:2604.20122,
   github.com/ibm-granite/granite-tsfm). Removes the handed-over flag budget: the score reads directly as
   a false-alarm rate, so the detector still works when the number of outliers is unknown.
3. **m-S6-13 uLEAD-TabPFN** (arXiv:2604.20255). Dependency-violation scoring with split
   aleatoric/epistemic uncertainty gives the clean conceptual split the task asks for — **noise is high
   aleatoric, new physics is high epistemic** — on an axis orthogonal to both PCA error and spatial
   clustering. Reduce each spectrum to ~20 PCA components first so TabPFN sees a sane table.

Scoring caveat to keep: the bundled scans have **no novelty labels**. Every number here is against our
own injections. Report the injection recipe alongside the score or the result is not interpretable.

---

## 3.10 Tip Wear Detection

Measured (active-b/BASELINE.md, 20 validation entries): **7/14 detected, 0 premature, 7 missed, median
delay 184 lines, mean penalized 308.6, false alarms 1/6 clean = 16.7%** against the challenge's 5% cap.
The detector tracks apparent tip radius with a single fixed example threshold (tau = 0.5000) and no
per-scan recalibration.

The metric structure is what matters: missed or premature alarms are charged the **entire remaining
scan** (N_y - y_0), so with 7 missed out of 14 the mean is dominated by misses, not by latency. The
cheapest win is therefore not a cleverer statistic, it is a threshold with a stated error rate so that
the 7 misses convert to late-but-real detections without the false-alarm rate rising.

### Top 3 for 3.10
1. **m-S6-08 sequential control of false positives in online CPD** (arXiv:2607.15423). The challenge caps
   FAR at 5% on clean scans and the baseline sits at 16.7%; this is the method whose whole point is
   controlling the stream-level false-positive rate under repeated testing. Expected gain: FAR into spec
   **and** the threshold freed to be more sensitive, which is where the 7 misses come back.
2. **m-S6-09 adaptive thresholding with per-dimension attribution** (arXiv:2609.24278). Calibrate on each
   scan's own pre-onset lines instead of one global constant — the samples span DNA, bacteria, geometric
   nanostructures and experimental scans at 1 and 5 nm/px, so one tau cannot fit all. The attribution
   output doubles as the secondary deliverable (classify blunting / fracture / multi-tip / debris).
3. **m-S6-10 multistream betting martingales** (arXiv:2612.02016). 3.10 genuinely has multiple streams:
   trace, retrace, and an on-demand 90-degree diagnostic scan. The current detector collapses them to one
   radius number. E-value detection is anytime-valid (no alpha-spending problem as lines arrive) and the
   localization part names which channel moved, which is how you separate tip change from fast-scan
   feedback artefacts — the stated purpose of the perpendicular scan.

Data note: the 1.68 GB training set is referenced but `dl/tip/tip.zip` supplies only the `tip_work`
package; the measured run used the first validation entries in manifest order. Scoring is detection only
so far — tip reconstruction and classification are untouched and are worth separate credit.

---

## 2.11 Phage Bond Counting

Measured: constant bonds=4 gives share-exact **0.262**; rolling-window D matched to per-k levels gives
**0.413** (in-sample), MAE 0.729. Leave-one-out kinetics: mean abs log10 error kon 0.264, koff 0.330,
kdig **0.858**, D_anchor 0.126.

The physics is already confirmed in the measurement: D per bond count 1..6 is 0.508, 0.277, 0.184, 0.133,
0.103, 0.083, and D*k stays 0.50-0.55, i.e. **D = D_anchor / k** holds to a few percent. So the
observation model is known and the only missing piece is a prior over the k path.

### Top 2 for 2.11
1. **m-S6-14 factorial-HMM filtering** (arXiv:2607.07008) — the single best bet on this task. The README
   states the generative process exactly: gain kon(N-k)c, loss koff*k, digestion kdig*k, with N=6 (or 18)
   independent tailspikes. That is a birth-death chain on k with a Gaussian-increment emission of
   variance ~2*D_anchor*dt/k. Exact forward-backward over k=1..N replaces per-window guessing with a
   smoothed MAP path, and **the fitted transition matrix hands you kon, koff and kdig for free**, which
   is the half of the scorer the rolling-window baseline does not even attempt.
   Expected gain: share-exact **0.413 -> 0.6+** is realistic (the baseline's errors are mostly
   single-step jitter that a transition prior removes), and kdig's 0.858 log10 error should fall most,
   since digestion is currently inferred only indirectly through the falling LPS concentration.
2. **m-S6-15 wavelet representations** (arXiv:2512.08510) as the emission feature. Only 3 labelled
   example movies exist (1,412 tracks), so a simulation-trained network carries a sim-to-real gap;
   wavelet features are multiscale by construction, and a bond gain/loss *is* a step in local
   diffusivity. Use them as the HMM emission instead of raw lag-1 MSD.

Supporting: **m-S6-16 improved short-trajectory MSD** (arXiv:2609.06828) for the localization-noise term,
which matters because the conditions are marked standard/high noise and high-noise localization error
biases D upward exactly where k is large and displacements are small.

---

## 1.26 Viral Attachment — no scorer, judged on the descriptor module

Measured: 98,838 tracks (98,135 pass QC), 26.7M points, 275 movies, 23 wells. Per-segment D (um^2/s):
immobile 0.003, confined 0.348, free 1.199, directed 2.130 (Wuhan, Calu3_D1_W1); msd4/msd1 ratios 1.2,
2.4, 4.3, 6.5. Labelled segments exist for all four motion states.

**There is no metric**, so the deliverable is the fingerprint module and its robustness checks. The axis
to win on is descriptor variety and honesty, not accuracy.

### Top 2 for 1.26
1. **m-S6-17 turning-angle analysis** (arXiv:2608.07975). Rotation-invariant, works on short noisy tracks,
   and separates confined from directed on an axis independent of D. The baseline supplies only D per
   state; adding directional persistence and anisotropy is genuinely new information for the
   variant/cell-line comparison the brief asks for.
2. **m-S6-16 improved short-trajectory MSD** (arXiv:2609.06828). Removes the localization-noise bias that
   dominates the immobile state (measured D 0.003 is at the noise floor) and gives per-segment error
   bars, without which "Wuhan differs from Omicron" is not a defensible claim.

Both also feed the state occupancies / dwell times / transition rates the brief lists, via the same
HMM machinery as 2.11 (m-S6-14) run on the four labelled motion states.

**Data discrepancies already found and worth raising with the organiser** (from gyms-data/BASELINE.md):
the brief says Vero E6, the data README says LLC; Omicron exists on Calu-3 only; and the table column `D`
is documented as um^2/s but is 28.8x smaller than the per-segment value, consistent with **um^2/frame**
(1/frame interval = 30.2). Getting the units right is itself a visible contribution here.

---

## 1.10 Sample, Instrument or Beam

Measured (30 labelled dev cases, official scorer): baseline.py final **51.2**; always-"sample" 15.7;
most-common-per-specimen ~34; leave-one-out random forest on the baseline's own features **36.6**.
Scorer = 100 x macro-F1 on test, averaged with the same on the contested specimens (graphene, apoferritin)
only.

The failure mode is measured and specific: **9 of 10 true "sample" dev cases are called beam (5) or
instrument (4)**, and the hot-pixel rule fires on low-count crystals (case-004: 669 "hot" pixels on a
clean silicon series). And the forest result is the important negative: 30 labels are too few for a
conventional learner, which is why the rule baseline still wins.

### Top 2 for 1.10
1. **m-S6-04 TabPFN-3.5** (arXiv:2609.17895, github.com/PriorLabs/TabPFN, weights Prior-Labs/tabpfn_3_5
   on HF, not gated). This is the direct answer to the 36.6 result: TabPFN is built for n in the tens and
   learns in context with no gradient steps. Feed it the baseline's own features (drift, hot, column,
   match, step, dose, counts per px, specimen one-hot) under the same leave-one-out protocol. Expected
   gain: if it beats 36.6 and approaches or passes 51.2 on LOO dev, that is a clean, cheap win; its
   calibrated class probabilities also deliver the README's "say I am not sure" bonus directly.
   This runs in seconds on CPU and is the cheapest experiment in my whole scope.
2. **Simulated training series from TEM-view** (supporting, not a paper method). The measured note says
   the simulator does produce dose damage in scripted series (MOF frame correlation 0.195 after one 2 s
   step) but the organisers' generation recipe is unpublished. Generating labelled series lifts n from
   30 to thousands and is the only route to a learned model that beats the rules outright. Risk, and
   state it: a model trained on one simulator learns that simulator's signature, which the README itself
   warns about.

The honest framing for the jury: the README says explainable rules beat a black box at equal score. So
the target is **fix the hot-pixel rule's false firing on low-count crystals** (the 9/10 sample failures)
and use TabPFN as the calibrated abstention layer on top, not as a replacement.

---

## 3.25 SEM Autofocus Gym — NEAR CEILING (0.982), and the measurement is in-sample

Measured: pretrained ONNX RL agent exact_success **0.982**, mean 17.85 steps; greedy Laplacian hill climb
0.252; stop_at_start 0.002. 128 random starts per volume, 512 episodes over 4 volumes.

**The 0.982 is not a ceiling, it is an in-sample number.** The bundled bundle is `plain47_64_64_32_all40`,
trained on all 40 volumes, and the 4 volumes measured here (vol_01, 02, 05, 09) are inside its training
set. The repo ships `configs/folds_cv5.json` precisely so this can be done properly.

**How to prove the headroom — do this before anything else, it is one evening's work:**
re-evaluate the shipped agent under the repo's own 5-fold CV over whole volumes and report
held-out exact_success. The gap between that number and 0.982 is the entire prize, and nobody can
contest it because it uses the authors' agent, the authors' folds and the authors' scorer. If held-out
success is also ~0.98, say so and stop (the task is genuinely at ceiling and the remaining axis is step
count, 17.85 vs the ~7 a well-fitted surrogate should need). If it drops, that drop is the paper.

### Top 2 for 3.25 (after the headroom check)
1. **m-S3-13 physics-aware multi-objective Bayesian optimization** (arXiv:2601.18972, already in
   methods.jsonl under S3 for task 3.8 — **not re-added, see NOTES.md**). A surrogate over the 3D
   focus-stigmation response with a physics-informed mean function should reach the optimum in far fewer
   than 17.85 steps and generalises across specimens by construction, because it fits the response
   in-episode rather than memorising volumes.
2. **m-S6-19 Vintix II / decision-pretrained transformer** (arXiv:2604.05112) — in-context control that
   conditions on the responses already measured this episode, which is exactly the information the
   classical hill climb (0.252) throws away. Heavier: wants a GPU to train, so second choice.

Data note: the full Zenodo set is 2,688.5 MB (over the 2 GB rule); the measured run used 4 volumes
(140 MB) pulled by HTTP range. A fair CV needs all 40 volumes, so post in NOTES.md before pulling it.

---

## Cross-task threads (also posted to NOTES.md)

- One conformal/selective-risk implementation serves **3.19, 3.20, 1.18 and 3.14**. Write it once as
  `score -> threshold` with a leave-one-group-out calibration split and reuse it four times.
- One factorial-HMM implementation serves **2.11 and 1.26** (bond count and motion state are the same
  latent-chain-with-diffusivity-emission problem).
- **m-S6-07** (low-count Poisson denoising) applies wherever dose is the limit: 3.19 low dwell, 3.20
  counts=2 holograms, 1.18 noisy STEM, and outside my scope 1.25 and 1.16.
- **m-S6-04 TabPFN** is the right default for every small-n tabular decision in this hackathon, not just
  1.10: 3.19's risk head (8 ROIs), 3.14's spectrum table, 1.8's quality ranking.
- Three of my nine tasks (1.18, 3.25, and arguably 2.3 outside my scope) are judged on **held-out /
  oracle gap**, not on a raw score. For each, the winning artefact is a gap figure, not a bigger number.

## What is missing (for whoever takes this over)

1. **No measured numbers of my own.** Nothing in this file was produced by running a method; every
   number quoted is from the folder BASELINE.md files or the starters' own docs.
2. **3.19 data incomplete**: 8 of 96 HCCI members on disk. Use `scratchpad/s6/pull.py` (CRC-verified,
   resumes, skips files already present), then `scripts/download_data.py --prepare-only`.
3. **Three cheap experiments never run**, in priority order:
   (a) 3.25 held-out 5-fold CV of the shipped agent — biggest insight per minute in my whole scope;
   (b) 1.10 TabPFN leave-one-out on the baseline's own features — seconds on CPU, directly tests the
       36.6 negative result;
   (c) 1.18 oracle-vs-confidence failure-rate-coverage curve on the 252 synthetic test images.
4. **TabPFN is not installed.** `uv pip install --python .venv-shared/bin/python tabpfn` was attempted
   and did not land; free disk was 5.6 GB at the time. Check `df -h ~` first (3 GB floor).
5. No X/HN lead-hunting was done; all 20 methods come from arxiv/openalex/github and are verified IDs.
