# Baseline: SEM/TEM agent tasks (measured 2026-12-14)

Everything below was printed by a command or shown on a page. Hours-to-demo lines are estimates, marked as such.
Nothing was registered, submitted or emailed. Installs are local to this folder (`.venv`, `.rust`).

## 3.2 Universal SEM Defect Hunt Agent: BLOCKED (needs invite + API key)

- **What it is:** hosted API. `semtwin` 0.3.0 is a thin HTTP client (`__init__.py`, `gym.py`, `mcp.py`). Simulation runs on the organisers' server. Gymnasium env and MCP server are wrappers around it.
- **Command:** `.venv/bin/python -c "from semtwin import Client; Client(URL,'').me()"`
- **Printed:** `registration: invite | sandbox: True | public_leaderboard: True`, then `TwinError 401 unauthorized 401: invalid or missing API key` (same for `challenges()`).
- **Access:** practice and sandbox both need an operator key. A key needs an invite code from the organisers (README: "Ask the organisers for an invite and register your team"). Team max 4 operators, 1 sandbox session per operator.
- **Nine tasks** (practice id `try-hunt-*`, scored id without `try-`): particle-find (X,Y, 2 µm), particle-size (4%), pad-crack (1.5 µm), track-crack (0.6 µm), track-short (0.6 µm), patch-etched (3 µm), patch-unetched (side length, 3%), gap-particle (0.45 µm), cone-angle (radians, 10%).
- **Scoring:** one answer per operator per task, no restart, 600 simulated s, 150 actions. Team keeps best score per task, max 9,000. Default formula: `1000·q·exp(−t/t_ref)·exp(−charge/dose_ref) − 50·touch_alarms − 100·(attempt−1)`, q in 0.5 to 1. Per-task `t_ref` is readable only with a key. autoFocus and autoStig are locked in scored runs. Practice: 1,200 s, 420 actions, 3 answers, restartable, zero points.
- **Leaderboard** (`GET /v1/leaderboard`, answered without key): 1 team (`Test_Team_1`), score 0, two practice plays, no scored runs.
- **Latency in organisers' saved notebook output:** init 38.06 s, acquire 2.96 s, step 3.04 s.
- **Keyless side path:** the standalone simulator at the site root loads headless with no key (63 inputs, 83 buttons, specimens incl. `soimems, photonic, asic, metalens`, a "Defect hunt" button). Guide says it lacks the challenge seeds and defects.
- **Mismatches:** `daguiam/virtual-instruments-SEM` is 404. `daguiam/semtwin-hackathon` contents 404. The bundled wheel installs fine.
- **Hours to demo (estimate):** 10 to 16 after the key arrives.
- **Verdict:** best fit for the team (MCP server ships in the client), but zero progress possible until the invite is in hand.

## 3.3 Universal SEM Metrology Agent: BLOCKED (invite by email)

- **Access:** same server and client. `/v1/info` lists `universal-sem-metrology`, state `open`, registration `invite`. Task README: "During the hackathon, access is by invitation only. Email one of the contacts" (Diogo Aguiam, Boris Slautin). Nothing was requested.
- **Tasks:** 16 measurements on 4 specimens (`soimems`, `asic`, `metalens`, `photonic`), each returns one number. Tolerances 1% to 4% (for example MEMS pitch 1%, M1 width 4%, grating duty 3%). Full list in `starter/3.3_.../Metrology_Starter/tasks.json`.
- **Scoring:** one answer per operator per task, no restart, 600 simulated s, 180 actions. Out-of-tolerance answers earn zero. Team best per task, max 16,000. Accuracy, microscope time and stage contact alarms count.
- **Leaderboard:** empty (`"teams":[]`).
- **Mismatch:** brief says "maximum of four attempts per command". Starter says one answer per operator. My reading (not stated on the site): four comes from the 4-operator team limit.
- **Hours to demo (estimate):** 14 to 20 after the key arrives. Tolerances are tight, so per-specimen CV is needed.
- **Verdict:** same client, env and server as 3.2, so the harness carries over. Take it only as an add-on to 3.2, and only if the invite comes early.

