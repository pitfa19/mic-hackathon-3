# 3.11 Zone-axis alignment: working notes

**Status: in progress, paused (17 Dec, at the user's request).** Full pipeline built; not submitted.

The solution is `za_sol.py`. `sol.py` and `za_mini.py` are earlier drafts. Pattern analysis is in `nbdlib.py`; the
`t_*.py` / `ana_*.py` files are development scripts.

Scores come from the official per-specimen scorer `mlm3.zone_axis.score_sample`, via `t_run.py` (one specimen) or
`t_batch.py` (several; JSON lines in `logs/batch.jsonl`). The truth is read only in the dev scripts, never in
`za_sol.py`.

Score per specimen = found × images × max(0, 1 − θ/10 mrad) × focus × camera / (1 + t/1800).

## Pipeline (`run()`)
1. **Reset and eucentric height.** Stage z = α = β = 0 and image shift 0, then the 3.13 eucentric skill.
2. **Particle centring.** LoG blobs at 21.5 → 46 → 94 kx, with a stage Jacobian measured at each magnification.
3. **Crossover beam.**
   - Spot 9; the intensity that maximises the FluCam peak, centred on the screen.
   - `beam_to_image_centre`: the screen and camera centres differ by up to ~100 nm. A slightly spread beam is imaged
     on the Ceta, and a beam-shift Jacobian from two probes moves it to the camera centre. If the result is not
     better, the shift is reverted.
4. **NBD.** The camera length is chosen from the screen current so the disc rate is < 0.5 × the damage rate.
5. **`beam_search`.**
   - Spiral of beam-shift offsets (beam shift is in specimen metres) with a ~27 nm beam.
   - The signal is diffraction (≥ 1 disc), then 3×3 refinements at 12/6/3 nm.
   - Within 40 nm when step 3 worked, since farther out it is a different particle; 210 nm otherwise.
6. **Coarse tilt search.**
   - The signal is the diffracted fraction (discs / transmitted disc), smoothed over about one grid step. Disc
     count misleads on thick crystals.
   - Facet cubes: ±3° at 1°. Random orientations (Au, FeOx, powder): ±9° at 1.5°, then ±1° at 0.5°.
7. **Fine alignment.**
   - Newton on the Laue-circle centre C (corrected by the ZOLZ net origin o), with a fixed tilt response
     `TILT_RESPONSE` measured online.
   - Trust region: a step that makes |C| worse is taken back and the radius halved. A fit > 20 mrad is not trusted,
     so a 0.25° local grid runs instead.
8. **Final steps.**
   - Restore the imaging beam.
   - Final centring at 245 kx with **image shift**. It is exact (no backlash), and the scorer's field centre follows
     it. An edge-energy detector is used because Fresnel outlines, not dark blobs, show at this magnification.
   - Defocus = Scherzer (−60.7 nm). At the eucentric height the readout 0 is Gaussian focus to within 1 nm. A
     contrast autofocus on a crystal was off by up to 350 nm.
   - One 660 kx HRTEM frame, saved as .npy.

No over-exposed or damage frames in any run: the camera factor is 1.0 throughout.

## Results (official scorer, development seeds; full history in `logs/batch.jsonl`)
The code changed between runs, so a row is the version of that moment. The best run per case:

| specimen | seed | score | θ (mrad) | found | what limited it |
|---|---|---|---|---|---|
| MgO_small_cubes | 32 | 0.691 | 0.15 | yes | focus 0.78 |
| MgO_small_cubes | 33 | 0.536 | 0.26 | yes | focus 0.60 |
| MgO_small_cubes | 34 | 0.622 | 1.95 | yes | |
| MgO_small_cubes | 35 | 0.890 | 0.2 | yes | |
| MgO_small_cubes | 36 | 0.766 | 0.05 | yes | |
| MgO_small_cubes | 37 | 0 | 58.6 | yes | zone outside the ±3° grid, or a wrong crystal (not diagnosed) |
| MgO_cubes_on_lacey | 33 | 0.769 | 0.12 | yes | (477 s, slow twin) |
| MgO_cubes_on_lacey | 34 | 0 | 2.35 | **no** (0.50) | final centring chased lacey edges |
| MgO_Au_ZnO_powder | 33 | 0.173 | 7.39 | yes | fine fit "far" on a thick cube; grid only |
| Au_on_holey_carbon | 33 | 0 | 89.6 | yes | last run; same seed reached 0.97 mrad + centred in a step-by-step check (≈ 0.85) |
| Au_on_holey_carbon | 34 | 0.005 | 9.94 | yes | fine fit "far"; grid only |
| FeOx_core_shell | 33 | 0 | 40–151 | yes | beam not on a crystal / fit never locks on hematite |
| Ag_nanoprisms | 33 | 0 | – | no | centring locks on lacey junctions |

Not run: nanotubes_on_lacey, needles_on_holey. The official `evaluate()` run over all 8 specimens (seeds 2026+i) was
not done; on this evidence it would average roughly 0.1–0.25.

**Status when the time box ended (17 Dec, 01:45):** facet MgO cubes work on most seeds. Random orientations reach
the zone in step-by-step checks (Au 33: 0.97 mrad), but end-to-end runs still fail on one of three fragile steps
listed under Open.

## Findings that cost time
- The FluCam (screen) centre is not the camera centre: a crossover centred on the screen missed 14 nm cubes by
  90–120 nm.
- The image shift in diffraction mode moves the beam off the particle: never centre the pattern with it. In imaging,
  image shift moves the scored field (50e-9 ≈ 10.4 nm, rotated, the same at every magnification).
- The ZOLZ origin o is offset from the transmitted disc (~30 px) by beam-tilt misalignment. The error signal is
  C + o, which removed a constant 2.5 mrad bias.
- Friedel symmetry and disc count rank tilts worse than the diffracted fraction. Checked on truth-labelled grids
  `scratch/rgrid_*.npy` and `scratch/grid_g2.npz`.

## Open (in order of expected gain)
1. **Which particle the beam is on.** The ≥ 1-disc beam search sometimes accepts carbon noise (FeOx) or a neighbour
   40 nm away (Au 33, last run). Requiring 2 discs lost the 8 nm Au particle. A better test would compare the pattern
   with the amorphous halo, or check the particle in a 245 kx image at the beam position.
2. **Final centring.**
   - The image-shift loop is exact, but the detector at 245 kx confuses lacey strand edges with a 25 nm cube.
   - A crystal on its zone axis is a faint ring (no objective aperture).
   - The 94 kx view registration has a low correlation peak (0.02–0.06) and moved a particle the wrong way once.
   - Idea: centre on the particle at 94 kx before tilting, then use only the drift measured by the beam tracker
     (< 2 nm over 9° on seed 33) instead of image registration.
3. **Laue fit on thick or complex crystals.** It is "far" on 25 nm MgO (dynamical) and never locks on hematite, so
   those runs end on the 0.25° grid (5–10 mrad). A finer 0.1° frac grid, or the C direction alone, should get under
   5 mrad.
4. **Sparse specimens on lacey** (Ag prisms 3/µm², ZnO needles 0.8/µm², nanotubes 1.5/µm²).
   - The blob centring locks on lacey junctions.
   - A large-spread NBD survey is **not** safe: a near-parallel beam concentrates the transmitted spot on a few
     pixels and would trip the damage rate. These need an image detector that rejects strands.
   - Survey frames with truth are in `scratch/survey_Ag_nanoprisms_33_21500.npy`.

Tilting drift is not the problem: the beam moved < 2 nm on the specimen over ±9° (seed 33, eucentric). The
`BeamTracker` stays in as a guard.

## Which score factor is zero, per run (board decision: "check which score factors are zero on each saved specimen")

The table covers all 29 scored runs in `logs/batch.jsonl` (official `score_sample`). These runs come from different
code versions during development, so they are a census of failure modes, not of the final code.

The score is the product found × images × max(0, 1 − θ/10 mrad) × focus × camera × 1/(1 + t/1800). Three of those
factors are never the problem:
* **images** is 1 in every run;
* **camera** is 1.0 in every run (no over-exposed or damage-risk frames);
* **focus** is never zero (0.59–1.00), and **time** costs ×0.79–0.92.

So every zero comes from **orientation** (θ ≥ 10 mrad) and/or **found** (the particle is more than ¼ of the field
from the centre).

| specimen | runs | scored > 0 | orientation = 0 only | found = 0 only | both zero |
|---|---:|---:|---:|---:|---:|
| MgO_small_cubes | 6 | 4 | 2 | 0 | 0 |
| MgO_cubes_on_lacey | 5 | 1 | 2 | 1 | 1 |
| Au_on_holey_carbon | 7 | 1 (0.005) | 5 | 0 | 1 |
| FeOx_core_shell | 6 | 0 | 6 | 0 | 0 |
| MgO_Au_ZnO_powder | 4 | 1 (0.173) | 0 | 2 | 1 |
| Ag_nanoprisms | 1 | 0 | 0 | 0 | 1 (not found; no θ measured) |
| **all** | **29** | **7** | **15** | **3** | **4** |

* **Orientation is the dominant zero factor (19 of 22 zero runs).**
  * The randomly oriented specimens (Au, FeOx) almost always end 14–151 mrad off: the coarse search picks the wrong
    zone, or a zone on the wrong crystal.
  * On the cube specimens, θ is either < 2 mrad (scores 0.54–0.89) or 37–59 mrad: a zone outside the ±3° coarse
    window.
* **Finding is the second factor (7 runs)**, concentrated on the sparse or mixed specimens (powder, lacey, Ag). On 3
  of those runs the orientation was already inside 10 mrad, so the loss is pure final centring. On the powder, the
  run at θ 5.9 mrad would have scored about 0.21 if centred.
* nanotubes_on_lacey and needles_on_holey have no saved run.
