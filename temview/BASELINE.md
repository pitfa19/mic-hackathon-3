# TEM-view hackathon tasks: measured baselines (2026-12-14)

Repo: Advanced-EM/TEM-view-hackathon-2026 (cloned to `repo/`), simulator Advanced-EM/TEM-view at pinned commit
`54f8bba` (`TEM-view/`). Machine: Apple M5, 24 GB, CPU only. Every number below was printed by a command run here.
"Local truth" means cases I simulated myself with known answers, because the organizers hold the real answer files.

## One install serves all five: yes

```bash
cd /Users/fabijanpitlovic/Documents/mic-hackathon-3/temview
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python numpy scipy matplotlib scikit-image scikit-learn nbconvert nbclient ipykernel
git clone https://github.com/Advanced-EM/TEM-view-hackathon-2026 repo
git clone --filter=blob:none https://github.com/Advanced-EM/TEM-view.git TEM-view && git -C TEM-view checkout $(cat repo/TEMVIEW_COMMIT)
export TEMVIEW_ROOT=$PWD/TEM-view      # Node.js is the simulator runtime; v26.15.0 worked
```

Disk 668 MB total (venv 340, TEM-view 291, kit 36). No GPU. Peak RAM in any run: 218 MB. All six organizer
notebooks execute headless with exit 0 (`nb_out/summary.txt`: 6, 2, 9, 16, 5, 2 s). torch is not installed yet.
Side effects: the kit applies its patch to the TEM-view checkout on first connect, and the notebooks write
`predictions.csv`, `results.json`, `mystery-A.profile.json` into `repo/notebooks/`.

## 1.10 Sample, instrument or beam (challenges/05): RUNS

- Command: `cd repo/challenges/05-sample-instrument-beam && python baseline.py data predictions.csv`, then
  `python score_origin.py predictions.csv <truth>`. TRUTH.csv (60 test cases) is held by the organizers, so I
  scored on the 30 labelled dev cases (`scripts/c5_probe.py`, truth file `c5_local/dev_truth.csv`).
- Printed on 30 dev cases: baseline.py `{'all': 50.0, 'contested': 52.4, 'final': 51.2}` (README claims 50.2 on
  hidden test). Always "sample": final 15.7. Notebook prints "baseline on the dev cases: 17 of 30 right".
- Wall time 4.60 s, 73 MB RAM.
- Scorer: 100 x macro-F1 (mean F1 over the three classes) on test cases, averaged with the same on graphene and
  apoferritin only.
- Where the baseline fails: 9 of 10 true "sample" dev cases are called beam (5) or instrument (4). Its hot-pixel
  rule fires on low-count crystals (case-004: 669 "hot" pixels on a clean silicon series).
- Naive learning does not help: leave-one-out random forest on the baseline's features scores final 36.6. Thirty
  labels are too few.
- What a winner adds: better registration and noise-aware change features, plus simulated training series. The
  simulator does produce dose damage in scripted series (MOF frame correlation 0.195 after one 2 s step), but the
  organizers' generation recipe is not published.
- Hours to demo: 6 to 10.
- Verdict: best fit for the team. Fast loop, explainable rules wanted, clear failure mode to fix.

## 3.8 Autonomous alignment (challenges/02): RUNS

- Command: `cd repo/challenges/02-auto-alignment && python evaluate.py baseline_submission.py --seeds 1-10`
- Printed: `tem-focus-stig mean 93.6, success 1.0`, `corrector-ronch mean 0, success 0.0`, `leaderboard 46.8`.
  Baseline uses 8 to 12 of 60 TEM acquisitions.
- Wall time 20.82 s, 205 MB RAM.
- Scorer: true optics after `align(tem, task)` returns. TEM: phase error at point resolution against Scherzer
  focus (the standard best defocus). Corrector: largest phase error inside 30 mrad over 6 hidden aberrations
  (10 knob components). Secret seeds, mean of both tasks.
- My floor for the corrector (`scripts/c2_coord_search.py`, blind coordinate search on central-disk contrast,
  148 acquisitions): score 0 on seeds 1-4, final phase error 76 to 517 (needs about 4 or less to score at all).
  Episode time 37 to 43 s.
- Confirmed solvable through the knobs: cancelling the revealed misalignment on seed 3 gives score 100.
- Ronchigram (shadow image of the probe) is deterministic, 256x256, about 0.25 s each (148 in 37.0 s), so about
  14k labelled samples per hour per process via `challenge(seed)` + `reveal()`.
- What a winner adds: a real corrector method. Submission must be self-contained (numpy, scipy, scikit-image,
  torch, jax), so no simulator calls inside: a learned inverse model with iterative refinement, or a hand-built
  Ronchigram forward model. Whether weight files may ship is not stated.
- Hours to demo: 12 to 20 for a corrector that scores above 0 reliably. TEM polish 2 to 3.
- Verdict: all upside is the corrector (0 to 100 = up to +50 leaderboard). High risk, high reward.

## 1.9 Analysis against truth (challenges/03): PARTIAL

