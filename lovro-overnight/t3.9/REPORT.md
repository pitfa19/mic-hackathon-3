# TEM-view physics audit (challenge 3.9 / TEM-view challenge 4)

**TEM-view commit:** `54f8bba11a448ea0872020695580ede2923d27b8` (with the kit's patch applied)
**Reproduce everything:** `python probe2.py`, `python probe4.py`, `python probe5.py`, `python f_dw.py`, `python fe_check.py`, `python figures.py` (each runs in under a minute; `env.py` points at the kit).

![findings](findings.png)

Five findings, ordered by physical significance. Each one has a few-line reproduction, the physics that says what
should happen, how big the error is, and where in the code it lives.

---

## Finding 1: HAADF scale, SrTiO₃ thickness and camera length (three separate claims)

The original single claim, "HAADF does not depend on thickness or camera length", mixed three effects. It is split
here, with the evidence for each. Raw numbers are in `f_split.json` (`probe4.py`) and `f_equal.json` (`probe5.py`).
The evidence table is at the end of this report.

```python
import temview_kit as tk
tem = tk.connect()
for sp in ("sto", "si", "au"):
    for t in (2, 10, 40, 80):
        tem.set(mode="stem", specimen=sp, corrector=True, fov_nm=5, convergence_mrad=22, detector="haadf", thickness_nm=t)
        I = tem.acquire().arrays["image"]; print(sp, t, I.mean(), I.max())
for L in (300, 1000, 4000):
    tem.set(specimen="sto", thickness_nm=10, camera_length_mm=L); print(L, tem.state()["detector_mrad"])
```

### 1(a) The absolute HAADF scale is normalized away for uniform crystals

* **Observed:** the frame maximum is fixed to 4 digits at every thickness (SrTiO₃ 0.332, Si 0.609). The Si mean
  drifts only slightly (0.085 → 0.076 from 2 to 80 nm).
* **Physics:** thin-specimen HAADF grows linearly with the atoms in a column, I ∝ t·Z^n (Pennycook & Jesson,
  *Ultramicroscopy* 37, 14 (1991)). It then saturates sub-linearly through channelling (LeBeau et al., *PRL* 100,
  206101 (2008), absolute-scale STEM). It never stays constant.
* **Cause:** `js/sim.js`, STEM image (around lines 399–404). The high- and low-angle maps are each **divided by their
  own maximum** (`maps.zHi[i] / mh`, `maps.zLo[i] / ml`) before mixing. For a uniform crystal, thickness is a global
  factor of the map, so it cancels.
* **Scope:**
  * Absolute-scale quantification (atom counting against a dose-normalized cross-section) is impossible.
  * Within-image contrast is **not** frozen by this mechanism: Si column/background contrast still rises from 29.5 to
    48.5 between 2 and 80 nm.
  * **Au on C is not affected.** The particle/support mix changes with thickness, so both its level and its contrast
    move. The earlier claim for Au on C is withdrawn.
* **Fix:** keep an absolute scale. Normalize by the incident dose and a per-element cross-section σ(Z, θ_in, θ_out),
  not by the image maximum.

### 1(b) SrTiO₃ HAADF ignores thickness completely, including within-image contrast

* **Observed:** from 2 to 80 nm the SrTiO₃ images are **bit-identical**: mean 0.05979, max 0.33223, p95/p5 contrast
  10.59 at every thickness.
* Equal Sr columns agree to 0.8–0.9 % CV with integrated intensity, with no position dependence: the left/right
  difference is 0.0 %, and gradients are ≤ 0.35 % over four fields of view.
* The 10 nm and 40 nm statistics are identical to the last digit (`probe5.py`).
* **Why this is separate from 1(a):** normalization by the maximum removes a global factor. It can't make
  column/background contrast exactly constant, as Si shows. Real HAADF column/background contrast changes with
  thickness through channelling and background (diffuse) scattering. So for SrTiO₃ the thickness has no effect at
  all, which points to the thickness not entering the SrTiO₃ HAADF map.
* **Scope:** wedge or thickness-series exercises on SrTiO₃ show no change at all.

### 1(c) Camera length does not set the HAADF detector angles

* **Observed:** at camera lengths of 300, 1000 and 4000 mm, `detector_mrad` stays at [66, 200] and the image is
  unchanged (mean 0.060, max 0.332, contrast 10.59).
* **Physics:** the collection angles are the detector radii divided by the camera length, θ = r/L. A 4× longer
  camera length divides the inner angle by 4 and moves the image from HAADF towards LAADF/ABF contrast. That is how
  operators choose between Z-contrast and strain contrast.
* **Cause:** `S.detIn`/`S.detOut` are set directly in mrad and never derived from `S.camL`. Only the profile's
  `camLCal` enters: `f = clamp((detIn/camLCal/alpha − 1)/2, 0, 1)`.
* **Independence:** this holds whatever the image scaling, so it doesn't depend on 1(a).
* **Fix:** let `detIn`/`detOut` follow `r_det / (camL·camLCal)` for a fixed physical annular detector, with presets
  setting the camera length.

### How much it matters

| claim | affects | severity |
|---|---|---|
| 1(a) | absolute-scale HAADF / atom counting, for every uniform crystal | medium: relative contrast survives |
| 1(b) | any thickness study on SrTiO₃ | high for that specimen: no thickness signal at all |
| 1(c) | detector-angle selection in STEM | high: a standard operator control does nothing |

---

## Finding 2: the Debye–Waller factor in diffraction is fixed (B = 0.4 Å²) for every element and temperature

### Reproduce
```python
for holder, T in (("ln2", 90), ("room", 293)):
    tem.set(mode="diff", specimen="au", camera_length_mm=1000, holder=holder, temperature_K=T)
    P = tem.acquire().arrays["pattern"]   # integrate rings: see f_dw.py
```
| Au ring | 111 | 200 | 220 | 311 | 222 | 400 | 331 | 422 |
|---|---|---|---|---|---|---|---|---|
| twin I(96 K)/I(293 K) | 0.979 | 0.986 | 0.985 | 0.997 | 1.027 | 1.034 | 1.081 | 1.053 |
| Debye model | 1.038 | 1.051 | 1.104 | 1.146 | 1.160 | 1.219 | 1.265 | 1.345 |

### What should happen
I_hkl ∝ exp(−2B s²) with B = 8π²⟨u²⟩. For Au (Θ_D = 165 K) the Debye model gives B = 0.63 Å² at 293 K and
0.22 Å² at 96 K, so cooling raises the 422 ring by 35 % and the 111 ring by 4 %. The twin's changes (−2 % to +8 %)
come only from the real-space atom-width blur and are not even monotonic in g.

### Why it happens
`js/physics.js` line 126: `fElec(Z, s) = (…) * Math.exp(-0.4 * s * s)` is used in `structF` for every element,
whatever the holder temperature; the temperature-dependent `u2r` (`holder.js`) only reaches the image-mode maps.

### How much it matters
Cryo vs room-temperature or in-situ heating diffraction (a selling point of the holders in the twin) shows no
thermal damping of high-order rings; any Debye–Waller or temperature measurement from ring intensities is wrong by
up to 30 %. Au's real room-temperature B (0.63 Å²) is 60 % larger than the fixed 0.4 Å².

### Suggested fix
Pass `B(T, element) = 8π² ⟨u²⟩(T)` (Debye model with per-element Θ_D, or tabulated values) into `fElec` from
`sim.thermal()`, which already computes `u2r`.

---

## Finding 3: the electron scattering factors are off by up to 2× and have the wrong shape

### Reproduce
`python fe_check.py` compares `fElec` (js/physics.js:126) with the Lobato (2014) parametrization in abTEM.

| element | s = 0 | 0.2 | 0.3 | 0.5 | 1.0 | 1.5 Å⁻¹ |
|---|---|---|---|---|---|---|
| C: twin / Lobato | 0.56 | 0.83 | 1.09 | 1.40 | 0.63 | 0.32 |
| Ti | 0.47 | 0.99 | 1.26 | 1.41 | 0.63 | 0.34 |
| Sr | 0.49 | 1.16 | 1.47 | 1.57 | 0.64 | 0.35 |
| Au | 1.11 | 1.46 | 1.66 | 1.66 | 0.69 | 0.37 |

(Lobato has no Debye–Waller damping; with the same exp(−0.4 s²) the high-s ratios become 0.84, 0.82, 0.86, 0.92.)

### What should happen
Tabulated factors (Doyle–Turner, Peng, Kirkland, Lobato) agree with each other within a few percent and obey the
Mott–Bethe limit f_e → 0.02393 (Z − f_x)/s². The twin's form `0.3 Z^0.8 e^{−3.5 s²} + 0.0239 Z/(s²+1)` halves
f_e(0) for light and medium elements and inflates it 1.5–2× at s = 0.3–0.5, where the first rings of most crystals
sit.

### How much it matters
Kinematic ring/spot intensities: the ratios between low- and high-order reflections are off by tens of percent,
so structure identification by intensities (challenge 3 data, phase ID) carries a model error. The extinction
distance is calibrated to one point (Au 111 ≈ 18 nm, `physics.js:137`), so ξ_g for other reflections and other
elements inherits the error.

### Suggested fix
Use a standard parametrization (Lobato 5-term or Kirkland 3+3, ~10 numbers per element; abTEM's tables are MIT
licensed) times exp(−B(T) s²).

---

## Finding 4: `acquire()` returns noise-free images at any dose, even with `realistic=True`

### Reproduce
```python
for real in (False, True):
    for dose in (1, 40, 400, 4000):
        tem.set(mode="tem", specimen="au", fov_nm=20, defocus_nm=-100, dose=dose, realistic=real)
        a, b = tem.acquire().arrays["image"], tem.acquire().arrays["image"]
        print(real, dose, a.mean(), a.std(), abs(a - b).max())
# -> identical numbers for all 8 rows, and two acquisitions differ by exactly 0
```

### What should happen
At 1 e/Å² and 0.89 Å pixels, each pixel receives 0.8 electrons; the shot noise (1/√N ≈ 112 %) dominates the 41 %
phase contrast. Dose is the one parameter that decides what can be measured (low-dose cryo-EM, beam-sensitive
materials). The kit's own mystery data add Poisson noise externally (200 counts per pixel), which shows the
designers expect it.

### How much it matters
Any script that studies dose (dose-efficient alignment, CTF fitting vs dose, the dose series of challenge 1.9) gets
perfect images from the API and draws wrong conclusions; the challenge-2 alignment budget is easier than on a real
instrument because every acquisition is noise-free.

### Suggested fix
In `collectData` (`js/export.js`), when `realistic` is on (or always, for detector images) draw Poisson counts
with λ = image × dose × pixel area × DQE-weighted gain, as the live view already does for EELS and ED frames
(`sim.js` uses `P.poisson` there).

---

## Finding 5 (minor): focal-spread formula and input validation

- `profile.js:focalSpread` multiplies the lens-current term 2ΔI/I by the relativistic factor
  (1 + eV/mc²)/(1 + eV/2mc²), which belongs only to the energy terms (ΔE/E and ΔV/V). At 200 kV it overstates the
  lens-current contribution by 16 %.
- Cc and dE enter **only** as their product in the focal spread (no EELS zero-loss data in a TEM calibration), so
  a TEM focal series cannot separate them. Our challenge 3.7 fit shows the resulting degeneracy explicitly; the
  calibration UI should say so, or ask for a ZLP spectrum.
- `tem.set(holder="heating")` (a typo for `"heat"`) crashes with
  `Cannot read properties of undefined (reading 'kick')` instead of listing the valid holders.

---

## What we checked and found right
- STEM probe FWHM vs convergence angle matches the Airy value 0.514 λ/α within 1 % at 10–22 mrad
  (`probe2.py`); at 30 mrad it is 10 % larger, as expected from residual higher-order aberrations.
- Spatial and temporal coherence envelopes in `sim.lensWave` have the textbook form
  (exp(−½π²λ²Δ²k⁴), exp(−(πα/λ)²(Δf λk + Cs λ³k³)²)), and the information limit is (πλΔ/2)^½.
- Diffraction projector ellipticity and STEM scan distortion act as documented; we recovered both blind in 3.7.

---

## Evidence table: global normalization vs within-image contrast (`python probe4.py`, 16 Dec)

Finding 1 mixes two different claims. Here they are measured separately on the same frames:
* **global level:** mean and maximum of the frame, which an absolute-scale measurement needs;
* **within-image contrast:** p95/p5, the bright-column to dark-background ratio, which atom counting and Z
  contrast inside one frame need.

| HAADF, 5 nm field | 2 nm | 10 nm | 40 nm | 80 nm | Global level | Within-image contrast |
|---|---|---|---|---|---|---|
| SrTiO₃ mean / max | 0.060 / 0.332 | same | same | same | **frozen** | **frozen** (10.59 at every thickness; images are bit-identical) |
| Si mean / max | 0.085 / 0.609 | 0.080 / 0.609 | 0.077 / 0.609 | 0.076 / 0.609 | max frozen, mean drifts slightly | **changes**: 29.5 → 36.8 → 44.2 → 48.5 |
| Au on C mean / max | 0.044 / 0.340 | 0.059 / 0.358 | 0.107 / 0.439 | 0.155 / 0.579 | **changes** | **changes**: 80 → 22 → 8.4 → 6.8 |
| SrTiO₃, camera length 300 / 1000 / 4000 mm | 0.060 / 0.332 each | | | | **frozen** | **frozen** (10.59); detector stays 66–200 mrad |

What survives of Finding 1, claim by claim:
1. **Global normalization (max-normalized maps).** This removes the absolute thickness scale for the uniform
   crystals SrTiO₃ and Si: the maximum is fixed to 4 digits. It does not explain everything. Si still changes its
   column/background contrast with thickness, so thickness does reach within-image contrast for Si.
2. **SrTiO₃ is a separate, stronger failure.** Its within-image contrast is also exactly constant from 2 to 80 nm.
   Real HAADF column/background contrast changes with thickness through channelling and background scattering.
   So for SrTiO₃, thickness has no effect at all, which normalization alone can't explain.
3. **Au on C is not frozen.** Particle and support mix differently as thickness changes, so both the level and the
   contrast move. Here the thickness claim of Finding 1 is wrong and should be dropped for Au on C.
4. **Camera length is a separate finding, not normalization.** Detector angles stay at 66–200 mrad whatever the
   camera length, so both the level and the contrast are unchanged. This holds whatever the image scaling.

Finding 1 has been rewritten above as these three separate claims:
* (a) the absolute HAADF scale is normalized away for uniform crystals;
* (b) SrTiO₃ HAADF ignores thickness completely, including within-image contrast;
* (c) camera length doesn't set the detector angles.

The equal-column 8.21% check from review 32 belongs with (a)/(b) as a within-image test.

## Equal-column controls at moved positions (`python probe5.py`, 17 Dec, protocol fixed in the script header)

TEM-view has no stage shift (`stage_um` is read-only), so columns are moved instead by changing the field of view
(5.00 / 5.05 / 5.10 / 5.20 nm, 224 px). Each change puts every column on a different pixel phase and a different
place in the frame.
* "Equal columns" = the brightest column family: local maxima above 50 % of the frame maximum, ≥ 6 px from the edge.
* Integrated intensity = a 0.06 nm disc minus the 5th-percentile background.
* Control limit: 5 %.

| SrTiO₃ [001], HAADF | 5.00 nm | 5.05 | 5.10 | 5.20 |
|---|---|---|---|---|
| columns | 156 | 156 | 156 | 156 |
| integrated: CV / max−min | 0.90 % / 3.97 % | 0.80 / 4.05 | 0.86 / 4.08 | 0.85 / 3.99 |
| peak value: CV / max−min | 1.23 % / 5.31 % | 1.09 / 5.47 | 1.18 / 5.57 | 1.19 / 5.69 |
| gradient across field (integrated), x / y | 0.0 / 0.0 % | 0.0 / −0.01 | 0.0 / 0.08 | 0.0 / −0.35 |
| left − right half (integrated) | 0.0 % | 0.0 | 0.0 | 0.0 |

* **SrTiO₃ passes the 5 % control with integrated intensity** (max−min ≤ 4.1 %).
* The **peak value slightly fails it** (5.3–5.7 %). The difference is pixel sampling: a column's peak depends on
  where it falls between pixels. Integrating over the column removes about a quarter of the spread. Under
  integration, equal columns don't depend on where they sit.
* There is **no position dependence:** the left/right difference is 0.0 %, and the field gradients are ≤ 0.35 %.
* **10 nm and 40 nm give bit-identical numbers,** an independent confirmation of Finding 1(b): SrTiO₃ HAADF ignores
  thickness.
* So within-image contrast of equal SrTiO₃ columns is consistent to about 1 % CV. An 8.21 % equal-column
  difference, as review 32 reports, is not reproduced here with integrated intensities. With peak values and a few
  columns it is within reach of pixel-phase sampling plus selection.

**Si [110]: inconclusive under this protocol.**
* The rule picks 41–47 maxima with CV 15 % and max−min ≈ 100 %. The 0.136 nm dumbbells (6 px) are partly merged by
  the 7 px window, so the "brightest family" mixes whole dumbbells, single atoms and bridges.
* The field gradients change sign with the field of view (−7 % at 5.00 nm, +10 % at 5.10 nm). This shows selection
  and sampling effects, not a fixed position artefact.
* A dumbbell-aware column finder is needed before Si can be judged; it was not tuned here, to keep the protocol fixed.

Raw numbers: `f_equal.json`.
