# Silicon scan quality

Offline diagnostics for the Nanosurf 500 × 500, 1 µm square silicon scans. Use the continuous score to compare nearby settings on the same field and sampling grid. Inspect the component measurements and flags before acting. A high score alone cannot certify a tip or control an instrument.

## Run

Use Python 3 with NumPy, SciPy and h5py. Tested on Linux with Python 3.12, NumPy 2.5.2, SciPy 1.18.0 and h5py 3.16.0. No network calls. Run from this directory. Use a new output directory for each replay.

```sh
export UV_OFFLINE=1 PIP_NO_INDEX=1 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python3 silicon.py scan /absolute/input/Diana_A_1.nhf
python3 silicon.py replay /absolute/input Diana /absolute/new-output
python3 tests.py guarded
```

Obtain the original files from the [organizer's Roughness silicon folder](https://drive.google.com/drive/folders/1ALy8IA1uBxepjo69RjkSTxgJgrN24MXO) with permission. Keep all files for one series together, preserving their names. No raw scans or images are included. Replay checks stored numeric outputs for Albert, Bob or Diana, including source hashes, flags, failures, and repeat estimates. The independent Clara results are in results/review-Clara-*.json. The replay wrapper leaves comparison of Clara to the separate check_review.py command. Replay runs four methods serially. The single-file command accepts any filename.

## Read the score

Both Topography channels are stored in metres with the same bottom-left orientation. The reader converts to nm and rejects incompatible units, dimensions or nonfinite samples. A 2 nm pixel pitch is assumed. The scorer sees two arrays only. The series and numeric suffix select the evaluation panel and adjacent pairs. Neither the personal names nor letters carry any quality meaning.

- Shared detail D is the square root of positive covariance between filtered passes. Subtract row and column means and take the difference between Gaussian smoothing at 1.3 and 8 pixels.
- Disagreement R is the standard deviation of the pass difference. Line size L is the standard deviation of successive row-mean changes in the average image divided by √2. P estimates periodic column amplitude above nine cycles per frame with a Hann window.
- Cost C = √[R² + (3L)² + (2P)²]. Reward = D / (D + C) × min(1, B / 0.1), zero for no shared detail. B compares horizontal Fourier amplitudes over bins 188–250 and 63–125 after removing axis means. This guard suppresses a pair that agrees because both images have been smoothed.
- Review triggers are R > 0.30 nm, L > 0.05 nm, P > 0.04 nm, D < 0.05 nm or B < 0.1. These heuristic thresholds apply to this grid. The reported fine_nm is descriptive. The flags can miss noise and spikes or trigger on coherent texture.

## Evidence

See [diagnostic.svg](diagnostic.svg), [native.csv](native.csv), [summary.json](summary.json) and [case reports](results/). Running `python3 report.py` regenerates the first three files from saved outputs. The challenge has no official numeric evaluator or labeled wear examples.

| Panel | Scans | Gradient misses | Difference misses | Guarded misses |
|---|---:|---:|---:|---:|
| Albert, development | 8 | 56/96 | 32/96 | 0/96 |
| Bob, transfer | 16 | 100/192 | 64/192 | 0/192 |
| Diana, frozen test | 8 | 32/96 | 32/96 | 0/96 |

The primary test compares native → mild → strong on each scan. Both steps must decrease by more than 1e-10. The six cases are independent Gaussian noise in both passes, row offsets in one or both passes, spikes in 0.3% of one pass, horizontal misalignment, and a shared sinusoidal column pattern. The two levels are 0.05 and 0.15 nm for noise, rows and sinusoid amplitude, 1 and 3 nm for spikes and 1 and 3 pixels for the shift. A file digest fixes the random draws. Comparisons within one scan are dependent. Reported misses measure ordering on these specific perturbations.

The gradient control averages the correlations of first differences along each axis. The other control uses 1 / [1 + R / (0.1 nm)]. Both missed every shared row and periodic artifact on Diana. All methods see the full pair with no extra acquisitions. Mean scoring time on Diana was 12.8 ms, 1.8 ms and 93.1 ms per pair respectively, excluding I/O and injection.

Additional checks use matched smoothed random detail in both passes and shared Gaussian blur of 1 or 3 pixels. The initial unguarded method missed all 16 blur steps on Albert. The final score preserved the direction of all 64 texture and 64 blur steps across the three series. On Diana no noise or spike cases raised flags. Three of eight strong texture additions triggered a bandwidth warning.

Run `python3 -B check_review.py` to check the saved scores and match repeat locations by header within session. The original adjacent comparison includes different locations. For adjacent indices, align the top patch within ±50 pixels, then measure correlation on a disjoint lower patch. Only 11 of 28 pairs exceeded 0.5 there, so neighboring files cannot be assumed to provide identical fields. The row warning appears on five Albert scans, zero early Bob scans, all eight later Bob scans and zero Diana scans. Even high repeat correlation can coexist with row errors because the registration check removes row means.

## Known counterexamples

The synthetic fixture in tests.py scores 0.636 initially. Blur alone scores 0.004, but blur followed by independent noise scores 0.751. Shared texture-like interference scores 0.693. Axis-aligned real structure may resemble pickup. Sample differences, drift, instrument settings and wear are confounded. No physical degradation label or across-sample quality ranking has been validated.