## 3.22 Autonomous TEM Operation Through a Browser Interface: RUNS

- **What it is:** one static 5.5 MB HTML file with a gzip+base64 Rust/WASM app (egui + WebGL) drawn on a single `<canvas id="tem">`. No server, no account.
- **Command:** `.venv/bin/python scripts/tem322_probe.py` (playwright 1.66 in the venv, system Chrome, headless).
- **Printed:**
  - `ready in 2.2 s`, `elements: 12`, `body: [CANVAS#tem, INPUT, SCRIPT#wasm, SCRIPT]`, `gl: True`
  - `F7 (control panel): 13.91 % of pixels changed`, `F8 (camera image): 37.44 %`, `F12 (session report): 30.00 %`
  - `F then W x25 (FOCUS knob): 22.90 %`, `M then W x4 (MAG knob): 23.83 %`
  - `toDataURL length 1475610`
- **Controls:** 33 knobs and buttons, all keyboard-bound (letter selects a knob, W/S and A/D turn it, digits press buttons). F7 opens a panel with +/- buttons and numeric values. F8 shows camera image and FFT. F9 swaps specimens and labs.
- **State:** not in the DOM. Values are text drawn inside the canvas (F7 panel, bottom status bar), so the agent needs screenshots plus a VLM or OCR.
- **Built-in goal check:** labs are chosen by URL hash (`#03-au-hrtem` tested, the repo has scenario files 00 to 09). F12 prints a report, for example `Goals: 0 / 2`, `[ ] Scherzer focus (-60 +/- 20 nm)`. That gives an objective pass or fail.
- **Scoring:** none defined. Judged on a runnable agent plus a demo.
- **Hours to demo (estimate):** 6 to 10.
- **Verdict:** lowest risk of the four. Nothing gates it and it matches the team's browser-agent strength.

## 3.6 Sample-Efficient CNT Characterization: RUNS

- **Install:** needs Rust. No wheel, no release, not on PyPI. A local toolchain in `.rust/` built `temtwin` in 1 m 08 s.
- **Command:** `.venv/bin/python scripts/tem36_example.py`, then `python tem_cnt_data/score.py out/<est>.npz tem_cnt_data/eval`
- **Printed:**
  - `acquire: shape=(512, 512) dx=8.0 nm/px mean=574 e/px instrument t=0.5 s wall=1.29 s`
  - `truth.tubes in view: 1215 segments; keys=[a, b, bundle, id, inner, length, outer, strand, walls]`
  - `CONTROLS=58 CONSOLE=27 FAULTS=18`
  - `train-S1 mag 1e5, 4 s exposure: dx=0.200 nm/px field=51 nm mean=8 e/px wall=0.23 s`
- **API:** `temtwin.open(scene, samples, seed, n)` returns `(Instrument, Truth)`. Instrument: `set, get, acquire, move_to, wait, exchange, console`. Truth: `tubes, atoms, obs, fault`. Fully local, no network.
- **Dataset:** 33 train + 25 eval TOML specimen recipes, plus 28 test in `test.tar.age` (passphrase published when the challenge ends). 1 to 4 tube kinds per sample, median outer diameter 0.34 to 17.44 nm, up to 9 walls. Line 1 is the reactor log the agent may read. The rest is ground truth.
- **Scoring:** `score.py` gives mean 1-Wasserstein distance (nm) of outer diameters over eval. Measured baselines: empty submission 4.594, constant 2 nm 2.971, catalyst size from the reactor log 1.141.
- **Mismatches:** brief promises "20 to 80 images per sample" but the repo has no images, you render them. Brief asks for length and time-to-accuracy, `score.py` scores diameter only with no time term.
- **Hours to demo (estimate):** 12 to 18. The hard part is measuring 1 nm tubes at 8 e/px, which is image analysis, not agent work.
- **Verdict:** fully open with a real local metric and free training labels, but the win depends on CV skill more than harness skill.
