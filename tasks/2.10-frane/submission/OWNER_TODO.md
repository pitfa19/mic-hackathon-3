# What only Frane can do · task 2.10

Form deadline: **Fri 18 Dec, 05:59 Zagreb**. Team target: 04:00. Everything here is local. Nothing has been published or sent.

Already done: simulation code, frozen results, an **extra stress test run after the final result** (`solutions/frane/stress/`), one entry command (`uv run reproduce.py`, about 15 s), a notebook with saved outputs, paper figures and two tables, verified references, a 2-page paper PDF with empty text slots (checked with filler text: it stays at 2 pages), a teammate review sheet (`REVIEW.md`), and a ready export copy in `~/mic-agents/export210`.

## Your list, in order

1. **Team review first.** Send [REVIEW.md](REVIEW.md) to Fabijan and Lovro so they can check the claims, baseline fairness, and weak spots before prose and video.
2. **Fill in the names.** `shared/submission-kit/team.json`: team name, surnames, emails, affiliations, roles. The team shares this file, so agree on it first. Then replace the `TODO` names at the top of `paper/main.tex`.
3. **Write the paper text.** Open `paper/main.tex` and replace each red `\owner{...}`. There are 6. Facts are below and also above each slot in the file. **Say clearly that everything is simulation.**
4. **Write the description** in `submission.json`, field `description`. 500 characters at most. The paper summary can be the same text.
5. **Video (after the team review).** Skipped for now until Fabijan and Lovro finish reviewing the content. Draft storyboard/scenes files are left in `video/` untouched; no clips, voice, or assembly were built yet. After review, finalise shots, record about 300 words (`video/narration.m4a`), assemble, and upload as Unlisted titled `MIC Hackathon 3 · Task 2.10 · Simulate thermal drift in AFM`.
6. **Check two things** nobody else can confirm:
   - The AI tools list in `submission.json`. If the team used Claude API credits, add the tag `"Claude API credits"`.
   - The list of what existed before 15 Dec 16:30 (`prior_work`).
7. **Say yes or no to publishing.** A ready copy of the public code is in `~/mic-agents/export210`. It goes online only after your yes. Pick a licence for our code too, there is none yet.
8. **Send the form.** `python3 tools/submission.py form 2.10` prints the answers. You tick the two agreement boxes yourself.

An agent can do the steps in between: put in the links, rebuild the paper (`tectonic main.tex` from `paper/`), build the video after review, and run the check.

**One command to reproduce everything:** `cd tasks/2.10-frane/solutions/frane && uv run reproduce.py` (about 15 s). It never reruns the frozen final test or the stress test's final run; do not run `final.py` or `stress/stress.py final`.

**Paper space:** the PDF has 2 full pages with empty slots. With about 60 / 60 / 95 / 20 / 150 / 90 words in the six slots (summary, problem, approach, caption, results, limits) it still fits on 2 pages. Much longer text will push Table 2 to a third page.

## Words used here

- **Digital twin (simulation only)**: a 6-part heat network (heater, copper stage, Macor holder, silicon sample, aluminium head, steel 304 frame) that outputs synthetic temperatures, 4 holder sensor readings, X/Y/Z drift, and timed 512 s AFM scans. Nothing was run on a real microscope.
- **True temperature hold**: the stage controller keeps the stage temperature steady (within 0.02 K after 2 min), unlike a **constant-power hold** where heater watts stay fixed and the stage keeps warming.
- **Old two-lag method**: an earlier estimator using two short lags (0.5 and 4 s) fitted on one constant-power run.
- **Slow-lag bank (our method)**: ridge linear map from the 4 smoothed holder sensors (2 s) plus 6 slow causal echoes (10 s to 7000 s, about 2 h) of their mean reading, calibrated on 3 runs (1 power + 2 temperature, ~1 h each).
- **Re-visits**: checking a reference feature every 64 s during the scan (assumed 0.5 / 0.5 / 0.3 nm noise, zero time cost in the main test; in the stress test each re-visit costs an assumed 20 s).
- **Stress test**: an extra test run once after the final result, simulation only. It changes the simulated instrument (temperature-dependent links, radiation, drifting room, warm start, sensor lag, heater pick-up) and asks whether the same, unchanged correction still works. Words fixed before the run: HOLDS (at most 10 % of the drift left, at most 5 % of scans worse than none, error at most twice the control), BREAKS (more than 50 % left, or more than 25 % of scans worse, or worse on average), DEGRADES in between. It does not change the headline.
- **40 random worlds**: 40 random simulated instruments (±30% capacities/links/lengths, random sensor positions/offsets/noise, room swings, extra unknown slow part in 24 of 40, sample re-mounted after calibration), scored once after freezing the code hash in `FREEZE.txt`.

