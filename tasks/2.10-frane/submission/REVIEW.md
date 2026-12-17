# Teammate review sheet · Task 2.10 (Simulate thermal drift in AFM)

**Status:** Everything here is **simulation only**. Code, frozen results, and the 2-page paper draft (`paper/main.pdf`) are ready for review. Video is paused until Fabijan and Lovro review this.

## What the task asks
Build a digital twin of thermal drift in a heated-stage AFM showing how temperature changes drive 3-axis (X, Y, Z) tip-sample drift and bend a timed raster scan, while keeping **constant heater power** distinct from a **true temperature hold**. No official scalar score is given.

## What we did
1. **Diagnosed the earlier failure** (`diagnose.py`, old 3-node simulator): our earlier two-lag estimator reached 0.287 nm on power hold B, but blew up on true temperature holds C1 (3.664 nm) and C2 (4.270 nm). We showed a second power run does not fix it (3.986 / 4.657 nm), because power-only training lets the fit learn a shortcut between heating speed and hidden temperatures; adding **one temperature run** cuts C1 / C2 error to **0.286 / 0.378 nm**.
2. **Built a 6-part heated-stage twin** (`twin.py`): heater, copper stage, Macor holder, silicon sample, aluminium head, steel 304 frame (slowest time constant 73 min), 25 W heating-only PI controller, cantilever bimetal bending (-15 nm/K), 4 noisy holder sensors (0.02 K), and a timed 512 s scan over a 3x3 pillar reference surface. All 7 physics checks pass (energy balance 4.3e-10, uniform-T drift 0, LSODA agreement 0.019 nm, stage hold within 0.017 K after 2 min).
3. **Tested drift correction without knowing instrument parameters** (`estimators.py`, `final.py`): a ridge-fitted **slow-lag bank** (4 smoothed sensors + 6 causal echoes from 10 s to 2 h of their mean) trained on 3 one-hour calibration runs, plus optional Gaussian fusion with 64 s feature re-visits. Code was hashed (`FREEZE.txt`) before generating 40 random simulated instruments (±30% parameters, random sensor positions/offsets/noise, room swings, extra unknown slow part in 24/40, sample re-mounted after calibration) and scored **once**.

## Main results (simulation only, 40 random instruments x 4 programmes = 160 cases per mode)
- **Steady stage still drifts (default twin, Run 1, 5 K/min to +15 K):** stage holds within 0.02 K, yet hidden parts move the sample **+87 / +50 / +182 nm (X / Y / Z)** in the first 10 min of the hold, shifting middle pillars up to 86 nm in X.
- **Early temperature holds (160 cases, 3D drift RMSE over 512 s scan, mean [95% CI]):**
  - No correction: **108** [96, 122] nm
  - Old two-lag (1 power run): **24.2** [17.2, 32.9] nm
  - **Ours, sensors only (slow-lag bank):** **6.3** [5.3, 7.5] nm (better in **160/160** vs none, **152/160** vs old two-lag; median 5.9% drift left)
  - **Ours, sensors + 64 s re-visits (live):** **1.9** [1.7, 2.2] nm (vs **29.5** nm for re-visits only live; better in **160/160**)
- **Exploratory (24 fresh worlds):** placing one sensor near the stage (S1 alone = 6.5 nm) beats three sensors elsewhere (14.9 nm) and nearly matches all four (5.2 nm).

## What failed (stated plainly)
- **Uncalibrated twin is worse than doing nothing:** a Kalman filter on the default twin gives **207 nm** (vs 108 nm uncorrected; calibrated Kalman gives 18 nm).
- **15 min into a hold:** little drift remains (15.1 nm). Sensors-only gives 1.7 nm, leaves 14.7% median, and **worsens 10 of 160 cases** vs no correction. A straight line between two end re-visits (**0.88 nm**) beats sensors-only in **144 of 160** cases.
- **Pre-registered claim H2 failed:** for our slow-lag bank, mixed calibration (V3) did not beat 3 power runs (P3) (-0.11 [-0.43, +0.21] nm, 79/81). The mixed-calibration lesson was specific to the old two-lag fit.
- **Pre-registered claim H6 failed:** tracking a feature before the scan and updating the bank hurt on average (+3.05 [-0.23, +7.75] nm, 100/60) because noise/mismatch blew up a few cases.
- **Power holds:** live re-visits alone (8.2 nm) beat sensors alone (13.8 nm); after the scan, re-visits alone (1.03 nm) beat sensors+re-visits (1.14 nm).

## Weakest points we know of
1. **100% synthetic — same model family:** both twin and test worlds are linear RC + linear expansion. Real AFMs have piezo creep, slipping contacts, hysteresis, humidity, tip wear, and feedback errors.
2. **Assumed numbers:** only thermal expansion coefficients come from handbooks; capacities, links, lengths, sensor noise (0.02 K), and cantilever bending (-15 nm/K) are round guesses.
3. **Heavy calibration cost:** needs three ~1 h tracked runs on the exact same instrument (another instrument's fit gives 66 nm error), starting from room equilibrium.
4. **Idealised re-visits:** assumed 0.3-0.5 nm noise and zero time cost; live sensor interpolation peeks up to 1 s ahead.

## Concrete questions for the reviewer (Fabijan / Lovro)
1. **Is the "no correction" and "old two-lag" baseline set fair?** "Constant rate before scan" (825 nm) is clearly unfair at hold start (it measures heating rate); we note this in text, or should we drop it from Table 1 so judges don't think we padded a strawman?
2. **Is a stronger obvious baseline missing?** For example, fitting a small state-space / ARX model directly from the 3 calibration runs (instead of fixed 10 s–7000 s lags), or a Kalman filter whose A-matrix is identified rather than fixed to the nominal twin?
3. **What would make a microscopy judge doubt this most?** Is the lack of any real AFM trace fatal unless framed strictly as a "physics twin + sensor-placement/calibration design study", or does the 207 nm uncalibrated-twin negative result make the framing honest enough?
4. **Should we highlight the exploratory S1 sensor-placement finding (6.5 nm vs 14.9 nm without S1) more prominently**, or keep it secondary since it ran after the freeze on 24 worlds?
5. **Is the 64 s zero-cost re-visit assumption believable to an AFM experimentalist**, or should we emphasise the sensors-only result (6.3 nm) as the main takeaway and treat re-visit fusion as an upper bound?
