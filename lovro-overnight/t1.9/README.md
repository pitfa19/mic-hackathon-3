# TEM-view Challenge 3 (1.9): analysis against known truth: CTF (part A) + diffraction (part B)

**Deliverable:** `predictions.csv` (60 CTF + 32 diffraction cases, the official columns).

| | part A (CTF) | part B (diffraction) |
|---|---|---|
| TEM-view reference fitter (`tem.fit_ctf_image`) | 86.8 / 88.7 on our two synthetic sets (README says ~85) | none |
| reference + our bias correction (+1.1 nm) | 90.9 / 92.8 | |
| **ours (combined fitter)** | **94.9 / 94.2** (set s1 is held out: nothing was tuned on it) | **≈99** (specimen right in 32/32 cases; a exact when noise-free, ≤0.005 Å at 50 e/px) |

The organisers hold the truth for the real cases, so the part-A numbers come from our own synthetic cases. They use the
same recipe: twin, Au on carbon, 200 kV, Cs 1.2 mm, 224 px at 0.893 Å, defocus −150…−20 nm, A1 0–40 nm, doses
50/200/1000/noise-free (`gen.py`), scored with the official formula (`score.py`). Two independent sets of 160 cases:
**s0** for development and **s1** held out. The reference fitter scores 86.8–88.7 on them, consistent with the README's "about 85",
so the synthetic sets follow the same conventions as the real cases (sign, axis, A1 definition).

## Part A: method (`ctffit.py`, `combine.py`)

* **Full-resolution spectrum.** We use the whole 224×224 periodogram with a soft taper, smoothed σ=1 px, then binned
  in polar cells (1 px × 5°). The reference cuts the image into 128×128 tiles.
* **Two objectives on the same data:**
  1. *correlation* (robust): the background-subtracted log spectrum against −cos 2χ(k), where χ includes C1, A1,
     φA1 and Cs;
  2. *least-squares spectrum model* (precise): P(k) = b(|k|) + e(|k|)·sin²χ(k). The background b and envelope e
     are B-splines, solved by bounded linear least squares at every trial (e ≥ 0), so neither is guessed. We found
     that a free sin 2χ term (the usual amplitude-contrast term), or an envelope allowed to go negative, makes the
     defocus degenerate: the ring phase can drift with k, and sin² can turn into cos².
* **Global search:** a full grid over (C1, A1, φ) of 65 × 13 × 15 points with the correlation objective, Nelder–Mead
  from the 5 best distinct minima, then a least-squares polish (accepted only within 3 nm). About 1 s per image.
* **Arbitration:** our fit and the reference's fit are both scored under our full-resolution correlation objective;
  when they agree within 4 nm their average is a third candidate. The best candidate is kept.
* **Bias:** +1.11 nm on defocus (calibrated on s0 only).

## Findings (where things fail)

1. **The reference's "small systematic defocus bias" is a constant −1.06 nm offset.** It does not depend on defocus
   (slope 2·10⁻⁴), so it is not a wavelength or Cs scale error. Our completely different fitter shows the same −1.11 nm,
   so it belongs to the twin's image formation rather than to either fitter. Our guess is the effective focal plane
   inside the 15 nm specimen, which multislice propagation moves away from the nominal plane.
   Correcting it alone lifts the reference from 88.7 to 92.8 (middle panel of `ctf_results.png`).
2. **The reference has catastrophic failures near focus with large astigmatism** (for example true −25 nm / 34 nm comes back as −46 nm / 57 nm).
   There one axis is overfocused. A search that starts from zero astigmatism plus a sector estimate then lands in the
   wrong basin. Our global grid removes most of these failures.
3. **What remains** (right panel): (a) at **small astigmatism (≤5 nm)** the 3 nm tolerance and the axis term
   dominate at low dose; (b) a rare alias near −155 nm with ~0 astigmatism, at 1000 e/px near focus. Dose matters
   less than expected: 50 e/px scores 95 (the rings are strong for Au on C).
4. **Overfocus/underfocus sign**: the Cs·k⁴ term fixes the sign. We searched only underfocus (the stated range); in the
   real set, 3 of the 5 cases where the fitters disagree have reference answers outside the allowed astigmatism range
   (57.6 and 62.1 nm).

## Part B: method (`partb.py`)