- Blocker: `score_analysis.py predictions.csv TRUTH.csv` needs TRUTH.csv, "organizers hold TRUTH.csv" (README).
  No labelled dev cases exist. The notebook runs (16 s) and only prints "wrote predictions.csv".
- Local truth instead: `python scripts/c3_local.py` then
  `python repo/challenges/03-analysis-ground-truth/score_analysis.py c3_local/predictions.csv c3_local/truth.csv --by-dose c3_local/cases.csv`
- Printed on 40 self-simulated CTF cases + 24 diffraction cases: `ctf 83.6, diffraction 81.7, total 82.7`.
  CTF is the organizers' reference fitter (README says about 85). By dose: 87.6 at 50, 82.5 at 200, 91.2 at
  1000, 73.2 noise-free. Diffraction is my 25-line spot indexer (first version scored 41.1).
- Wall time 66.6 s for generation plus fitting, 212 MB RAM.
- Scorer: per case a Gaussian of the error. CTF tolerances 5 nm defocus, 3 nm astigmatism, 10 degrees axis.
  Diffraction: 50 for the right specimen plus 50 for lattice parameter within 0.02 A.
- Caveat: my diffraction truth assumes nominal lattice parameters. On the organizers' 32 patterns my indexer
  outputs au 4.065 to 4.090, sto 3.877 to 3.913, si 5.428 to 5.438 (unscored), so their truth may vary.
- What a winner adds: a CTF fitter beating about 85 (the reference is worst on noise-free images, which is odd
  and itself a reportable bias), sub-0.02 A lattice fits, and failure analysis by dose.
- Hours to demo: 5 to 8.
- Verdict: cheap and safe, but scoring is blind until the organizers run it.

## 3.7 Instrument calibration (challenges/01): PARTIAL

- Blocker: `score_profile.py my_profile.json ANSWER.json` needs ANSWER.json, held by the organizers. The
  notebook runs (5 s) and prints "best (Cs mm, Cc mm) on the grid: (2.4, 2.0)" for mystery-A, unscored.
- Local truth instead: `python scripts/c1_local.py` builds 5 self-made mystery instruments (11 parameters drawn
  from the allowed ranges), reruns the starter's grid fit, scores with the official scorer.
- Printed: "mean over 5 self-made mystery instruments: starter 8.8, default profile 6.0" (README says the
  default scores about 5). Per seed the starter ranges 3.3 to 15.6.
- Wall time 55.2 s for 5 instruments (one TEM frame takes 0.06 s), 218 MB RAM.
- Scorer: per parameter `100*exp(-|error|/tolerance)`, mean over 11. Tolerances are tight (Cs 0.05 mm,
  calibrations 0.005).
- What a winner adds: fits for all 11 parameters, not 2 on a coarse grid. Diffraction ring ellipse fit
  (3 parameters), STEM lattice vectors (4), Thon-ring envelopes (4). Untested risk: Cc and dE may be degenerate
  in the TEM data. Track B needs real microscope data we do not have.
- Hours to demo: 8 to 12.
- Verdict: pure simulation-fitting, well suited to agents, but one hidden instrument and no feedback before
  scoring.

## 3.9 Physics audit (challenges/04): RUNS (no scorer exists)

- Jury-scored on physical significance, evidence, reproducibility. No number to capture.
- Command: `jupyter nbconvert --to notebook --execute 04_physics_audit.ipynb` runs in 2 s and prints
  "theory: first CTF zero at 0.221 1/A (4.52 A)".
- My probes (`python scripts/c4_probe.py`, 12.9 s, 207 MB):
  - First Thon-ring zero (dark ring in the image's Fourier transform), theory vs measured: 0.221 vs 0.215 at
    -100 nm, 0.169 vs 0.165 at -150 nm (bin 0.005). At -60 nm my crude estimator gives 0.545 vs 0.399:
    unverified, probably my estimator, not a finding.
  - Reference fitter on noise-free images: error is negative at 13 of 14 defocus values (-0.4 to -2.0 nm). That
    matches the README's "small, systematic defocus bias".
  - Leak checks in the sealed scope: none found. `command("optimal focus")` is accepted during a challenge and
    moves phase error 15.9 to 9.2 on the TEM task. Score stays 0, no evidence of a leak.
- What a winner adds: 2 or 3 findings each with a textbook equation or converged reference simulation (abTEM)
  next to the twin's number, and a suggested fix in `js/physics.js` or `js/sim.js`.
- Hours to demo: 6 to 10, and the judging rewards physics judgment the team lacks.
- Verdict: lowest priority. Do it only as a by-product (fitter bias from 1.9, leaks from 3.8).

## Files

- `scripts/`: c5_probe.py, c2_coord_search.py, c3_local.py, c1_local.py, c4_probe.py
- `nb_out/`: executed notebooks and logs. `out_c2_baseline_results.json`, `out_c2_coord_search_results.json`
- `c5_local/`, `c3_local/` (includes `predictions_organizer_cases.csv` for all 92 cases), `c1_local/`
