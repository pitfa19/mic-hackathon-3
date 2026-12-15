# Dossier 3.2 Universal SEM Defect Hunt Agent (walled)

Status: walled. The hosted twin needs an operator key from an invite (`semtwin` client: HTTP 401, see
`sem-agents/BASELINE.md`). No score is claimed. Written by S3, 2026-12-15.

## The task in one paragraph

Nine tasks on four specimens (`soimems`, `photonic`, `asic`, `metalens`). Answers: stage X, Y in m (particle-find
2 µm, pad-crack 1.5 µm, track-crack 0.6 µm, track-short 0.6 µm, patch-etched 3 µm, gap-particle 0.45 µm), lengths
(particle-size 4%, patch-unetched side 3%) or an angle (cone-angle 10%). One answer per operator per task, 600
simulated s, 150 actions, score `1000·q·exp(−t/t_ref)·exp(−charge/dose_ref) − 50·touch_alarms − 100·(attempt−1)`.
autoFocus and autoStig are locked in scored runs. The defect must be centred, sharp and at least 15 px across.

## Start state to undo (from `starter/.../randomizer.py`)

Stage 350 to 425 µm from the origin at a random azimuth, stage rotation 20 to 340°, tilt 22 to 34°, scan rotation
±25 to 75°, WD 9 to 12 mm with focus off by 350 to 560 µm, beam shift 8 to 16 µm, stigmator ±0.045, mag 750 to 1450,
spot 5 to 7, HV 2.5 to 8.5 kV, ETD or BSE, and (sandbox) gun tilt / shift offsets.

## Method plan

1. **Deterministic alignment macro, no LLM in the loop** (m-S3-18 decomposition: planner never sees raw images):
   - gun tilt/shift: maximise mean brightness on a flat area by a 2-D pattern search;
   - tilt and stage rotation to 0, beam shift to 0;
   - focus: coarse WD sweep on a gradient-energy metric at low mag (focus is 350 to 560 µm off, so a log-spaced
     sweep first), then fine;
   - stigmation: image-autocorrelation ellipticity (m-S3-15, arXiv:2610.11414), because autoStig is locked;
   - scan rotation: two known stage moves, phase correlation, set scan rotation so the stage x axis is image x
     (m-S3-18 reports 1.28° mean error this way).
2. **Navigation to the area of interest from the layout**: each specimen is a fabricated chip with fixed geometry.
   Practice runs (1,200 s, restartable, 3 answers) are for mapping the layout: record a low-mag mosaic per specimen
   once, then register the live low-mag frame to the mosaic (phase correlation, rotation from step 1) to know where
   pads, tracks, electrodes and the lens are.
3. **Per-task analyst** (m-S3-17: the analyst dominates, not the navigator): template difference against the
   defect-free mosaic for cracks, shorts, particles and etched patches (the defect is what differs from the
   periodic layout); circle fit for particle size; edge fit (erf) for the unetched patch side; cone angle from the
   tilt-pair parallax of the pillar top and base.
4. **Budget control**: plan the action list before the scored run (150 actions, one reserved for the answer); every
   macro reports its action and charge cost; stop refining once the tolerance is met because time and dose cut the
   score exponentially.
5. **MCP**: the client ships `semtwin/mcp.py`. Claude can drive practice runs through it to explore, but the scored
   agent should be the deterministic pipeline above.

## Synthetic smoke test (to run without the key)

A numpy forward model of a comb/track chip: binary layout → rotate by stage + scan rotation → Gaussian blur
(defocus) with an elliptical kernel (astigmatism) → shift (beam shift) → Poisson noise; inject a crack (a 1 px gap
in a track) and a particle. Test that steps 1 and 3 recover rotation within 1°, focus to the blur minimum, stig
direction, and the defect position within 0.6 µm equivalent. The keyless standalone simulator at the site root
(63 inputs, specimens `soimems, photonic, asic, metalens`, no challenge defects) can test the alignment macro
headless through Playwright.

## What to do the moment the key arrives

1. `Client(URL, key).me()`, then one practice run per specimen to build the mosaics (step 2).
2. Run each practice task three times, tune only on practice.
3. Scored runs: one per operator per task, lowest-risk tasks first (particle-find 2 µm, patch-etched 3 µm).
