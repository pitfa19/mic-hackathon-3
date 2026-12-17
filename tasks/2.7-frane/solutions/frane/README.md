# AFM digital twin, contact and tapping mode (task 2.7, simulation only)

**Everything here is simulation. Nothing was tested on a real instrument. The twin does not diagnose scans: two diagnosis tests failed (below).**

## What this is

`afm_twin/` is a runnable Python twin of an atomic force microscope in two modes, with a small API, an offline page with a live force needle, and written checks.

- **Contact mode:** Hertz contact with adhesion, cantilever deflection lag, deflection noise, z-piezo (second order) with electronic delay, PI feedback, sphere-and-cone tip shape, thermal drift in x, y and z.
- **Tapping mode:** driven cantilever (point mass, first mode), van der Waals attraction plus Hertz/DMT repulsion with optional contact viscosity, lock-in amplitude and phase, PI amplitude feedback, height, amplitude, phase and peak-force images, the same drift and tip shape.

## One entry command

```sh
uv run reproduce.py            # about 2 minutes. Or: python3 reproduce.py  (needs numpy, scipy, matplotlib)
uv run reproduce.py --page     # also rebuilds page/afm_twin.html, adds about 6 minutes (the 8 stored tapping images)
```

It compiles the C kernels, runs the unit tests, the known-answer checks, the post-hoc follow-ups, the trends against formulas, the comparison with published results and the figures, then prints a pass/fail table (failures stay in it) and a SHA-256 of all numbers (`results/results.sha256`, identical on a second run). Results go to `results/`.

**C compiler:** the kernels (`afm_twin/c/*.c`) are compiled on first use with `$CC`, `cc`, `clang` or `gcc` into `afm_twin/_build/` (or a temporary folder). Nothing is downloaded and no compiled file is stored in the repository. Without a compiler, contact mode falls back to a slow pure-Python kernel (same equations, coarser time step, within a few percent on small scans: `tests/test_package.py`); tapping mode stops with a message that says what to install (macOS `xcode-select --install`, Debian/Ubuntu `sudo apt install build-essential`). `AFM_TWIN_BACKEND=python` forces the fallback. Windows is not supported.

## API in five lines

```python
from afm_twin import Sample, Tip, Material, Contact, Tapping, Drift, scan, contact_stability_limit
smp = Sample.particles(seed=1, size_nm=500.0)                                   # also flat, ramp, step, grating
res = scan(smp, Tip(radius_nm=10), Material(E_star=1.0), Contact(setpoint_nN=2.0, speed_nm_s=2000, gain_per_s=3000))
res.height_trace, res.height_retrace, res.error_trace, res.force_peak_trace, res.peak_force, res.height_error_rms()
res = scan(smp, Tip(10), Material(1.0), Tapping(setpoint_ratio=0.8, speed_nm_s=2000, gain_per_s=1500))   # amplitude_*, phase_* channels
```
Units: nm, nN, N/m, GPa, seconds. One setting at a time can be changed (gain, speed, setpoint, tip radius, stiffness, adhesion, drift, cantilever k, Q). See `notebooks/01_afm_twin_cause_and_effect.ipynb` (executed, five examples) and `afm_twin/core.py`.

## Page

`page/afm_twin.html` (single file, no network): sliders with a short explanation each, three presets (good scan, gain too high, blunt tip), 64 x 64 image with colour bar in nm, trace/retrace line next to the true surface, and a needle that follows the peak force of the pixel being scanned and turns red over a limit. **Contact tab: live physics in the page** (a line-by-line JavaScript port of the Python kernel; about 100 ms per frame). **Tapping tab: 8 stored images** from the Python twin (4 setpoints x 2 speeds), not live. Agreement test (`page/page_agreement.py`, needs node): page physics against Python on the same embedded surface with noise off, 7 settings, worst difference 7e-14 of the image rms and 2e-16 in peak force. This checks the port, not the physics. With noise on, the page uses its own random generator (same size, different values). Looked at in headless Chromium for both tabs and all presets.

## Results (written criteria, 25 items: 19 pass, 6 FAIL)

Criteria and predictions were written before each run (`diagnosis/PLAN2.md`). The full table is in `results/summary_pass_fail.json`.

