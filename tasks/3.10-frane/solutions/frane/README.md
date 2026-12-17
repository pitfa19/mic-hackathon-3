# Tip-wear alarm for AFM scans (MIC Hackathon 3, challenge 3.10)

An AFM tip can break, go blunt or pick up debris in the middle of a scan. This code reads the scan **one line at a time** and raises an alarm when the tip seems to have changed, without ever looking at a later line.

## Result and limits (read this first)

**On the 50 public validation scans, scored once after everything was frozen: 35 of 40 damaged scans caught, 1 of 10 clean scans alarmed; mean delay 74.5 lines, median 3.** The damage is **simulated** (the organisers' simulator); nothing here was tested on a real tip crash.

- Clearly better than the organisers' baseline (35 vs 16 of 40, mean delay 74.5 vs 283.2 lines).
- About level with the best public entry we found (33 of 40, their own number, not rerun, p = 0.76).

| Limit | Number |
|---|---|
| **One glitch line makes it alarm.** A 2 nm step on one line of a clean scan (new simulated scans, official threshold) | **64 of 120 clean scans alarm (53 %)**, 14 of 30 public training clean scans. At 0.5 nm still 35 %. |
| **"Median 3 lines" needs an abrupt onset.** Median delay, 120 abrupt-type damaged scans, onset in 1 / 10 / 50 lines | **3 / 18.5 / 42 lines** (mean 62 / 153 / 170) |
| Clean validation scans that alarmed | 1 of 10 (a rate anywhere up to 44 % fits that) |
| Where the alarms on the 40 public clean scans are | both on outside images: 2 of 6 (0 of 34 on analytic surfaces) |
| Real DNA surfaces (afMLevel), public training scans | 3 of 8 caught (the 3 validation ones were all caught) |
| Validation scans used before | 20 of the 50 were used in older repo work (11 of 14 caught there; 24 of 26 on the other 30) |
| How the network was chosen | one checkpoint picked from several; public training scans (4 looks) took part in that decision |
| Training data | simulated scans from the organisers' simulator only. **Whether that is allowed is an open question to the organisers** (asked on 17 Dec, no answer yet) |

The robustness rows (glitch, onset spread, drift, rough textures) were made **after the final result**, on new simulated scans and training scans only, with the detector unchanged. Plan: [ROBUSTNESS_PLAN.md](ROBUSTNESS_PLAN.md), full table: `out/tables.md`, made by [`reproduce.py`](#rebuild-every-number-and-figure).

## Quick start

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt            # Python 3.12; numpy, scipy, torch, matplotlib, pinned
python3 reproduce.py                       # rebuild every number and figure from results/ (seconds, no data download)
python3 -m unittest discover -s tests      # 18 tests, including causality
```

### Run the alarm on a folder of scans

```bash
python3 run_alarm.py FOLDER --out alarms.csv                      # organisers' public format, see below
python3 run_alarm.py FOLDER --tau strict --save-p p_traces/       # the stricter threshold, keep the score per line
```

`FOLDER` holds one `.npz` per scan with arrays `height_trace` and `height_retrace` (lines x columns, nm), as in the organisers' `data/release` layout. The pixel size is read from a `manifest*.json` in the folder (entries with `file` or `scan_id` and `pixel_size_nm`) or given once with `--pixel-size-nm`. Labels in a manifest are never read. The output CSV has `scan_id, n_lines, pixel_size_nm, tau, alarm_line, max_p` (`alarm_line` is -1 when nothing fired). The lines are fed one by one; the program cannot use a later line.

The organisers' gated `.afmr` containers are read by their own harness. To run the **full** detector (alarm, damage type, tip radius, surface) inside it, use `organiser_adapter.py` (usage in the file). That needs their `evaluation` package, which we do not copy.

### Organisers' blind test (50 scans, no labels)

`results/blind_test_predictions.csv` holds our predictions for the blinded test released on 16 Dec: **39 of 50 scans flagged**. It was made in one run on 17 Dec with the organisers' own `blind_submit.py`, the frozen detector and the official threshold; nothing was changed afterwards. We have no labels, so **we do not know the score**. To make the same file, unzip the blind-test package and run, inside it:

```bash
P=/path/to/this/folder
python3 -m venv .venv && . .venv/bin/activate      # Python 3.12
pip install -r $P/requirements.txt cryptography==48.0.1
PYTHONPATH=$P:$P/src:code python code/evaluation/blind_submit.py --detector organiser_adapter:TipWearDetector \
    --manifest data/blind_test/manifest.json --scans data/blind_test --out predictions.csv --tau 0.5036087936832458
```

CPU only. The 50 scans took 4 minutes on an Apple laptop; add `--limit 2` for a quick try.

In Python:

```python
import tipwear
alarm = tipwear.TipWearAlarm(pixel_size_nm=1.0)          # threshold: tipwear.TAU_OFFICIAL, or TAU_STRICT
for trace_row, retrace_row in scan_lines:                # in scan order
    p = alarm.step(trace_row, retrace_row)               # probability that the tip changed by now
    if alarm.fired: print("alarm on line", alarm.alarm_line); break
```

## Rebuild every number and figure

`python3 reproduce.py` reads only `results/` (compact saved results, no scans) and writes `out/numbers.json`, `out/tables.md` and `out/figures/`. It prints 19 checks: our recomputation against the values the original runs wrote down (35/2/3, means and intervals, baseline 16/1/23, calibration 38 of 1,000, gate result, per-source counts, robustness sizes). Exit code 1 on any mismatch.

It does **not** rerun the validation scoring. That ran once, after the freeze, and never again.

## What is in here

| Path | What |
|---|---|
| `tipwear.py` | the alarm: streaming class, thresholds, delay rule |
| `run_alarm.py` | command line for a folder of scans |
| `organiser_adapter.py` | the full detector for the organisers' harness |
| `src/`, `models/` | **frozen** network code and weights (unchanged bytes, checked by `results/freeze.json` and a test) |
| `reproduce.py`, `report.py`, `figures.py`, `stats_utils.py` | numbers, tables, figures, intervals |
| `results/` | saved results: final scores per scan, baseline, calibration, gate, robustness records (1,740), example scans |
| `build/` | scripts that made the results (they need the organisers' simulator, so they are not part of `reproduce.py`) |
| `tests/` | package tests (frozen hashes, causality, streaming form, command line, saved results) |
| `ROBUSTNESS_PLAN.md` | the plan of the robustness table, written before its runs |

## How it works, briefly

A small convolutional network looks at each new line (trace and retrace, three lines deep at several spacings) and passes a summary to a recurrent unit that remembers the lines before. Its output is the probability that the tip has changed by now. The first 48 lines never alarm. It was trained on about 74,000 simulated scans with the changes placed at random lines. The alarm threshold was set so that at most 2 of the 40 public clean scans alarm (official rule, 0.5036), and, in a stricter variant, so that at most 38 of 1,000 new simulated clean scans alarm (0.4377, upper 95 % limit 4.95 %). That 5 % promise holds only for the average mix of the organisers' simulated surfaces.

## Data, terms and credit

- No organiser scan is stored here. Per-scan results keep only the scan id, class, onset, alarm line and source label. The figures use scans from our own runs of the organisers' simulator on analytic surfaces (and our own procedural textures), not the organisers' distributed images. The organisers' package has no stated licence for copying its code or images, so none of it is copied.
- Outside images in the public scans come from afMLevel (CC BY 4.0; Pyne et al. 2021, Whittle et al. 2024) and SimuScan; they are credited in the paper.
- Public entries (uegn/hackathon-project, AIxiaolong275 detector v6) are cited with their own self-reported numbers and were not rerun.
- Disclosure, credits and tools are listed in the paper (`paper.pdf` in the public repo).

## Checks done on this package

- Frozen files hash to the values recorded before the final run (`results/freeze.json`); weights `models/phystream_v2.npz` SHA-256 `d3c6bccf...`.
- The robustness generator reproduces the organisers' `simulate_scan` bit for bit on 4 scans, and the whole-scan network equals the streaming form to 2e-7 on 6 scans (`results/robustness_checks.json`).
- `run_alarm.py` gave the same alarm lines as the saved per-scan results on 4 public training scans (230, none, 657, 427).
- An independent review (17 Dec) confirmed the numbers, the causality (cut-and-garbage test, bit-identical) and found the glitch and onset-speed weaknesses reported above.