## Facts for each paper slot

**1. Summary and description (2-3 sentences, <= 500 chars)**
- Everything is simulation; nothing was tested on a real AFM.
- In our 6-part thermal twin (Run 1), the stage stays steady within 0.02 K during a hold, yet slower parts behind it keep warming so drift continues 87 / 50 / 182 nm (X / Y / Z) in the first 10 min.
- Across 40 random simulated instruments (160 early temperature holds, scored once), a slow-lag bank on 4 sensors cuts 3D drift error from 108 to 6.3 nm (old two-lag: 24.2 nm). Do not put the live re-visit number (1.9 nm) in the summary: it assumes re-visits cost no scan time and up to 1 s look-ahead.
- Limits: needs 3 calibration runs per instrument (3.15 h of instrument time once); uncalibrated nominal twin fails (207 nm); 15 min into a hold, 10 of 160 cases worsen vs no correction.
- Extra stress test (after the final result, simulation only, headline unchanged): the correction holds for realistic physics changes and breaks when the sensors lag after calibration.

**2. Problem**
- Task 2.10 asks for a digital twin showing how temperature changes cause 3-axis AFM drift and bend a timed raster scan, keeping constant heater power separate from true temperature holds.
- Heated AFM stages can take hours to stabilise (US Patent 8,869,310) with ~1-2 nm/min drift targets (US Patent 11,940,461); bimetal cantilever bending adds tens of nm/K in Z (Ramos et al. 2007; Mordue 2022).
- In Run 1 (5 K/min to +15 K, 40 min hold), the stage holds steady after 2 min, yet the holder, head, and steel frame (slowest time constant 73 min) keep warming. Drift in the first 10 min of the hold is +87 / +50 / +182 nm (X / Y / Z), shifting middle-column pillars 55, 78, and 86 nm in X and raising raw pillar tops to 140-200 nm (true height 20 nm).
- Mistake and fix in the old two-lag method (old simulator, `diagnose.py`): trained on one constant-power run it gave 0.287 nm on power hold B, but worsened true temperature holds C1 (2.421 to 3.664 nm) and C2 (2.705 to 4.270 nm). A second power run did not help (3.986 / 4.657 nm) because constant-power runs let the fit learn a shortcut between heating speed and hidden temperature. Adding one temperature run cut error to 0.286 / 0.378 nm.

**3. Approach**
- Six linked thermal masses (heater 3, copper stage 15, Macor holder 45, silicon sample 4, aluminium head 150, steel 304 frame 2500 J/K) with heat links, room leaks, 25 W heating-only PI controller, and -15 nm/K cantilever bending.
- Handbook linear expansion coefficients (Engineering Toolbox, MISUMI); all capacities, links, lengths, sensor weights, noise (0.02 K), and bending are assumed round numbers.
- All 7 physics checks pass (`checks.txt`): energy balance 4.3e-10, uniform-T drift 0, 24 h drift rate 2.2e-9 nm/min, dt 1 s vs 0.05 s < 5e-11 nm, Z sign right, stage spread 0.017 K after 2 min, matches scipy LSODA within 0.019 nm.
- Estimator (slow-lag bank): 4 smoothed sensors + 6 causal first-order lags (10 s to 7000 s) of their mean reading. Because lags follow measured temperature, heater mode matters little. Weights come from 3 ~1 h calibration runs (V3: 1 power + 2 temperature) with 20 s drift tracking.
- Fusion: Gaussian update combining the sensor bank with 64 s feature re-visits (live or after the scan).
- Frozen test (`PLAN.md`, `FREEZE.txt`): 40 random worlds, re-mounted after calibration, 24 of 40 with an extra hidden slow part, 4 temperature + 4 power programmes each, seed from SHA-256 of frozen code, run once.