| Item | Prediction or criterion | Result |
|---|---|---|
| Contact lag error | slope x speed / gain | within 2e-7 (18 runs, soft and hard sample) |
| Tapping amplitude lag | same formula | within 3e-5 |
| Loop stability limit | Nyquist formula, 7 stiffnesses, 5 loads | simulated within 1.5 % |
| Edge width vs tip radius | sphere profile | contact 2.6 %, tapping 27 % (limit 30 %) |
| Drift | z ramp = rate x time | within 1e-14 |
| Cantilever ring-up | 2Q/omega0 | within 3e-5 |
| Tapping free resonance, phase far from surface, mean force = k mean(x), time step | formulas | pass |
| **Energy balance (tapping)** | no loss: dissipated energy < 0.001 nN nm | **FAIL** at 256 steps per period (0.0126). Post hoc, finer steps: 0.0037 at 512, 0.0009 at 1024, 0.0002 at 2048 (`results/checks_energy_posthoc.json`). The phase relation itself held to 0.001 throughout |
| **Two branches (tapping)** | 95 % of points agree attractive/repulsive | **FAIL** 94.3 %. The 6 misses touch the surface with a net attractive force; post hoc a force-based rule agrees on 106 of 106. Hysteresis at A0 = 5 nm predicted above 0.2 A0: **FAIL** (0.145) |
| **Gain on a real image** | log-log slope -1.3 to -0.7 | **FAIL** (-0.42; tip-shape floor) |
| **Tapping peak force vs setpoint** | rises monotonically | **FAIL** (rises, then plateaus at 3.7 nN) |
| **Tapping phase vs stiffness** | phase falls | **FAIL**, wrong prediction: with no loss the energy balance fixes sin(phase) = A/A0 |
| **Tapping peak force vs adhesion** | rises | **FAIL**: above 0.15 nN nm the 0.8 setpoint is held on the attractive branch without touching |

## Comparison with published work (read for this package)

- **Garcia and San Paulo, Phys. Rev. B 60, 4961 (1999)** (open PDF at wp.icmm.csic.es/forcetool; read sections I-V): same point-mass DMT model; R 20 nm, Q 400, f0 350 kHz, k 40 N/m, SiO2. They report steplike amplitude transitions for A0 = 10 and 30 nm and a continuous one for 60 nm, with the transition at zc/A0 = 0.67 (10 nm) and 0.97 (60 nm), and intermittent contact inside the attractive regime. The twin (E* 49 GPa, H 6.4e-20 J, a0 0.165 nm, my assumptions) gives continuous curves for all three amplitudes and contact onset at zc/A0 = 1.0, 0.975, 0.975. **It matches the large-amplitude case (0.975 against 0.97) and does not reproduce the steplike transitions at 10 and 30 nm.** A first run with a0 = 0.3 nm is kept (`results/compare_literature_a0_0.3.json`). Cause not found: the published adhesion, a0 and modulus are not all stated in the text I read. Measures were fixed before the run (`scripts/compare_literature.py`).
- **Sahin, arXiv:0712.2833** (read): measured force waveforms agree with the steady-state equations for a 70 kHz cantilever, and an attractive regime can contain intermittent contact while the net interaction stays attractive. This matches the six touching-but-attractive points of the failed branch check.
- **Villarrubia, J. Res. Natl. Inst. Stand. Technol. 102, 425 (1997)** (PMC4882144, read abstract and sections 1-3): the image is the dilation of the surface by the tip, which is what `dilate` computes.
- **Orun et al., arXiv:1204.3013** (read) reports Albrecht et al., J. Appl. Phys. 69, 668 (1991): cantilever time constant 2Q/omega_n. I did not open Albrecht itself. Cleveland et al., Appl. Phys. Lett. 72, 2613 (1998), the phase-dissipation relation, I know only as cited by Sahin; the check here uses the power balance of a driven damped oscillator, derived in `scripts/checks_tapping.py`.

## Diagnosis failed twice

Could a model name the hidden cause (gain too low or high, too fast, drift, blunt tip, nothing wrong) from the images? Both tests were written before scoring and **failed** (`diagnosis/`):

- From one scan, 240 unseen cases: 68.8 % correct (80 % needed), "nothing wrong" left alone in 30 % (90 % needed). Smooth surfaces were read as a blunt tip.
- With one extra scan at other settings and two new surface types, 180 unseen cases: 76.1 % acceptable (85 % needed), "nothing wrong" not blamed in 43 % (90 %), and the probe scan broke its force limit in 6.1 % (5 % allowed). The extra scan did add 12.8 points over one scan.
The diagnosis is not part of this package's claims.

## Limits

One twin, no real scan, no calibration to an instrument. Point-mass first mode only. Instrument constants (piezo, delay, noise) are assumed round numbers. Contact adhesion has no hysteresis. Surfaces are synthetic.

## Layout

`afm_twin/` package and C kernels; `reproduce.py`; `scripts/` checks, trends, comparison, figures, notebook builder; `tests/`; `page/` page sources and the built page; `notebooks/`; `results/` outputs of `reproduce.py`; `diagnosis/` the two failed diagnosis tests (code, plans, hashes, stored verdicts; the large case tables are not stored); `requirements.txt`.

Credits: numpy, scipy, matplotlib; the papers above. AI tools: Claude (coding assistant).
