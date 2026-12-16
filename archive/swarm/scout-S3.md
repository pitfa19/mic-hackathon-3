# Scout S3: instrument agents (3.13, 3.12, 3.22, 3.11, 3.24, 3.8, 3.6; dossiers 3.2, 3.3)

Date 2026-12-15. Methods appended: m-S3-01 to m-S3-19 in `swarm/methods.jsonl`.
Everything below about the twins was read from source (EDMORE `82263a1` and MLM3_Challenges `7043f1d`, cloned to a
scratch folder because `mlm3-agents/MLM3_Challenges` and `mlm3-agents/EDMORE` on this machine are empty skeletons).
Paper claims are from abstracts fetched through OpenAlex or arXiv. arXiv itself rate-limited this IP all session.

**Data blocker for every MLM3 task (3.11, 3.12, 3.13, 3.23, 3.24, 2.4, 2.5).** `mlm3-agents/` and `mlm3-physics/` hold
empty directory trees (56 KB). The solver must re-clone: `git clone https://github.com/christophys/MLM3_Challenges`
(40 MB) and `git clone --depth 1 https://github.com/ben-mengz/EDMORE` (214 MB), then
`pip install EDMORE/vendor/talos-twin/wheels/*.whl`.

---

## 3.13 AI Skill Factory (top priority; baseline 0.193 = 1 of 5 skills)

### What the scorer really does (`mlm3/skills.py`)

- Score per skill = success rate ÷ (1 + mean run time / 300 s). Total = mean over 5 tasks. The scored run is
  `python -m mlm3.skills skills/ --seeds 5 --first-seed 1000` (from `skill_factory/example.ipynb`), so the factory
  must never see seeds ≥ 1000.
- Tasks run **in one twin session, in order** autofocus → eucentric → C2 → find_particles → raster_count. `prepare`
  does not reset the column, so each skill inherits the previous skill's state. `eucentric_height` and
  `center_c2_aperture` call `twin.randomize=<seed>`, so every later task starts with a misaligned column (beam shift,
  C2, pivot points, eucentric error of 15 to 45 µm from `engine/core.py:randomize`, not the 2 to 15 µm the README
  says). Every skill must therefore start with a short "normalise" helper: image shift to 0, beam spread over the
  field, imaging mode, screen out.
- The ceiling is about 0.90 to 0.95 (5/5 skills at 15 to 30 s each gives 0.91 to 0.95 per skill).

### The 5 skills: output, algorithm, LLM-free code needed at score time

All five are plain `run(m, **params)` files that use numpy, scipy and scikit-image plus AutoScript calls only. No
`twin.*`, no LLM. The twin answers two **vendor** auto-functions that are legal inside a skill:
`m.auto_functions.run_beam_tilt_auto_focus(RunBeamTiltAutoFocusSettings(...))` (objective or
`FocusMethod.STAGE_Z`) and `m.auto_functions.run_aperture_centering(RunApertureCenteringSettings(aperture_mechanism_type="C2"))`
(both confirmed in the client wheel `autoscript_tem_microscope_client-1.17.0` and in `tem_twin3/handlers.py:1301-1313`).
The EDMORE routines behind them (`tem_twin3/autofunctions.py`, `tem_twin3/autoalign.py`, Apache-2.0, m-S3-01) are
the reference algorithms. Port them into numpy so the skill does not depend on the server's auto-function, and keep
the vendor call as a fallback. The jury looks at what the factory discovered, so the skill should own its algorithm.