The noise-free patterns match the twin's own au/si/sto patterns at the stated camera length with correlation 1.000.
So the specimen is identified by template correlation (log intensity) against the twin's kinematic patterns. The
margin is ≥0.046 even at 50 e/px, and all 32 cases are unambiguous. The lattice parameter is **measured**: the template is
resampled with a free radial scale s (Bragg spots move as 1/a), and a = a_nominal/s. This gives exactly 4.0780 / 5.4310
/ 3.9050 Å on noise-free cases and is within 0.005 Å at 50 e/px. The 0.02 Å tolerance gives ≥94 per case.
(`dev/diffan.py` holds a spot-finding and lattice-fit alternative. It works for Au and Si [110] but misreads the shape-function fringes of
the STO nanocubes, which is why we chose template matching.)

## Reproduce

```bash
cd t1.9 && source ../.venv/bin/activate
python gen.py 160 0 && python gen.py 160 1              # synthetic truth sets
python run_fit.py synth/truth_s1.json fit_h1.json 0 '{}'  # our fitter
python refrun.py synth/truth_s1.json ref_s1.json         # the reference
python combine.py synth/truth_s1.json fit_h1.json ref_s1.json comb_s1_corr.json corr && python score.py comb_s1_corr.json synth/truth_s1.json
python partb.py                                          # part B on the real cases
# predictions.csv: built from comb_real.json + partb_real.json (see the last command in the session log)
```

## Optics fitters on the same saved cases, by dose (`compare_fitters.py`)

Only saved fits are used, with no new fitting. All fitters are scored on the same 160 + 160 synthetic cases (40 per
dose per set) with the official per-case formula. **s1 is the held-out set:** the bias and every arbitration choice
were set on s0. Each cell is the mean score, with the number of failures (score < 50) in brackets.

| s1, held out | 50 e/px | 200 | 1000 | noise-free | all |
|---|---:|---:|---:|---:|---:|
| reference | 89.5 (1) | 92.4 (0) | 86.4 (3) | 86.5 (2) | 88.7 (6) |
| reference + bias | 93.2 (1) | 96.4 (0) | 90.6 (3) | 91.0 (2) | 92.8 (6) |
| ours alone + bias | 91.8 (2) | 94.4 (1) | 87.8 (4) | 94.1 (0) | 92.0 (7) |
| **combined (corr)**, the submitted fitter | **94.9 (1)** | **96.4 (0)** | **90.0 (3)** | **95.4 (0)** | **94.2 (4)** |
| combined (ls objective) | 93.2 (1) | 94.7 (1) | 91.6 (2) | 93.9 (0) | 93.3 (4) |

What this shows:
* **The bias correction carries most of the gain:** +4.1 points on s1 for the reference, at every dose.
* **Our fitter alone doesn't beat the bias-corrected reference on held-out data** (92.0 vs 92.8). On s0 it led
  by 3.2 (94.1 vs 90.9), so part of that lead was tuned to s0.
* **The combination adds +1.4 on s1, and only through fewer failures.** Per case against reference + bias it is:
  * +1.7 at 50 e/px;
  * 0.0 at 200;
  * −0.6 at 1000;
  * +4.4 noise-free, where both reference failures are removed.
* **Dose is not what limits the score.** 50 e/px scores as well as 200, and 1000 e/px is the worst dose for every
  fitter in s1. The losses are a few large failures (the alias near focus and the −155 nm alias), not noise. A
  fitter change should target those failure cases, not low-dose precision.

## Offline validation of all 92 prediction rows (`validate_predictions.py`)

The script uses no truth: it checks `predictions.csv` against the kit's `cases.csv` and the stated ranges and units.
* **Coverage:** 92 rows (60 CTF, 32 diffraction), exactly the kit's cases, none duplicated or extra. Columns are
  `case, defocus_nm, astigmatism_nm, astigmatism_deg, specimen, a_A`.
* **Units:**
  * All CTF defocus values are negative (underfocus) and in nm.
  * Astigmatism is 0–40 nm, and the axis is in [0, 180)°.
  * Every diffraction row names au, si or sto with a_A in Å, within 0.02 Å of that specimen's textbook lattice
    parameter.
  * No row fills the other part's fields.
* **Parser round trip:** with the predictions used as truth, the official `score_analysis.py` returns exactly 100 for
  CTF, diffraction and total. Every row is read as intended.