**4. Fig. 1 caption (one sentence)**
- State simulation only. (a) Run 1 temperatures: stage flat in grey hold while holder/head/frame keep warming (+87/+50/+182 nm in first 10 min). (b) Raw height of the 512 s scan at hold start, no levelling (0 to about 200 nm for 20 nm pillars). (c) The same scan with each line levelled (one pillar shifted 86 nm). (d) Sensors-only unwarped scan on one simulated test world (RMSE 3.9 to 1.7 nm).

**5. Results, including every loss**
- Early temperature holds (160 cases, simulation): sensors-only bank cuts 3D error 108 [96, 122] to 6.3 [5.3, 7.5] nm (diff -102 [-116, -90] nm; better 160/160 vs none, 152/160 vs old two-lag 24.2 nm, 154/160 vs instant map 48 nm). By axis: X 47.7 to 2.1, Y 27.9 to 1.6, Z 87.0 to 5.1 nm. Median 5.9% left, 0/160 worse.
- Live fusion with 64 s re-visits: 29.5 to 1.9 [1.7, 2.2] nm (160/160 better vs re-visits only). Assumes zero time cost per re-visit and up to 1 s look-ahead; state both wherever this number appears, never in the summary.
- Hidden slow part (24/40 worlds, H5): bank still cuts error by -102 nm (6.8 nm left vs 5.6 nm without).
- Programme sweeps (default twin, 15 K step): heating at 1 instead of 20 K/min cuts scan drift from 135/79/297 to 25/15/42 nm; waiting 10 min after 20 K/min cuts it to 4/3/7 nm; hold duration (5 vs 90 min) barely changes post-cooling drift (30/2/83 vs 33/3/78 nm).
- **Losses:**
  - Uncalibrated nominal twin Kalman filter = 207 nm (worse than 108 nm uncorrected); calibrated Kalman = 18 nm.
  - 15 min into a hold: little drift left (15.1 nm); sensors-only leaves 14.7% median and worsens 10 of 160 cases; end-to-end straight line (0.88 nm) beats sensors-only (1.68 nm) in 144 of 160 cases.
  - Pre-registered claims H2 (mixed V3 vs 3 power runs P3 for the bank: -0.11 [-0.43, +0.21] nm, 79/81) and H6 (pre-scan tracking + bank: +3.05 [-0.23, +7.75] nm, 100/60) FAILED.
  - Power holds: re-visits alone beat sensors alone live (8.2 vs 13.8 nm) and beat fusion after the scan (1.03 vs 1.14 nm).
