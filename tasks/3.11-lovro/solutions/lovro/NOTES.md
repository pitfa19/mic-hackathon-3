# 3.11 Zone-axis alignment: progress notes (not a submission)

**Update, 16 Dec:** superseded by `za_sol.py` (method in `za_mini.py`). Saved runs and which score factor is zero: [FACTORS.md](FACTORS.md).

Status: **stopped after about 1.5 h**. The pieces below work on the EDMORE TEM twin, scored with the practice truth
for checking only. Orientation determination and the tilt loop are not written, so `sol.py` does not yet score.

## Setup that works
* `uv pip install playwright==1.56.0 websockets` into `.venv` (this matches the cached Chromium build 1194). Then
  `TEM_TWIN_LEAN=1 python -m tem_twin3 --headless` in `ext/EDMORE/vendor/talos-twin` gives AutoScript on 7524.
* `cfg.get_value('twin.lod=meso')` keeps frames at about 0.5 s during development.

## What works (`sol.py`, test scripts `t_*.py`)
1. **Eucentric height from the particle walk** (`sol.eucentric`). Two frames at α ± 0.5° (1024 px, 0.5 s, 21.5 kx)
   at **objective defocus −30 µm**. In focus the support has no contrast and the correlation fails; that cost an
   hour. The walk is (Z − Z_euc)·sin Δα along one image direction. A linear fit over the Z steps converges in 6–13 s
   from −28 µm to < 0.05 µm (seeds 11, 12, 13). A frame that is mostly a hole has no features: survey at 21.5 kx first.
2. **Survey and centring** (`find_particles`, `calibrate_stage`, `centre_on`). LoG dark-blob detection at
   21.5 → 46 → 94 kx, with a 2×2 stage→image Jacobian from two test moves at each magnification. This puts a crystal
   within 2–7 % of the field centre in about 40 s. The detector over-detects (noise blobs); it needs a size and
   contrast filter.
3. **Column alignment**: `tem_twin3.autoalign.AutoAligner(m).run(fix=True)` (allowed by the README). It takes 229 s
   and fixes beam shift (0.55 → 0.002), pivot points, gun, C2 stigmator and the SA aperture (22.7 → 3 µm). It fails on
   Z (hole in view) and rotation centre. It **leaves the SA aperture inserted**: retract it before imaging.
4. **Safe nano-beam diffraction** (`sol.NBD`). After alignment the crossover (spot 9, intensity ≈ 0.48) lands on the
   optical axis. The camera length is chosen from the FluCam disc radius and the screen current. In this twin
   **diffraction pixel sizes are in 1/m, not rad**: the example notebook's `* 1e3` mrad formula gives nonsense, so
   convert with λ. CL 0.59 m (±8.6 nm⁻¹) keeps the central disc at 4.6×10⁴ e/px/s (limit 10⁵) and 43 % of the full
   well. No over-exposed or damage frames.

## What is missing
* **Orientation from the pattern.** The convergent beam (1.3 mrad semi-angle) gives Bragg *discs*, and on a 20 nm
  MgO cube about 49 mrad from [001] the visible discs form an offset net, not a simple Laue circle. The plan was an
  orientation fit against the known lattice: a grid over rotations, scoring predicted excited reflections
  (|s_g| < 1/t) against the detected discs. Then one test tilt calibrates the detector-to-stage rotation, and tilts
  go to the nearest |uvw| ≤ 3 zone in ≤ 1° steps, re-centring after each.
* Final Scherzer focus. After the Z correction the true defocus ≈ the readout, so setting −60.7 nm should be close.
  An HRTEM frame at 660 kx (atomic level, 7–45 s, up to 6 GB), saved as .npy, and end in imaging mode.
* The other seven specimens (needles, prisms, nanotubes, core-shell, powders).

Time budget per specimen: alignment 230 s + height 10 s + centring 40 s + about 30 NBD patterns at 3 s, i.e. about
6 min before the HRTEM frames. That gives a time factor of about 0.8 if the orientation step works.
