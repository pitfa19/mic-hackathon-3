# Review sheet for teammates · task 3.10 (detect probe wear during scanning)

Please read this before the text and the video are written. You do not need to run anything; the checks below say where each number comes from. Everything is **simulated damage**.

## What is claimed

An alarm that reads an AFM scan one line at a time and says when the tip seems to have changed. On the 50 public validation scans, scored once after everything was frozen: **35 of 40 damaged scans caught, 2 alarms too early, 3 missed; mean delay 74.5 lines, median 3; 1 of 10 clean scans alarmed**. The organisers' baseline on the same scans: 16 of 40, mean 283.2, median 184.

Wording we want to keep: *clearly better than the organisers' baseline; about level with the best public entry we found (33 of 40, their own number, not rerun, p = 0.76)*. Never "ahead", never "best".

## Claims and where to check them

| Claim | Number | Where |
|---|---|---|
| Caught / early / missed, mean, median | 35 / 2 / 3, 74.5, 3 | `solutions/frane/results/final_scores.json` (per-scan rows), rebuilt by `python3 reproduce.py` |
| Baseline | 16 / 1 / 23, 283.2, 184 | `results/baseline.json` (the organisers' detector and scorer on the same scans) |
| Paired mean-delay difference | -208.7 [-282.0, -142.1] lines | `results/baseline.json`, same 40 scans |
| 35 vs 33 of 40 | Fisher p = 0.76 | `report.py`; their 33 is self-reported, not rerun |
| Final score was run once | one file, hashes before | `results/freeze.json`, the work folder's `STATE.md`; the first attempt crashed before any scan was opened |
| The alarm is causal | cut-and-garbage test is bit-identical | `tests/test_package.py` (class `Causality`) and the independent review |
| Alarms on public clean scans | 2 of 40 official, 3 of 40 strict; 0 of 34 on analytic surfaces, 2 of 6 on outside images | `reproduce.py`, Table 2 in `out/tables.md` |
| Real DNA scans | 3 of 8 caught (training); the 3 validation ones all caught | same |
| Robustness table (after the final result) | see Table 2 of the paper | `results/robustness_records.json` (1,740 records), plan `ROBUSTNESS_PLAN.md` written before the runs |

## Please look hard at these (our weak spots)

1. **Everything is simulated.** Three of the four damage types start in one line in the organisers' simulator. Nothing says how the alarm does on a real tip crash.
2. **One glitch line triggers false alarms.** A 2 nm step on 300 pixels of one line of a clean scan alarms 64 of 120 new simulated scans (53 %). Even 0.5 nm gives 35 %. Slow drift, rough textures and a flat surface do not (2, 2, 3 and 0 of 120).
3. **"Median 3 lines" needs an abrupt onset.** The network reads 3 lines at a time. Spread the same change over 10 lines: median 18.5; over 50: 42. Double tips lose most (median 3 to 145 to 200 lines). We think it still beats the baseline, but the baseline was not rerun on these new scans.
4. **Not a clean test.** 20 of the 50 validation scans were used in older repo work (baseline run, labels read). The first 20 look worse than the other 30 (11 of 14 caught against 24 of 26), the opposite of leakage. One checkpoint was picked from several; public training scans (4 looks) entered the keep-or-drop rule between version 1 and version 2.
5. **Training on the organisers' simulator** may or may not be allowed. Open question, not yet asked.
6. **Only 50 scans.** 1 false alarm in 10 clean scans fits any true rate up to 44 %. The 5 % promise (38 of 1,000, upper limit 4.95 %) holds for the average mix of analytic surfaces, not per surface (up to 7.8 % for circular fibres).
7. **Comparisons with public entries** are their own numbers, not rerun, same 2-in-40 rule. uegn reports a lower median (2.5); AIxiaolong275 a better tip radius error (6.0 nm against our 7.2).
8. Rough textures in the robustness table come from the same generator family the network was trained on, so they are not an out-of-family test.

## Questions we would like you to answer

- Is the baseline fair? (Their detector, their scorer, the same 50 scans, their calibrated threshold 0.5000257.) Should we also show it on the new robustness scans?
- Is Table 2 clear for a reader who has not seen the plan? Is "abrupt-type scans" the right name for fracture, double tip and debris?
- Is anything in the disclosure missing (what existed before 15 Dec 16:30, what is credited, tools)?
- Is it fine to leave real-image examples out of the figures until the organisers' terms are clear?

## References checked

No web access was used. Checked against local sources: afMLevel, Pyne 2021 and Diggines 2024 (title, journal, DOI) against the organisers' `attribution.json` shipped with the data; Villarrubia 1997 against the earlier 2.7 reference list of this repo; the two public entries against the 17 Dec research notes (links, licences: AIxiaolong275 MIT, uegn none found). Clopper and Pearson 1934, NumPy 2020, SciPy 2020 and PyTorch 2019 are standard references written from memory with their DOIs. **Please open the four DOIs once** (`10.1093/biomet/26.4.404`, `10.1038/s41586-020-2649-2`, `10.1038/s41592-019-0686-2`, `10.6028/jres.102.030`) before submitting.

## How to rebuild

`cd tasks/3.10-frane/solutions/frane && python3 reproduce.py` (seconds). It checks 19 numbers against the values the original runs saved. Tests: `python3 -m unittest discover -s tests`. Do not rerun the final validation scoring.

Checked online by MAIN on 17 Dec: all six journal DOIs exist and match title, journal, volume and year (Crossref).
