# DL4EM starters (Bashir Kazimi): measured baselines

Run 2026-12-14, Apple M5 laptop, 24 GB RAM, CPU only, Python 3.12 venv per repo (`uv venv --python 3.12`).
All three repos are public now (anonymous `git clone` worked, last commit 2026-11-25). Downloads total about 1.43 GB.
Every number below was printed by a command run here. All of them match the organizers' `docs/baseline-results.md`.
Hour estimates are judgement, not measurement.

Setup used for each repo (the notebooks call `python -m pip`, which a uv venv lacks, so add pip):
`uv venv --python 3.12 .venv && uv pip install --python .venv/bin/python -e '.[dev,notebook]' pip nbconvert ipykernel`
Headless notebook: `sed 's/<FLAG> = False/<FLAG> = True/' notebooks/01_getting_started.ipynb > notebooks/01_public_run.ipynb && MPLBACKEND=Agg .venv/bin/jupyter nbconvert --to notebook --execute notebooks/01_public_run.ipynb --output 01_public_run.executed.ipynb`

## 3.19 Know when to stop (michack3-reliable-sem): RUNS

- Commands: `python scripts/download_data.py` (289.6 MiB via HTTP Range out of a 4.3 GB zip, 161 s, 0.5 GB RAM), then `python scripts/run_baseline.py --data data/processed --output results/public --abstain` (21 s, 245 MB RAM), same with `--method otsu` (25 s). Notebook with `USE_PUBLIC_DATA = True`: 53 s. Tests: 22 passed.
- Metrics, 12 regions, 3 specimen-held-out folds, tolerance 5 pp. Fraction MAE in percentage points (pp), wrong-stop = accepted but error above tolerance, cost = dwell x pixels proxy:

| Policy | Fitted MAE | Fitted wrong-stop | Otsu MAE | Otsu wrong-stop | Cost |
|---|---:|---:|---:|---:|---:|
| training_mean | 14.26 | 1.00 | 14.26 | 1.00 | 419430 |
| always_low | 20.06 | 0.75 | 15.67 | 0.75 | 419430 |
| always_high | 20.97 | 0.83 | 14.41 | 0.67 | 10905190 |
| random_upgrade (seed 17) | 19.48 | 0.67 | 14.43 | 0.58 | 5662310 |
| quality_gate | 22.35 | 0.92 | 15.09 | 0.75 | 5662310 |
| quality_gate_abstain | 50.90 at coverage 0.08 | 1.00 of accepted | 35.33 at coverage 0.33 | 1.00 of accepted | 5662310 |

- Extra diagnostics from `summary.json`: low BSE is within tolerance for 3/12 regions, high dwell rescues 2/12, the best of the four views per region averages 9.8 pp, and only 6/12 regions have any view within 5 pp.
- Evaluator: `reliable_sem.benchmark.run` scores fraction MAE, IoU, accepted coverage, both wrong-stop denominators and cost, macro-averaged over held-out specimens. No leaderboard scalar.
- To win: a segmenter that beats the 14.26 pp training mean on held-out specimens, a risk score that ranks errors, a sequential (not batch) policy over all four views, random upgrades over seeds 0 to 19, an error-cost-coverage plot.
- Hardware: CPU is enough. A small U-Net on 48 images of 1024 px trains on a laptop GPU or Colab.
- Hours to demo: about 10 to 14 team-hours.
- Verdict: best fit. The baseline loses to a constant, so any working segmenter is a visible win, but 3 specimens make every claim statistically thin.

## 1.18 Can we trust the atoms? (michack3-trustworthy-atoms): RUNS