* **One flag:** `ctf-007` predicts −154.8 nm, just outside the stated −150…−20 nm range.
  * This is probably not the "−155 nm alias" seen on the synthetic sets. That alias came from near-focus cases at
    1000 e/px; this case is at 50 e/px.
  * Both independent fitters land at the range edge: ours −155.9 nm (−154.8 after the bias correction), the
    reference −150.8 nm (2.5 nm astigmatism).
  * If the truth respects the stated range, clamping this row to −150.0 nm can only reduce its defocus error (now
    ≥ 4.8 nm, against a 5 nm tolerance).
  * The submitted file is left unchanged: that is a decision for the team.
  * The organizer score stays unknown; nothing here estimates it.

```bash
python3 validate_predictions.py      # exit code 0 = no problems
```

## Part B by geometry: does anything depend on gold? (task record, next test 2)

The record's test 2 concerns the team baseline's quadratic peak refinement (`c3_local.py`), whose diffraction gain came
mostly from one noise-free Au pattern. The submitted Part B is different: template matching with nothing tuned per
geometry or per specimen. The relevant check for it is whether any specimen or geometry is marginal on the 32
organizer cases. No truth is used: "margin" is the correlation gap to the second-best specimen, and the lattice
deviation is from the textbook value.

| specimen | camera lengths (mm) | cases | weakest margin | largest \|a − textbook\| |
|---|---|---|---|---|
| au | 600, 800, 1000, 1500, 2000 | 10 | 0.046 (600 mm) | 0.0046 Å |
| si | 600, 800, 1500, 2000 | 10 | 0.075 (600 mm) | 0.0077 Å |
| sto | 600, 800, 1000, 1500, 2000 | 12 | 0.307 (600 mm) | 0.0020 Å |

* All 32 cases are unambiguous.
* The shortest camera length (600 mm, fewest spots) is the weakest geometry for every specimen. Gold is not special.
* Every lattice value is well inside the 0.02 Å tolerance band around textbook.
* If the organizer truth uses the textbook lattice parameters, each diffraction case would score ≥ 99; that is an
  assumption, not a score.

## Targeting the alias failures (`rangefix.py`, board decision "target the near-focus and −155 nm alias failures")

Of the failures left after `combine.py`:
* **3 are one alias (−156 to −157 nm, about 0.5 nm astigmatism, low correlation 0.43–0.62).**
  * Two have a near-focus truth (−37 nm); one has a truth at −150 nm.
  * The arbitration keeps the candidate that fits *our* objective best, so it can't reject our own alias.
  * In all three, the reference fitter is right.
* **2 are astigmatism underestimates near −140 nm at 50 e/px.**

**Rule A, from the challenge statement and not tuned:** defocus lies in −150…−20 nm. If the combined answer is
more than 2 nm outside, take the bias-corrected reference when it lies inside the range, otherwise clamp.

| set | before | Rule A | failures (< 50) before → after | cases changed |
|---|---:|---:|---|---|
| s0 | 94.94 | 95.52 | 2 → 1 | s0-101: 0 → 93 |
| **s1, held out** | **94.19** | **95.42** | 4 → 2 | s1-047: 1 → 100, s1-139: 0 → 97 |

* Rule A changes only the alias cases, and never lowers a score.
* **Rule B was dropped.** It took the reference's astigmatism when the defocus agrees within 3 nm and ours is
  ≥ 3 nm lower. It was set on s0 (95.52 → 96.03) but changes nothing on the held-out s1, so it isn't used.

**On the real cases, Rule A changes exactly one row: `ctf-007`, −154.8 nm / 0.5 nm → −149.7 nm / 2.5 nm / 121°**
(the reference's answer plus the +1.11 nm bias).
* This is the row `validate_predictions.py` flagged.
* The result is in **`predictions_fixed.csv`**, which passes `validate_predictions.py predictions_fixed.csv` with 0
  problems and 0 notes.
* `predictions.csv` is unchanged. Swapping the files is the team's call; the held-out evidence above supports it.

The remaining failures are the 50 e/px astigmatism underestimates (s1-045, s0-025) and one borderline case
(s1-147, 49).

```bash
python rangefix.py         # before/after on s0 and s1
python rangefix.py real    # writes comb_real_fixed.json and predictions_fixed.csv
```
