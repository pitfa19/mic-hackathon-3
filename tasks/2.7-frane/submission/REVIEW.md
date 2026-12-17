# Teammate review sheet · Task 2.7 (Simulate AFM scanning)

**Status:** everything here is **simulation only**. Code, results, an offline page, a notebook, tests and a 2-page paper draft with empty prose slots (`paper/main.pdf`) are ready for review. No video. Please try to break the claims below, especially the ones marked **check**.

## What the task asks
A runnable AFM digital twin with a Python API that shows how a physical parameter or scan setting changes the output; contact or tapping mode (both encouraged); probe motion and forces, feedback, stiffness, adhesion, optionally bandwidth and drift (organizer brief, section 2.7).

## What we did
1. A contact-mode twin (Hertz contact, adhesion, deflection lag, noise, z piezo with delay, PI feedback, tip shape, drift) and a tapping-mode twin (driven cantilever, DMT force, lock-in amplitude and phase, amplitude feedback).
2. Checks and predictions written **before** each run (`solutions/frane/diagnosis/PLAN2.md`): known answers (resonance curve, phase, energy balance, time step) and one-setting-at-a-time trends against formulas.
3. A small API, an executed notebook (5 examples), unit tests, one command (`uv run reproduce.py`, about 2 min), an offline page (`solutions/frane/page/afm_twin.html`) with sliders, trace/retrace and a force needle, and a comparison with published results.
4. Two attempts to **diagnose** a bad scan from its images (recorded in `solutions/frane/diagnosis/`). Both failed.

## Results (simulation only; `solutions/frane/results/summary_pass_fail.json`)
- 25 written items: **20 of 25 met, 5 missed (T4, C6, A3, A5, A6). It was 19 of 25 at first; the energy check passed only after a later fix of the simulator, limits unchanged.** The 19 and 6 were the same before and after the bug fixes of an independent review (`solutions/frane/results/before_after.json`); the energy fix is in `before_after_energy_fix.json` (only T3 changed).
- **Independent scipy check** of the fixed tapping kernel (`solutions/frane/independent_check/`, limits written before the first run): 3 of 4 cases within the limits written beforehand; the stiff SiO2 case missed our own 1e-4 nN nm energy limit (3.6e-4 per cycle at 256 steps, below the 1e-3 of the check list; amplitude, phase and peak force agree; 9.0e-5 at 512 steps, 1.7e-5 at 1024). For stiff samples a smaller step is advised.
- Pass: contact lag error = slope x speed / gain (within 3e-7, 18 runs); tapping amplitude lag (4e-5); loop stability limit vs Nyquist formula (within 2 %, 12 cases); tip edge width (3 % contact, 27 % tapping, limit 30 %); ring-up time 2Q/omega0 (4e-5); drift ramp; tapping resonance, phase, mean force identity, time step; page equals Python (1e-13, a port check).
- Compared with Garcia and San Paulo, Phys. Rev. B 60, 4961 (1999): same model family, but **both comparisons planned before the run failed**; the earlier "matches contact onset at 60 nm (0.975 vs 0.97)" used a cut chosen afterwards. Rerun with 0.05 nm steps: no steplike transition at 10, 30 or 60 nm, no transition at 10 nm (attractive branch down to zc/A0 = 0.16, paper: transition at 0.67); intermittent contact in the attractive regime does appear. The twin does not reproduce the published small-amplitude behaviour. **Still fails after the energy fix (after the fact):** no bug found; the contact distance a0, which the paper does not print, decides the 10 nm case (a0 = 0.165 nm, our value: no transition; 0.190 nm: transition at 0.67 as published) and the start condition matters; this was found after the fact and is not agreement; step height and the 30 and 60 nm cases still disagree.

## What failed (stated plainly)
- **Energy check (tapping), no-loss case, was the sixth miss at first:** 0.0126 vs 0.001 nN nm at 256 steps per period with the old kernel (post hoc 0.0009 at 1024). Cause: the force slope kinks at the contact distance and RK4 steps crossed it. After the later fix of the kernel (limits unchanged) it is 0.000014 at 256 steps; see the independent check above (stiff case missed our own limit). Please check whether the fix is the right reading.
- **Two branches:** 94.3 % agree vs 95 % needed; the 6 misses touch the surface with a net attractive force (also described by Sahin, arXiv:0712.2833). Small-amplitude hysteresis 0.145 vs 0.2 predicted.
- **Gain slope on a synthetic particle surface** -0.42 vs -0.7 to -1.3; **tapping force** plateaus; **phase vs stiffness** prediction was wrong (energy balance fixes it); **adhesion** trend left contact.
- **Diagnosis (made with the code before the review fixes, not rerun), one scan:** 68.8 % correct (80 % needed); nothing wrong left alone 30 % (90 %). **Two scans, new surface types:** 76.1 % (85 %), 43 % (90 %), probe over force limit 6.1 % (5 %). Smooth surfaces are read as a blunt tip.

## Where to look for weak spots (check)
- **Twin against twin:** the diagnosis cases come from the same kind of simulator that diagnoses them.
- **Assumed constants:** piezo, delay, noise, tip and sample values are round numbers, not calibrated.
- **Baseline fairness:** the 14 Dec baseline (contact only, 120 lines) had no written checks, so it was not run against the 25 items and the headline baseline says "not tested".
- **Page:** only the contact tab runs in the page; the tapping tab shows 8 stored images. The agreement test checks the port, not the physics.
- **Bug fixes after an independent review (17 Dec):** tapping Kp unit, off-resonance phase prediction, peak-force clamp at 0, delay one step too long (C, Python fallback, page), `ny > nx` now an error, Instrument noise applied in tapping and tapping noise independent of the time step, tapping engagement at high setpoint and low gain. One regression test each (`tests/test_review_fixes.py`, each fails on the old code). All 25 items rerun with the same limits: no status changed. The diagnosis verdicts predate these fixes. Reviewer's three extra cause-and-effect results are tested there too.
- **Fixes made after a first run, before any trend** (all in `diagnosis/REPORT2.md`): RK4 instead of a second-order scheme (1.1 deg phase error at Q 400), pixel averaging in tapping channels, a wrong test formula in one drift check (counted nx wrongly), and a second literature run with a0 = 0.165 nm after the first (a0 = 0.3 nm) did not match; both literature runs are stored.
- **Pass rules changed before the unseen data existed:** see the amendments at the end of `diagnosis/PLAN.md` and `PLAN3.md`.
