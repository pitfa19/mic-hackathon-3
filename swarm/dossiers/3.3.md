# Dossier 3.3 Universal SEM Metrology Agent (walled)

Status: walled. Same hosted twin and client as 3.2; access by invitation by email during the hackathon
(`sem-agents/BASELINE.md`). No score is claimed. Written by S3, 2026-12-15.

## The task in one paragraph

16 measurements on `soimems`, `asic`, `metalens`, `photonic` (`sem-agents/starter/3.3_.../Metrology_Starter/tasks.json`).
Tolerances 1% to 4%: MEMS pitch 1%, finger width 2%, gap 3%, tilt height 3%; ASIC pad 1.5%, M1/M2 4%, M3 2.5%,
M4 2%; metalens diameter 1%, period 1.5%, pillar top diameter 3%; grating pitch 1%, duty 3%, spiral pitch 2%,
cladding ratio 4%. One answer per operator per task, 600 simulated s, 180 actions. Out-of-tolerance answers earn 0.
Same misaligned, tilted, rotated start as 3.2.

## Method plan

1. **Shared alignment macro** from dossier 3.2 (gun, tilt/rotation zero, focus, autocorrelation stigmation,
   scan rotation from stage-move phase correlation). Without it, 1% tolerances are unreachable.
2. **Pixel-size calibration you can trust**: the SEM pixel size from mag carries a calibration error. Calibrate it
   once per session against a stage move of known length (two frames, phase correlation; average x and y). The
   relevant error budget: 1% at a 10 µm pitch is 100 nm.
3. **Measurements by periodic and edge models, not by thresholds**:
   - pitches and periods (MEMS pitch, lens period, grating pitch, spiral pitch): FFT peak of a long profile along
     the principal axis with sub-bin refinement (parabolic or Jacobsen), over many periods so the error falls as
     1/N;
   - widths and gaps (finger, M1 to M4, gap): fit two erf edges to the averaged profile across the line, width =
     distance between edge centres; check bias on the synthetic model below (SE edge blooming shifts thresholds);
   - circles (pad side, lens outer diameter, pillar top): edge points + least-squares fit (square or circle);
   - heights (tilt-height, cladding ratio): two tilts, height = parallax shift / (2 sin(Δθ/2)) or a single tilt with
     the projection correction the brief asks for.
4. **Accuracy vs time**: score counts microscope time and stage contact alarms. Measure at the lowest mag where the
   edge spans ≥ 5 px. Stage moves are the risky actions (contact alarms), so use beam shift for fine positioning.
5. **Validation before the scored run**: in practice mode, repeat each measurement on 3 random starts and keep the
   spread under a third of the tolerance (per-specimen CV, as `sem-agents/BASELINE.md` recommends).

## Synthetic smoke test (to run without the key)

Numpy chip model: comb fingers / tracks / pillar lattice with known widths and pitch, SE-like edge bright rims,
Gaussian probe blur, rotation and noise. Check that the pipeline returns the pitch within 0.3% and widths within 1%
at the noise level of a 1 µs dwell, and that the erf-fit width is unbiased where a 50% threshold is not.

## Reuse

Steps 1 and 2 are the same code as 3.2. Take 3.3 only as an add-on to 3.2, and only if the invite comes early.
