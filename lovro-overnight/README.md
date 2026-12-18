# ML for Microscopy Hackathon 3: overnight work log and deliverables

Everything here was run locally (Apple M5, CPU) on the official challenge code. The shared write-up page
(`microscopy-hackathon-3-llm-edge-analysis-oxur.pages.grok.bot`) sits behind a Grok/Cursor login and could not be read.
The challenge statements come from `repo/` (KalininGroup/2026_ML_for_Microscopy) and the linked GitHub
repositories in `ext/`. Skipped: 3.8 (done by the team) and 1.3 (a teammate's), plus tasks that need a real
instrument, an account or invitation, or multi-GB downloads (3.1, 3.2, 3.3, 3.10, 3.15–3.17). For 3.25 only 9 of the 40 SEM-FASTGym volumes (319 MB of 2.7 GB) were
fetched, by HTTP range.

Status: ✅ done · 🟡 partial (delivered, with a known gap) · 🔄 in progress · ⏸ paused.

| folder | status | challenge | result (official scorer unless noted) | read first |
|---|---|---|---|---|
| `t3.7/` | ✅ done | **3.7 TEM/STEM instrument calibration** (TEM-view ch. 1, mystery-A) | profile submitted; **86.9 mean** on 8 blind random instruments; finding: Cc/dE are not identifiable (only the focal spread is) | `t3.7/README.md` |
| `t3.9/` | ✅ done | **3.9 TEM-view physics audit** (ch. 4) | 5 reproducible findings (finding 1 split into three claims: scale normalized away for uniform crystals, SrTiO₃ thickness-blind, camera length unused): HAADF independent of thickness and camera length, fixed Debye–Waller, wrong scattering factors at small s, `acquire()` noise-free at any dose, minor bugs | `t3.9/REPORT.md` |
| `t3.21/` | ✅ done | **3.21 TwinLitho** inverse lithography | IoU **0.993** held-out (baseline 0.320), **1.000** unseen bowties (0.795), **0.959** process shift with one calibration exposure (0.082); physics-trained U-Net 0.968 in 8 ms; v2.0 virtual recipe | `t3.21/README.md` |
| `t3.24/` | ✅ done | **3.24 SEM: image at a given resolution, sampled and dosed right** | **36/36 pass, mean 0.933** (S1-a 0.910, S1-b 0.931, S1-c 0.960) | `t3.24/README.md` |
| `t3.23/` | ✅ done: tin 0.435 / 0.518, paper S2-c 0.037, S2-d 0.027 | **3.23 SEM S2: in focus everywhere + height map** | tin balls, mean over 5 seeds: S2-a **0.435**, S2-b **0.518** (example baseline 0.110 / 0.106); paper unsolved (≈ baseline); 4-task mean 0.24 vs 0.056; ablation on identical frames: the sphere fit gives ×3.3–3.7, focus selection +6–8 % | `t3.23/README.md` |
| `t1.9/` | ✅ done | **TEM-view ch. 3** (analysis against known truth) | CTF **94.2** on a held-out synthetic set (TEM-view's reference 88.7); diffraction ≈**99**; `predictions.csv`. Range rule (`rangefix.py`) fixes 2 of 4 held-out alias failures (s1 94.19 → 95.42) and changes one real case (ctf-007); it writes `predictions_fixed.csv`, and `predictions.csv` is untouched | `t1.9/README.md` |
| `t1.10/` | ✅ done | **TEM-view ch. 5: sample, instrument or beam?** | dev **100** (30/30, official formula; baseline 51.2); test: 20/18/22 predicted, 4 flagged "not sure"; ≈92–94 if the not-sure calls are the errors. Beam from physics (knock-on, critical dose); lattice-safe drift, detector and knob tests . Both dev-placed choices check out on the 14 unseen test apoferritin series: the 1→2 artefact is in all 14, and no test dose lies between 9.1 and 15.0 e/Å², so any limit in that range gives the same predictions | `t1.10/README.md` |
| `t2.2/` | ✅ done (all 3 listed tests; result: no force law is identifiable from the motion) | **2.2 Graphene interaction model: pixel scale and Si matching** | the nominal 0.3125 Å/px is **2× too large**. The raw-frame Fourier reflections (no coordinates used) give **0.155–0.157 Å/px** (8 nm field of view); the C–C bond then measures 1.409 Å; anisotropy 1.2 %. Si identities don't persist: 36 % matched at the review's 4 px (0.62 Å), 22 % turn into C even at 2 Å. Frame-to-frame motion is a random smooth distortion field (correlation length ≈ 10 Å, lag-1 correlation −0.04, MSD linear in lag), so nothing beats persistence (0.473 vs 0.469 Å) and no force law can be fitted. Static Si–C bond = 1.078 × C–C (1.53 Å projected, 3-fold Si) | `t2.2/README.md` |
| `t2.8/` | ✅ done (3 listed tests; the 352 test images not yet predicted) | **2.8 STEM → structure: development split** | training-only split grouped by **element set** (stricter than formula): 638 dev / 2,517 train rows, 0 groups or formulas shared, structure types balanced; reads no answers. Training file re-verified against the published SHA-256. On it: fusion retrieval 24.3 % pass, learned ranker 27.0 % (+17, interval [1, 33]); images have a fixed 0.0502 Å/px, so the lattice can be read from the image (median error 0.020 Å): fusion + image lattice 25.2 % (+6, [2, 11]) | `t2.8/README.md` |
| `t3.18/` | ✅ done | **3.18 AtomFab Gym: autonomous Si-in-graphene fabrication** | risk-aware expectimax planner on the published rates; **provably optimal** where exact DP fits (trimer, islands, periodic trimer). Hybrid JAX MD, 200 fresh trials: trimer **190/200**, hexagon **189/200**, our fenced hexagon **176/200** (graph planner 188/187/166, greedy 144/134/136; starter Q learner 1/500 on the hexagon). 4 verified `fabrication.zip`. Paired 500 trials: beats the graph planner on fenced hexagon (428 vs 414, p 0.04) and trimer (478 vs 470, p 0.04); the learned rate adds nothing (identical to p_md = 0) | `t3.18/README.md` |
| `t3.11/` | ⏸ in progress, paused: not submitted | **3.11 Zone-axis alignment (EDMORE TEM twin)**: full pipeline, not submitted | find, centre, nano-beam diffraction, coarse tilt grid on the diffracted fraction, Laue-circle Newton tilt, HRTEM at Scherzer. Official `score_sample`: MgO small cubes **0.54–0.89** on 4 of 5 seeds (θ 0.05–2 mrad), lacey cubes 0.77 on seed 33 (0 on 34); Au, FeOx, powder ≈0 (wrong zone). Score-factor census: orientation is the zero factor in 19 of 22 failed runs | `t3.11/NOTES.md` |
| `t3.25/` | ⏸ paused: 17 of 40 volumes; GP-UCB 329/512 vs hill climb 129/512 | **3.25 SEM autofocus + stigmation (SEM-FASTGym)**: analysis, held-out volumes | hill climb replays the team's **129/512**. The metric's maximum is the expert optimum on 8 of 9 volumes; failures are **exploration** (false local maxima), never stopping. Training-free GP-UCB **329/512** held-out, **377/640** on 5 unseen validation volumes (hill climb 160/640); 201/512 already at 15 acquisitions | `t3.25/README.md` |
| `t2.4/` | ⏸ paused: best 0.4264 < team 0.431; surrogate solver unfinished | **2.4 Recover the projection-system geometry (column oracle, L1)**: in progress, seed 211 only | MAP fit of the 18 hidden parameters to probe positions: ray-traced surrogate fit, then image-based polish (`solve24f.py`). Official score **0.374** (team's four-shot ridge 0.431). At the truth the objective is at the noise floor (χ² 129 vs 1.6·10⁸ at nominal), so the measurement identifies the column; the remaining error is a z-position / lens-gain valley (rotations exact) | `t2.4/README.md` |

## Environment

Paths are relative to each script's file: the code expects `ext/` and `tv/` (below) next to the task folders, so put them
next to `t3.*` (or symlink them there). Scripts can be run from any working directory.

* `.venv/` (uv, Python 3.13): numpy, scipy, scikit-image, torch (CPU), abtem, matplotlib, …
* `tv/TEM-view` (commit 54f8bba, the hackathon pin, with the kit's patch) and `tv/TEM-view-hackathon-2026` (kit and
  challenges). These are copies, so the team's 3.8 folder is untouched.
* `ext/`: MLM3_Challenges (GeminiSEM harness), EDMORE (SEM twin, needed by the harness), TwinLitho, and others
  that were cloned but not used.

## Highlights for the pitch

1. **3.24 never fails** (36/36), with a frame budget tuned for pass rate first. It works from images and read-backs only,
   so it runs unchanged on the real GeminiSEM.
2. **3.21:** optimising the scored quantity (the developed pattern) instead of exposure squared error lifts IoU from
   0.32 to 0.99. The shift split cannot be solved open-loop; one calibration exposure solves it (0.96).
3. **3.7/1.9 physics findings:** Cc and dE are degenerate in TEM-view (score Δ instead). The reference CTF fitter's
   "small bias" is a constant −1.06 nm defocus offset that two independent fitters both see, so it sits in the twin.
4. **3.23:** the twin's tin balls are full spheres. Segmentation plus a sphere model beats depth from focus by 5–8× in
   height error, with 3–8 frames.
5. **3.18:** the rates the agent needs are in the observation, so planning beats learning. Exact DP certifies the planner as optimal on the small targets, while the starter's tabular Q learner collapses on six atoms (1/500) even with 13× more training.