- Commands: `python -m atoms_challenge.cli download` (1.33 MB), `prepare --source data/raw/experimental_test_set.pkl --out data/prepared/experimental`, `baseline --data data/prepared/experimental --out outputs/experimental` (0.85 s, 132 MB). Ladder: `download --kind ladder --allow-large` (1.05 GB, 103 s), `prepare --kind ladder --allow-large --source data/raw/simulated_SSIM_test_set.pkl --max-scenes 30 --out data/prepared/ladder-30` (6.5 s, 1.3 GB RAM), `baseline --data data/prepared/ladder-30 --split validation|test` (4.5 s and 13.9 s). Notebook with `RUN_PUBLIC_DATA = True`: 52 s. Tests: 10 passed, 1 skipped.
- Subset note: 30 of 500 ladder scenes prepared (the organizers' own baseline subset). The 5.98 GB training set was not downloaded.
- Metrics, 2 px matching tolerance (fn = missing columns, fp = extra columns):

| Dataset | Method | F1 | Missing | Extra | Mean position error (px) |
|---|---|---:|---:|---:|---:|
| Experimental, 10 images | raw | 0.9436 | 25 | 56 | 0.4103 |
| Experimental, 10 images | gaussian | 0.9274 | 51 | 51 | 0.2609 |
| Synthetic validation, 108 | raw | 0.8075 | 342 | 2110 | 0.7532 |
| Synthetic validation, 108 | gaussian | 0.9797 | 163 | 58 | 0.4727 |
| Synthetic test, 252 | raw | 0.8429 | 1050 | 4704 | 0.7285 |
| Synthetic test, 252 | gaussian | 0.9692 | 860 | 134 | 0.4541 |

- Selective results: on synthetic test raw, accepted-failure rate is 0.19 at 25% coverage and 0.26 at 100%, so the confidence barely ranks failures. On experimental, no image falls below F1 0.8 (per-image F1 0.89 to 0.97), so failure rate is 0.00 at every coverage and image-level failure detection cannot be shown there.
- Evaluator: `atoms_challenge.cli evaluate` on a prediction CSV (`image_id,x,y,confidence,image_confidence`). One-to-one matching, pooled precision/recall/F1, matched-only position error, image-level coverage at 25/50/75/100%, reliable yield.
- To win: a better denoiser or direct atom model through the same fixed finder, calibrated confidence on synthetic, per-column or spatial reliability, a transfer analysis.
- Hardware: CPU for the baseline. A learned detector wants a GPU, and the full training set is 5.98 GB.
- Hours to demo: about 8 to 12 team-hours.
- Verdict: fastest to run and cleanest scorer, but the baseline is already strong (F1 0.94 to 0.98) and experimental headroom is small.

## 3.20 Trust the field (michack3-trustworthy-holography): RUNS

- Commands: `python -m holo_challenge.demo --split validation --output results/demo` (2.5 s, 178 MB), same with `--split test`, `python -m holo_challenge.download` (82 MB, 19 s). Notebook with `RUN_PUBLIC = True`: 17 s, 281 MB. Tests: 14 passed.
- Metrics, 6 synthetic scenes per split, tolerance 0.03 rad, frames count object plus reference:

| Split | Policy | Accepted | Mean frames | Accepted MAE (rad) | Wrong accepts / all | Interval coverage |
|---|---|---:|---:|---:|---:|---:|
| validation | always_4 | 1.00 | 8.0 | 0.1025 | 0.50 | 1.0 |
| validation | always_16 | 1.00 | 32.0 | 0.0679 | 0.50 | 1.0 |
| validation | quality_gate | 0.17 | 21.3 | 0.0054 | 0.00 | 1.0 |
| test | always_4 | 1.00 | 8.0 | 0.0839 | 0.67 | 1.0 |
| test | always_16 | 1.00 | 32.0 | 0.0541 | 0.33 | 1.0 |
| test | quality_gate | 0.17 | 24.0 | 0.0158 | 0.00 | 1.0 |

- Public vacuum pair (Counting-dose10, exposure 1.0): carrier (-73, 14) bins, aperture radius 12, visibility 0.5010, phase std 0.0433 rad. 78 TIFFs, 38 pairs, 2 unpaired references.
- Evaluator: offline replay in `holo_challenge.demo`. Scalar is the right-minus-left phase difference of two fixed rectangles. Reports phase and gradient RMSE, scalar error, interval coverage and width, accepted fraction, wrong accepts, frames.
- To win: raise accepted coverage above 1/6 with zero wrong accepts at fewer frames, intervals that account for bias, many more scenes than 6, a credible experimental diagnostic.
- Hardware: CPU only, 128 x 128 images.
- Hours to demo: about 12 to 18 team-hours, mostly learning phase unwrapping and sideband physics.
- Verdict: runs instantly, but it is the most physics-dependent, the scored part is synthetic only, and 6 scenes per split make results noisy. Lowest priority.

## Paths

- Executed notebooks: `<repo>/notebooks/01_public_run.executed.ipynb`
- Results: `michack3-reliable-sem/results/{public,public_otsu}/summary.json`, `michack3-trustworthy-atoms/outputs/{experimental,ladder-validation,ladder-test}/summary.json`, `michack3-trustworthy-holography/results/{demo,demo_test}/summary.json`