| # | skill (task) | must output / leave | algorithm the solver codes | expected time |
|---|---|---|---|---|
| 1 | `tem_autofocus` | true defocus within ±50 nm (start ±0.5 to 3 µm, 200 kx, Au on holey carbon) | **Beam-tilt autofocus**: frames at beam tilt ±t (x, then y), phase-correlate after flat-fielding, Δf = −shift·px/(2t), rotate the shift by the per-mag image rotation, 3 to 5 iterations with t shrinking as Δf shrinks (`autofunctions.beam_tilt_autofocus`). Then one **contrast-minimum parabola** over ±150 nm (the example skill's metric) as a check. If the routine raises "no specimen contrast" (a hole), move 1 µm and retry. | 6 to 15 s |
| 2 | `eucentric_height` | stage Z with abs(eucentric error) < 0.5 µm | (a) objective to eucentric focus (`m.optics.focusing.tem.defocus = 0`, which removes the previous skill's defocus), (b) **beam-tilt autofocus with stage Z** at ≥100 kx with a spread beam (`autoalign.step_z`, tolerance 0.1 µm). Independent check / coarse start for 15 to 45 µm errors: **alpha-tilt parallax**: frames at α = ±3° at 20 kx, image shift Δy = zE·(sin α₊ − sin α₋), zE = Δy/(2 sin 3°), move Z by −zE, then (b). | 10 to 25 s |
| 3 | `center_c2_aperture` | c2Aperture metric < 0.01 | **Classic C2 centring** (`engine/auto.py:beam_core`, `autoalign` "beam" step): go to an SA mag, condense the beam (intensity near crossover, spot ~3% of field), beam-shift the spot centroid to the centre (gain measured with a 0.1 step), spread the beam to ~94% of the field, measure the centroid, move `m.optics.aperture_mechanisms.C2.position` by −centroid/gAp (gAp measured with a 0.05 step), repeat until spread-beam offset < 0.004. Restore mag and intensity. Use the FluCam (screen in), not the Ceta, for beam images. Vendor `run_aperture_centering(C2)` does the same as a 1-line fallback. | 10 to 30 s |
| 4 | `find_particles` | `{"positions_nm": [[x, y], ...]}` of particles with equivalent diameter in `size_nm` and aspect in `aspect`, within the ±3 µm box around the start stage position; F1 ≥ 0.6 with match radius 0.5·d + 5 nm | (a) normalise (image shift 0, beam spread). (b) **Calibrate image → stage**: two small stage moves (+500 nm x, +500 nm y, approached from one side for backlash), phase correlation → 2×2 matrix (absorbs image rotation, which is ≈ −94° in SA and differs per mag, and the hidden stage scale). (c) **One 4096 px frame at 14.5 kx** (field 6.9 µm, 1.68 nm/px) or 2×2 tiles at 33 kx if 10 nm needles are missed. (d) Flat-field, LoG/threshold blobs, `regionprops`: minor axis d, major axis L, area A. Equivalent diameter (volume-based, as the checker computes it): needle (L/d ≥ 3) → (1.5·d²·L)^(1/3); cube (square, high solidity) → 1.24·√A; sphere → 2√(A/π). Filter by `size_nm` and `aspect`, map pixel centroids through (b) to stage nm. | 10 to 25 s |
| 5 | `raster_count` | `{"count": n}` with abs error ≤ 15% for a 2×2 µm region (190 to 260 Au particles of 3 to 21 nm, median 7.6 nm) | Same calibration as (4). Move to the region centre. **One 4096 px frame at 43 kx** (field 2.33 µm, 0.57 nm/px) or 2×2 tiles at 74 kx with 10% overlap, stitched by phase correlation. Crop the region through the calibrated mapping, detect blobs with a multi-scale LoG (σ for 3 to 21 nm), split touching blobs with a distance-transform watershed, count. Count error is robust to a few hundred nm of position error because particle density is roughly uniform. | 8 to 20 s |

Offline truth check (run here, no twin): over seeds 1 to 8 the find_particles target is one population
(ZnO needles for aspect [3, 50]; MgO cubes, plus 1 to 2 Au, for [1, 1.6]) with 151 to 444 true particles in the box,
and raster_count has 187 to 256 true particles
(`ms.build(sample).truth(x0, y0, x1, y1)` from `EDMORE/vendor/talos-twin/tem_twin3/multiscale`, which imports without
a running twin, so the factory gets a free offline oracle for its counting code).

### Risk to test first (30 min, decides whether find_particles can pass at all)

The default instrument profile (`talos_f200x`, also `titan_3217`) loads `talos_f200x_calibration.yaml`. Its stage model
(`tem_twin3/calibration.py: Stage.move`) gives every x/y move a **hidden scale error** (picture moves
scale × asked, scale ~ N(0.84, 0.12) per move, read-back as asked), accumulated in `S.calStage` and added to the view
origin. `prepare` moves the stage up to 2 µm, so the stage read-back can be hundreds of nm away from the true
specimen position. find_particles matches within 10 to 65 nm in specimen coordinates, so a hidden offset of that
size caps F1 near 0 for any skill. Test: after `prepare(m, "find_particles", s)` acquire one frame and compare
`json.loads(cfg.get_value("twin.mtruth"))["last"]["centre"]` with `m.specimen.stage.position` for 10 seeds. If the
offset is > ~30 nm, (1) report it to the organisers (Meng Zhao): it is a genuine bench finding worth a jury slide, and
(2) check whether the bench is run with `TEM_TWIN_CALIBRATION=off`. raster_count is not affected (count only).

### Factory architecture (what the jury sees)

Claude Code (this agent) is the LLM. Runtime: zero LLM calls.

1. **Tool surface**: the twin's own MCP server (`tem_twin3/mcp_server.py`: `acquire_image`, `set_optics`,
   `move_stage`, `aperture`, `run_auto_function`, `twin_ground_truth`, `twin_randomize`) for exploration, plus a thin
   Python harness `factory/bench.py` that wraps `skills.prepare/check` (m-S3-11, TEM Agent pattern).
2. **Seed the library from mined contracts** (m-S3-04 SkillFoundry, m-S3-01): the LLM reads `autoalign.py`,
   `autofunctions.py` and the client docstrings and writes a contract per skill: inputs with units and mandatory
   flags (the task authors' own parameter-checking pattern, m-S3-12), success criterion, allowed calls.
3. **Generate → run → diagnose → repair loop** (m-S3-02 CoEvoSkills): per failure, the harness returns the log, the
   last frame, and **truth diagnostics the shipped skill cannot see** (`twin.metrics`, `twin.mtruth`, multiscale
   truth overlays of missed/false particles). The surrogate verifier is the truth-free self-check that ships inside
   the skill (e.g. autofocus re-measures the beam-tilt shift and retries if > threshold).
4. **Acceptance gate** (m-S3-03 Skill-V): a new skill version is accepted only if it passes on all development seeds
   (e.g. 1 to 20, plus 2 other specimens for find/raster) without regression. Shared helpers (normalise, image→stage
   calibration, blob detector) are their own versioned skills reused by 4 and 5 (m-S3-19 curriculum).
5. **Speed pass** (m-S3-05 LEVI or a plain grid): once 100% success, tune frame sizes, mags, tilt amplitudes and
   iteration counts to minimise mean time, with a proxy of 5 seeds and a final check on 20.
6. **Report** (m-S3-07): success vs seeds on held-out seeds 500 to 520 and on other specimens; LLM calls, tokens and
   twin seconds per working skill (logged by the harness).

Expected gain: 0.193 → 0.75 to 0.90 if the stage-offset test passes (4 skills at ~0.93 plus find_particles), 0.70 to
0.74 if find_particles is capped. Hours: 8 to 12 (skills 2 and 3 are ports; 4 and 5 are image analysis).

Runner-up methods: pure vendor-auto-function skills (1 hour, probably 3/5 skills, weak jury story); OpenEvolve-style
program search over whole skills (m-S3-05/06, too slow per evaluation for the time left).

---

## 3.12 GUI Agent (baseline 0.095, do-nothing; parse 0.175)

1. **Semantic control detector trained on the bench's own DOM truth** (m-S3-08 DeskForge recipe). `mlm3.gui_agent`
   exposes `Bench(gui, placement, layout="random", layout_seed=k, level)` and `gui_elements(bench)` (the README says
   it is for training data). Generate about 3,000 screenshots: 3 GUIs × random layout seeds × levels 1 and 2 ×
   random window drags, scrolls and opened floating panels. Store boxes, types, labels and (training only) the
   `data-act` id of each control (magUp, fUp, fStd, acq, valve, stageGo ...). Train YOLO11n (ultralytics, MPS,
   < 1 h) with type classes. Labels come from OCR (Apple Vision via `ocrmac`, or `rapidocr-onnxruntime`) inside each
   box, snapped to the label vocabulary collected from the DOM. Expected parse score 0.175 → 0.75 to 0.9.
2. **Deterministic action macros on top of the parse**, each verified by a fresh screenshot: valve (click, check the
   indicator change), acquire (gallery count + 1), magnification (OCR the read-out, step until the ratio is reached),
   beam diameter (measure the lit disc in the live image), focus (TEM: use the focus-reset control `fStd` if the
   layout has it, else contrast hill-climb; SEM: WD field + sharpness), store_image (OCR HT and stage X/Y read-outs
   into the filename), find_feature (stage arrows until a dark blob appears), run_api_sequence (regex the AutoScript
   or SmartSEM strings and map them to the same macros). Window handling: double-click the title bar to maximise,
   then scroll. Level 2: close floating panels by their × when they cover a needed control.
3. **Zero-shot grounding fallback** for unseen controls and menus: GroundNext-7B (m-S3-09, public on HF as
   `ServiceNow/GroundNext-7B-V0`, ~5 GB at 4 bit) with PéPITE token pruning (m-S3-10) for speed on the Mac.

Expected: L1 0.095 → 0.6 to 0.8, L2 lower. Hours 10 to 14. Not near ceiling.

## 3.22 Browser TEM Agent (UCF canvas app, no scorer; built-in `Goals: x/2` report)

1. **Keyboard + OCR closed loop**: every control is key-bound (letter selects a knob, W/S/A/D turn, digits press),
   so no grounding is needed. Read the F7 panel values and the F12 goal report with OCR on canvas screenshots (egui
   fonts are crisp: glyph-template OCR is exact). The F12 report is the objective success check for the demo.
2. **Image-based verification** (the brief asks how the agent checks the goal): Thon-ring fit on the F8 FFT for
   Scherzer focus (the `fit_defocus_map` code in EDMORE `autofunctions.py` ports directly), contrast metrics for
   centring. Retry with smaller steps when the first adjustment overshoots (the "first adjustment fails" demo).
3. **Claude as planner** for unseen lab scenarios (00 to 09 in the repo), calling the deterministic knob skills
   (m-S3-11 pattern). VLM grounding (m-S3-09) only if a lab needs reading the image semantically.

Expected: all labs with goals reached and a recorded recovery. Hours 6 to 10.

## 3.11 Zone-axis search (baseline example 0.0000 over 8 specimens, 525 s)

1. **Reuse the 3.13 skills**: find particle (skill 4 blob detector, pick an isolated 15 to 40 nm particle),
   eucentric height (skill 2), centring with a calibrated 2×2 stage matrix, approached from one side (backlash
   7 to 17 nm).
2. **Orientation from the nano-beam pattern, then a computed tilt**: condense to a ≤100 nm disc on the particle
   (check the dose on the FluCam first: limit 1e5 e/px/s, full well 2500 e), acquire the two-beam pattern (instant),
   find spots, take two shortest non-collinear g vectors, match lengths and angle to the known lattice of the
   specimen (sample name → structure) to get the orientation matrix, list zone axes [uvw] with |u|,|v|,|w| ≤ 3 reachable
   by the goniometer, take the nearest, convert to (α, β) and tilt in ≤1° steps, re-centring after each step.
   Fallback: hill-climb (α, β) on the symmetry of the spot pattern (m-S3-17: perception matters more than navigation).
3. **Finish**: autofocus (skill 1) to Gaussian focus, then set Δf to Scherzer (−1.2·√(Cs·λ) ≈ −66 nm for
   Cs 1.2 mm at 200 kV, read Cs from `twin.metrics` only during development), record HRTEM at 660 kx.

Expected: from 0 to roughly 0.3 to 0.5 mean (time factor /(1+t/30 min) costs about 25% at 10 min). Hours 12 to 16.
Lower priority than 3.13. Test on `MgO_small_cubes` first (fast frames).

## 3.24 SEM resolution and dose (example fails S1-a: 3.42 nm vs 2 nm)

1. **Offline probe table, then a single set-up**: in development, use the twin's `TwinColumn` probe tool to tabulate
   d50 and current against (kV, aperture, condenser, high-current). This is the calibration curve a real operator
   has. At run time, pick the setting with the most current whose d50 is ≤ 0.8 × target. No hidden state is read at
   run time.
2. **Focus and stigmate from the image autocorrelation** (m-S3-15): the autocorrelation peak width estimates the
   probe size and its ellipticity gives the stigmator direction. 1-D WD search, then 2-D stig search (BO or a
   pattern search, m-S3-06). Stop as soon as the measured width meets the target.
3. **Nyquist and dose**: mag for pixel = target/2.5, one short test frame to measure Au/C CNR, then dwell and line
   averaging so that the CNR scales (∝ √dose) to 5.5. Score 1/(1 + t/60 s), so the time budget is the whole game.

Expected: 0 → 0.5 to 0.7 mean if all three pass in 20 to 40 s. Hours 8 to 12.

## 3.8 Autonomous alignment (46.8 = TEM 93.6 + corrector 0)

- **TEM part is near ceiling**: 93.6/100. Headroom proof: cancelling the revealed misalignment scores 100
  (temview/BASELINE.md), so at most +3.2 on the leaderboard. Spend 1 to 2 hours at most.
- **Corrector (the whole upside, up to +50)**:
  1. **Amortised inverse model** (m-S3-14 VAE-EM idea): simulate ~20k Ronchigrams per hour with `challenge(seed)` +
     `reveal()` labels, train a small CNN (or VAE + regressor) mapping 2 to 3 Ronchigrams at known defocus offsets
     (breaks sign ambiguity) to the 10 knob components. Ship weights as `.npz` and a numpy forward pass if torch
     weight files are not allowed. Correct, re-acquire, re-estimate 3 to 4 times.
  2. **Physics-aware BO** for the residual (m-S3-13): objective = radius of the flat-phase "sweet spot" of the
     Ronchigram or a symmetry score. Use the rest of the 150 acquisitions.
  3. **Evolved local search** (m-S3-06 ImprovEvolve skeleton) if 1 and 2 stall.
- Expected: corrector 0 → 40 to 80, leaderboard 46.8 → 67 to 87. Hours 12 to 20.

## 3.6 CNT sizing (best baseline W1 1.141 nm from the reactor log)

1. **Measure diameters in rendered images**: acquire at about 0.2 nm/px with enough dose, ridge-filter or SAM masks
   along tubes (m-S3-16), take the wall-fringe profile perpendicular to the axis, outer diameter = outer fringe
   separation. Calibrate the measurement bias against `Truth.tubes` on the 33 train recipes.
2. **Bayesian combination with the reactor-log prior** (the catalyst size gives the prior mean). Shrink towards the
   prior when few tubes are measured.
3. STEMGym's finding (m-S3-17): raster plus a good analyst beats clever navigation, so do not build an RL navigator.
   `score.py` has no time term.

Expected: W1 1.141 → 0.3 to 0.6 nm on eval. Hours 10 to 14.

---

## Walled: 3.2 and 3.3

Dossiers in `swarm/dossiers/3.2.md` and `swarm/dossiers/3.3.md`.

## Awards relevant to this scope

- **Best Use of Valency MCP** (Valency): 750 / 500 / 250 USD (`kaliningroup.github.io/mic_hackathon_3/awards/`).
  Valency (Bond) is an MCP server that connects Claude or ChatGPT to current papers. It is judged on how well it
  helped the project, not on search counts (quoted in `github.com/priyanshumasai21/Microscopy/docs/HACKATHON.md`
  from the hackathon repo's `awards.md`). Cheap to win a slot: have the 3.13 factory query Valency when a skill fails
  (e.g. "beam-tilt autofocus failure modes") and log which paper justified which repair.
- **Anthropic**: three awards paid in Claude API credits: Overall Winner, Overall Runner-up, and **the best
  agent-driven instrument project**. 3.13 (Claude Code as the factory over the twin's MCP server) fits the last one
  directly.