- **Extra stress test after the final result** (simulation only, correction not changed, rules written before the run, Table 2 in the paper; `stress/results/final_summary.json`). 22 planned cases, each 40 instruments x 4 programmes: 17 hold, 4 degrade, 1 breaks. The headline replays exactly (108.0 to 6.31 nm); the new control on 40 other random instruments gives 124.6 to 6.0 nm.
  - **Holds for realistic physics changes:** temperature-dependent links and expansion 6.2 nm (three times stronger 8.0), radiation and convection 5.6 (three times the area 4.9), drifting room 8.1 (strong 11.2), warm start after 30 min 9.9, heat flow in many small pieces 6.0 / 5.8, heater pick-up and constant offsets 6.0 to 10.7. All together: 10.0 nm, degrades (median 10.5 % left, just over the 10 % limit).
  - **Breaks when the sensors change after calibration:** lag of the main sensor appearing after calibration 5 s: 15.8 nm, 10 s: 31 nm, 20 s: 61 nm (degrade), 40 s: 111 nm (**breaks**, no correction 125 nm); all four sensors 60 s: 157 nm, worse than no correction. If the lag was already there during calibration: 8.2 nm (one sensor), 23 nm (all four). A constant offset on two sensors (+2 K / -1 K, after calibration) did no harm (6.0 nm) because drift is measured relative to the scan start; this holds only for offsets that stay constant (heater pick-up up to 1.5 K after calibration: 10.7 nm; sensor lag breaks it).
  - **Loses on accuracy to re-visits that cost extra time per scan** and need no calibration (control): re-visits every 64 s interpolated after the scan 2.05 nm (+180 s per scan), waiting 10 min then 2 re-visits 1.22 nm (+640 s), against 6.0 nm at +0 s. The correction beats waiting 10 min alone (16.7 nm, +600 s), 2 re-visits with a straight line (45.6 nm, +40 s) and live re-visits (35.3 nm, +180 s). Calibration costs 3.15 h of instrument time once. Say this plainly.
  - Re-visit time (20 s) and the sizes of the changes are assumptions. Only temperature holds, scans at the start of the hold. Two cases lie at the 10 % limit.
- **Assumed round values, and sensitivity from saved results (not a full sweep):** part sizes (lengths), heat capacities, heat links, sensor positions and noise, the cantilever bending and the geometry are assumed round values, not identified on an instrument; only expansion coefficients are handbook values. The 40 instruments vary capacities, links and lever arms by about 30 % (one standard deviation) and the corrected error stays 6.3 [5.3, 7.5] nm; links and expansion changing with temperature by 4.5 / 13.5 / 27 % give 6.2 / 8.0 / 11.2 nm. No one-at-a-time sweep of part sizes or the bending constant was run, so absolute nm values are tied to the assumed geometry.
- **Exploratory** (24 new worlds): sensor position beats sensor count — S1 near stage alone = 6.5 nm vs S2/S3/S4 = 20/22/42 nm, all four = 5.2 nm, three without S1 = 14.9 nm. Without re-mounting: 2.0 nm; another instrument's calibration: 66 nm (130 uncorrected).

**6. Limits and next steps**
- 100% simulation. The main test worlds come from the same linear RC + linear expansion family as the twin; the extra stress test leaves that family (see Results) and finds the break at the sensors.
- Assumed round-number parameters (except handbook expansion coefficients); cantilever bending fixed at -15 nm/K (literature spans ~4 to 166 nm/K).
- Omits piezo creep, slipping contacts, humidity, tip wear, and scan feedback errors.
- Needs three ~1 h calibration runs (3.15 h of instrument time once) with a trackable feature on the same instrument. The main test starts from room equilibrium; the stress test starts warm (30 min rest: 9.9 nm, holds).
- Main-test re-visits assume 0.3-0.5 nm noise and zero time cost; in the stress test they cost an assumed 20 s each and re-visits without calibration win on accuracy. Live estimate interpolates 1 s sensor readings (up to 1 s look-ahead).
- Part sizes, heat capacities and heat links are assumed round values (see Results).
- Settling test: record real temperatures and feature drift over 3 calibration runs plus a true temperature hold on one heated-stage AFM.

## Video narration (after the team review)

Video work is paused pending Fabijan and Lovro's review of [REVIEW.md](REVIEW.md). Once approved, record ~300 words (~2:00) covering: simulation disclaimer, steady-stage drift (87/50/182 nm), bending-image animation, old two-lag mistake & fix, slow-lag bank + 40-world result (108 -> 6.3 nm; leave the 1.9 nm live re-visit number out, it assumes zero re-visit time), losses (uncalibrated 207 nm, +15 min 10/160 worse), the stress test (holds for physics changes, breaks when sensors lag after calibration, loses to re-visits that cost time), and limits. The existing video draft predates the stress test and says nothing about it.
