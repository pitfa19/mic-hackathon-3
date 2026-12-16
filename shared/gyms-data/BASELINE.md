# Measured baselines, Mic Hackathon 3 (run 2026-12-14, Apple M5, 10 cores, 24 GB, CPU only)

All numbers below were printed by commands run in `/Users/fabijanpitlovic/Documents/mic-hackathon-3/gyms-data/` with `.venv` (Python 3.12). Scripts are in `scripts_local/`. Total downloaded: about 700 MB. Hours-to-demo and verdicts are estimates, not measurements.

## (a) 3.25 SEM autofocus-autostigmation: RUNS (subset)

- Data: Zenodo 25042491 = one zip, 2,688.5 MB (25,346 PNGs, 40 volumes, 31 to 142 MB each). Over the 2 GB limit, so I pulled 4 volumes (vol_01, 02, 05, 09 = fold-0 held-out 7x7x7 volumes, 140 MB) by HTTP range: `python scripts_local/sparse_fetch.py <zip url> SEM-FASTGym/data/sem_fastgym_v1 vol_01/ vol_02/ vol_05/ vol_09/ volumes.csv README.md` (38 s).
- Command: `python scripts_local/sem_bench.py 128` (README `evaluate_controller`, 128 random starts per volume, 512 episodes, max 50 steps, open_world_margin=2). Wall 3 min 45 s.

| controller | exact_success | mean_steps | mean final distance (lattice steps) | ms/episode |
|---|---|---|---|---|
| stop_at_start | 0.002 | 1.00 | 5.13 | 3 |
| greedy hill climb on Laplacian sharpness (mine, untuned) | 0.252 | 25.70 | 4.12 | 78 |
| pretrained ONNX RL agent | 0.982 | 17.85 | 0.03 | 357 |

- `python scripts/afas_rl_v2.py --self-check` printed `SELF-CHECK OK` (0.2 s).
- Caveats: the pretrained bundle is `plain47_64_64_32_all40`, trained on all 40 volumes, so 0.982 is in-sample. The repo's tuned classical baselines (`scripts/run_baselines.py`) were not run: they need feature tables over all 40 volumes (full 2.69 GB).
- Scoring: exact_success (stop exactly at the expert optimum), mean_steps, failure_distance, 5-fold CV over whole volumes (`configs/folds_cv5.json`).
- Hardware: CPU is enough (README: RL training runs on CPU). Full data 2.7 GB.
- Hours to demo: 6 to 10 for a learned controller evaluated on a held-out fold.
- Verdict: environment works in minutes and the metric is objective, but the authors' agent already sits near 98%, so the room is held-out generalisation and fewer steps.

## (b) 3.18 AtomFab RL: RUNS

- Install: `uv pip install -e "./atomfab-gym[notebook]"` (seconds, no JAX/PyTorch).
- Command: `jupyter nbconvert --to notebook --execute atomfab-gym/hackathon/starter.ipynb --output-dir atomfab_run --output starter_executed.ipynb`. Wall 15.6 s for the whole notebook, including 3 fits (`Three fits · 1536 interactions each · 0.81 s total`) and `Verified 48 learned trajectories ... Saved fabrication.zip`.
- Printed comparison (bent trimer, 16 paired trials, eval seed 845319):

| controller | exact completion % | target sites occupied % | trials with damage % | exposure | actions | total compute ms/trial |
|---|---|---|---|---|---|---|
| shaped Q learner | 56.2 | 77.1 | 37.5 | 7.75 | 4.25 | 0.738 |
| sparse Q learner | 18.8 | 52.1 | 18.8 | 13.8 | 13.6 | 1.27 |
| learned exposure | 75 | 89.6 | 25 | 5.94 | 2.06 | 0.65 |
| random | 12.5 | 56.2 | 68.8 | 11.1 | 5.56 | 0.635 |
| greedy | 87.5 | 93.8 | 12.5 | 5.75 | 5.75 | 0.985 |
| dose-aware | 81.2 | 91.7 | 18.8 | 5.88 | 2.94 | 0.863 |

- Time per episode: about 1 ms (table row "Total computation (ms)"). Numbers match the repo README example run.
- Scoring: no leaderboard. Submit `fabrication.zip` plus a short write-up, judged on completion, accuracy, damage, exposure, action count versus baselines, on a target of our own design.
- Data: none (2.7 MB repo). Hardware: laptop CPU. Optional extras `ppo`, `physics` (JAX MD) not tested.
- Hours to demo: 2 to 4 (three EDIT cells: target, reward, agent).
- Verdict: lowest risk of the five. The greedy baseline already beats the starter learners, so the work is a harder target plus an RL agent that beats greedy and dose-aware.

## (c) 2.8 Atomic structure from STEM: RUNS

