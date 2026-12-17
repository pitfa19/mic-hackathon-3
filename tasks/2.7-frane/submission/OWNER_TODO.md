# What only Frane can do · task 2.7

Form deadline: **Fri 18 Dec, 05:59 Zagreb**. Team target: 04:00. Everything here is local. Nothing has been published or sent. **No video was built** (see item 5).

Already done: the twin (`solutions/frane/afm_twin/`, contact and tapping mode), one entry command (`uv run reproduce.py`, about 2 min), unit tests, an executed notebook with five cause-and-effect examples, the offline page (`solutions/frane/page/afm_twin.html`, checked in a browser for both tabs and three presets), the comparison with published results, the two failed diagnosis tests as a record (`solutions/frane/diagnosis/`), paper figures and two-page paper with **empty prose slots** (`paper/main.tex`), a teammate review sheet ([REVIEW.md](REVIEW.md)).

**Honest status in one line:** this is a simulation-only twin with 20 of 25 written checks met and 5 missed (T4, C6, A3, A5, A6). It was 19 of 25 at first; the energy check passed only after a later fix of the simulator, limits unchanged. It has two attempts to diagnose a bad scan from its images that both failed. Say both plainly.

## Your list, in order

1. **Team review first.** Send [REVIEW.md](REVIEW.md) to Fabijan and Lovro.
2. **Fill in the names.** `shared/submission-kit/team.json` (team name, surnames, emails, affiliations, roles; shared file, agree first). Then replace the `TODO` names at the top of `paper/main.tex`.
3. **Write the paper text.** In `paper/main.tex` replace each red `\owner{...}`: there are 7 (summary, problem, approach, two figure captions, results, limits; the checker prints 8 because line 2 of the file names the macro). Facts are in the `% facts` comments above each slot and below. **Say clearly that everything is simulation and that the diagnosis failed.**
4. **Write the description** in `submission.json`, field `description`, 500 characters at most (the paper summary can be the same text). Do not present the diagnosis as a result.
5. **Video:** none built, as agreed. If you want one later, the honest story is "a twin with written checks, and where it failed", not diagnosis.
6. **Check two things only you can confirm:** the AI tools line in `submission.json` (it lists Claude Code only; add others you used, and the tag "Claude API credits" if applicable), and the `prior_work` list (what existed before 15 Dec 16:30).
7. **Say yes or no to publishing.** A ready copy of the public code is in `~/mic-agents/export27` (no compiled files; the C kernels build themselves). It goes online only after your yes. Pick a licence, there is none yet. Then fill `links.repo` and `links.paper` and replace `@@REPO@@` and `@@VIDEO@@` in `paper/main.tex` (the baseline text is already filled in: not tested).
8. **Send the form** (`python3 tools/submission.py form 2.7`). You tick the agreement boxes.

**Reproduce:** `cd tasks/2.7-frane/solutions/frane && uv run reproduce.py` (about 2 min; needs a C compiler for tapping, contact mode has a slow fallback). It does not rerun the two diagnosis tests (stored, 45 and 25 minutes to regenerate).
**Paper space:** the PDF has 2 pages with empty slots; about 60 / 60 / 90 / 20 / 150 / 20 / 90 words in the seven slots (summary, problem, approach, caption 1, results, caption 2, limits) should still fit; much longer text pushes the figures to a third page.

## Words used here

- **Twin:** a program that behaves like the microscope: you set the tip, the sample and the scan, it returns the images and the force.
- **Contact mode:** the tip drags on the surface; the feedback keeps the force constant. **Tapping mode:** the cantilever oscillates and the feedback keeps the oscillation amplitude constant.
- **Gain:** how fast the feedback reacts. Too low: blur; above a calculated limit: ringing.
- **Written checks:** each check or prediction (a formula or a number) was written down before the run; failures are kept.
- **Diagnosis:** naming what is wrong with a scan from its images. It failed twice.

## Facts for each paper slot

**1. Summary / description:** simulation only; contact and tapping twin with Python API, offline page with live force needle, notebook and tests; 25 written items: 20 of 25 met, 5 missed (T4, C6, A3, A5, A6), 19 of 25 at first (the energy check passed only after a later fix of the simulator, limits unchanged); the twin does not diagnose scans (two tests failed).
**2. Problem:** challenge 2.7 asks for a runnable, programmable AFM twin whose output changes with a physical parameter or setting; our earlier replay (0/30 pairs) was scored against another simulated loop, not the true surface.
**3. Approach:** two kernels (contact; tapping with RK4), checks first (resonance curve, energy balance, time step), then one setting at a time against a formula written before the run; page physics ported to JavaScript and tested against Python.
**4. Fig. 1 caption:** same synthetic sample in both modes: (a,b) contact height and peak force, (c,d) tapping height and phase.
**5. Results:** wins (bounds rounded up): lag error within 4e-5, stability limit within 2 %, edge width 3 % / 27 %, ring-up time 4e-5, page equals Python 1e-13. Misses (the red rows): branches 94.3 % vs 95 % and hysteresis, gain slope -0.42, force plateau, wrong phase prediction, adhesion trend. The energy check was a sixth miss at first (0.0126 vs 0.001 at 256 steps) and passed after the later kernel fix (0.000014; limits unchanged; an independent scipy check agreed in 3 of 4 cases within limits written beforehand, the stiff SiO2 case missed our own 1e-4 limit with 3.6e-4, 9.0e-5 at 512 steps, so a smaller step is advised for stiff samples). Literature (Garcia and San Paulo): both planned comparisons failed and still fail; no bug found; the contact distance a0, which the paper does not print, decides the 10 nm case (0.165 nm, our value: no transition; 0.190 nm: transition at 0.67 as published) and the start condition matters; found after the fact, NOT agreement; step height and the 30 and 60 nm cases still disagree; do NOT write "matches at 60 nm" (that was a cut chosen afterwards); diagnosis 68.8 % and 76.1 % (made with the code before the review fixes).
**6. Fig. 2 caption:** (a) lag error predicted vs simulated, (b) stability limit predicted vs simulated, (c) the wrong prediction: phase stays flat with stiffness.
**7. Limits:** simulation only; assumed instrument constants; point-mass first mode; no real scan; one test that would settle it: measured amplitude-distance and phase-distance curves on one cantilever and sample.