- Data: 2 parquet files, 125.3 MB (train 112.7 MB, test 12.6 MB), `gated False private False`, plain `curl` returned HTTP 200 without login, 10 s.
- Command: `python -I scripts_local/stem_baseline.py hf` (wall 8.4 s). Loaded train 3,155 / test 352, all images 256x256, all Miller index (0 0 1), at most 12 atoms per cell. Lattice a in train: mean 4.235, std 1.252 A.

| predictor of lattice a | test MAE (A) |
|---|---|
| train mean | 0.883 |
| train median | 0.836 |
| same-element-set mean | 0.802 |
| pixel 5-NN mean (32x32) | 0.225 |
| pixel 1-NN (32x32, L2) | 0.166 |
| FFT-magnitude 1-NN | 0.165 |

- The 0.3 A target for a is already met by nearest-neighbour retrieval. The second target (RMSD below 0.1 A on atoms) was not measured.
- The prompt gives the chemical formula with each image. 55% of test formulas appear in train, no test id is in train.
- jarvis-leaderboard AtomGen format (read from `contributions/atomgpt_invatoms/`): one `AI-AtomGen-<prop>-<dataset>-test-<metric>.csv.zip` per benchmark, columns `id,target,prediction`. Structure files hold POSCAR-style text with literal `\n`; lattice files (`..._a-...-test-mae`) hold numbers. Plus `metadata.json` (model, team, email, hardware, git url) and `run.sh`. No c2db STEM benchmark exists in the AtomGen folder yet, so the exact file name must come from the organiser. Existing AtomGen a-MAE entries on another dataset: 0.49 to 0.89.
- Hardware: laptop for retrieval/CNN. GPU only for a VLM fine-tune.
- Hours to demo: 4 to 8 (retrieval plus formula-constrained structure, RMSD scoring, Dockerfile).
- Verdict: strong candidate, one target beaten in 8 seconds, scoring is local and objective.

## (d) 1.26 and 2.11 virus / phage trajectories: RUNS (partial download)

Zenodo 24957323: `Phage_tracking_kinetics_hackaton.zip` 636.6 MB, `SARS2_surface_dynamics_hackathon.zip` 1,249.9 MB (both over 500 MB, so fetched by range: phage `data/` + examples 329 MB, SARS tables 48 MB + 2 wells of spots 58 MB).

**2.11 phage** (`python -I scripts_local/phage_baseline.py <public> phage_out`, 19 s)
- `data/`: 75 movies, 37,532 trajectories, 28,022,954 points, 15 conditions. `test/` (75 movies, 308 MB) not downloaded.
- Labelled state = bonds per point: 3 example movies, 1,412 trajectories, 1,109,999 labelled points. 3 more movies carry kinetic truth.
- Lag-1 MSD D (um^2/s) per bond count 1..6: 0.508, 0.277, 0.184, 0.133, 0.103, 0.083. D times k stays 0.50 to 0.55, so D is about D_anchor/k.
- Median per-track D: 9NA 0.176, P22 0.252.
- Organiser `score.py` on examples: constant bonds=4 gives share exact 0.262, MAE 1.114. Rolling-window D matched to the per-k levels (in-sample) gives 0.413, MAE 0.729. Leave-one-out median params: mean abs log10 error kon 0.264, koff 0.330, kdig 0.858, D_anchor 0.126.
- Scoring: `score.py` (share exact bonds, log10 error of kon, koff, kdig, D_anchor). Test truth is with organisers.
- Hours to demo: 6 to 10 (HMM over bond number with D = D_anchor/k, then rate fitting).
- Verdict: well-posed, local scorer, clear physics signal. Only 3+3 labelled movies.

**1.26 SARS-CoV-2** (`python -I scripts_local/sars_baseline.py <root>`, 4 s)
- 98,838 tracks (98,135 pass QC), 26,666,202 points, 275 movies, 23 wells. Labelled segments ("All", QC): immobile 133,617, free 54,844, confined 21,699, directed 3,691, unclassified 12,875.
- Own MSD D (lags 1 and 4, um^2/s), wells Calu3_D1_W1 Wuhan / W7 Omicron: immobile 0.003 / 0.014, confined 0.348 / 0.368, free 1.199 / 1.046, directed 2.130 / 1.898. msd4/msd1: about 1.2, 2.4, 4.3, 6.5.
- Mismatches: brief says Vero E6, data README says LLC, and Omicron exists on Calu-3 only. Table column `D` is documented as um^2/s but my per-segment D is 28.8x larger (1/frame interval = 30.2), consistent with um^2/frame.
- Scoring: none ("no ground truth and no single right answer"), judged on the fingerprint module and robustness checks.
- Hours to demo: 4 to 6. Tables (48 MB) cover most descriptors.
- Verdict: easy to run, hard to win, since there is no metric.
