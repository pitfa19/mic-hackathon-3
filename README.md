# Graz MIC Hackathon 3

[Team split](TEAM.md) · [Fabijan](team/FABIJAN.md) · [Frane](team/FRANE.md) · [Lovro](team/LOVRO.md) · [Source guide](SOURCES.md) · [Original brief](shared/brief/problems.md)

![Team 10 done, 17 in progress, 11 reviewed, 11 open, 11 waiting. Fabijan 2 done, 1 in progress, 8 reviewed, 7 open, 2 waiting. Frane 0 done, 11 in progress, 1 reviewed, 4 open, 4 waiting. Lovro 8 done, 5 in progress, 2 reviewed, 0 open, 5 waiting](team/progress.svg)

**In progress** · Fabijan [1.24](tasks/1.24-fabijan/) · Frane [1.14](tasks/1.14-frane/), [2.10](tasks/2.10-frane/), [3.6](tasks/3.6-frane/), [3.13](tasks/3.13-frane/), [3.19](tasks/3.19-frane/), [1.13](tasks/1.13-frane/), [1.15](tasks/1.15-frane/), [2.7](tasks/2.7-frane/), [3.10](tasks/3.10-frane/), [3.12](tasks/3.12-frane/), [1.4](tasks/1.4-frane/) · Lovro [2.4](tasks/2.4-lovro/), [3.23](tasks/3.23-lovro/), [3.25](tasks/3.25-lovro/), [2.2](tasks/2.2-lovro/), [2.8](tasks/2.8-lovro/)

**Done** · Fabijan [1.20](tasks/1.20-fabijan/), [1.25](tasks/1.25-fabijan/) · Lovro [1.10](tasks/1.10-lovro/), [3.8](tasks/3.8-lovro/), [3.18](tasks/3.18-lovro/), [3.21](tasks/3.21-lovro/), [3.24](tasks/3.24-lovro/), [1.9](tasks/1.9-lovro/), [3.9](tasks/3.9-lovro/), [3.7](tasks/3.7-lovro/)

**60 assigned** · 2 on [safety hold](team/UNASSIGNED.md) · [Update progress](TEAM.md#update-progress)

Each segment is one task. Owners mark work in progress or done. Reviewed means an independent local check reached a result. Waiting includes blockers, deferrals and reservations.

The automated run and report sync are paused. Old “Work” and “In progress” labels describe the last export. The 1.7 data download was the sole exception at pause. Its completion is unconfirmed.

## Workspace

Open [tasks](tasks/) for code, results and research. Folders show the task ID and owner. The suffix `-held` marks the two safety holds. [Shared](shared/) contains cross-task dependencies, briefs and family baselines. [Archive](archive/) preserves previous coordination records and independent reviews.

Open a **task** for its goal, scoring rule, inputs, reproduction steps and next decision. Open **evidence** for the underlying code, comparisons and independent checks.

## Four results worth checking first

- **[3.8 · TEM focus and corrector](tasks/3.8-lovro/)**. The final solution scores 99.95 on the official evaluator over 110 seeds never used for tuning, with the corrector at 100 on all 60. Replay it independently before relying on it.
- **[3.13 · Reusable skills](tasks/3.13-frane/)**. Frane’s five skills passed 48 of 50 local checks. Compare with Lovro under equal time and seeds. Earlier autofocus stayed faster but lost a pass on extra seeds.
- **[1.20 · Atomic distances](tasks/1.20-fabijan/)**. U-Net reduced spacing error by 43% against equally refined Atomap on eight review geometries. Averaging across rows hid most of an isolated 7 pm shift. Use the local fit for that diagnostic.
- **[3.19 · SEM stopping](tasks/3.19-frane/)**. On 124 unused pairs of the same 12 regions the frozen rule missed its safety limit (18% wrong accepts, limit 5%), and a simple “slow at 5 kV” rule found afterwards does slightly better. New specimens are still untested.

See the [team view](TEAM.md) for workload and task ownership.

## How to read the results

Archived local checks reached a gain or a reproducible negative on **30 distinct tasks**. **17** had a gain at least once. **13** had a gain in their latest review. Later negative tests on [2.4](tasks/2.4-lovro/RESULTS.md), [2.5](tasks/2.5-fabijan/RESULTS.md), [2.10](tasks/2.10-frane/RESULTS.md) and [3.21](tasks/3.21-lovro/RESULTS.md) leave earlier gains intact.

**Replayed gain** applies to a specific local comparison. A newer score in the same row may still be preliminary. **Preliminary** covers developer results or indirect tests. **Negative** means a tested approach fell short. **Baseline** means the starting method only. **Blocked** and **held** identify missing prerequisites and restrictions. No row implies an official submission or permission to run.

**P0** is a strong handoff candidate, **P1** a plausible next test and **P2** a lower priority or blocked task. Effort estimates cover the next meaningful step.

[Data analysis & reconstruction](#track-1) · [Physics discovery](#track-2) · [Active experiment](#track-3)

<a id="track-1"></a>

## 1 · Data analysis & reconstruction (26)

| Task | Owner | State | Evidence history | Priority / effort | Best local evidence or blocker |
|---|---|---|---|---|---|
| [1.1 Aspirin diffraction indexing](tasks/1.1-fabijan/) | Fabijan | Paused | [Baseline](tasks/1.1-fabijan/RESULTS.md) | P2 · high | 663/664 frames had at least 20 candidate spots on the laptop. Indexing remains untested. |
| [1.2 Fill missing scan lines](tasks/1.2-fabijan/) | Fabijan | Paused | [Replayed gain](tasks/1.2-fabijan/RESULTS.md) | P0 · medium | 25% missing rows, 41.31 → 41.71 dB on 24 SICM frames. Texture fidelity fell. |
| [1.3 Predict microscopy patch choices](tasks/1.3-lovro/) | Lovro | Paused | [Replayed gain](tasks/1.3-lovro/RESULTS.md) | P0 · medium | Chronological GPT choices, 57/210 → 81/210 correct (27.1% → 38.6%). |
| [1.4 Molecular structure from AFM](tasks/1.4-frane/) | Frane | In progress | [Blocked](tasks/1.4-frane/RESULTS.md) | P2 · high | Nearest slice identified the right stack for 56/57 queries vs 50/57. Molecular accuracy unknown. |
| [1.5 Predict nanoscale light emission](tasks/1.5-fabijan/) | Fabijan | Paused | [Negative](tasks/1.5-fabijan/RESULTS.md) | P2 · high | Light emission, 400 confirmation pixels. Surface shape alone gave 71.82 counts of error versus 72.79 with HDF5 features and 82.18 with published timing. |
| [1.6 Align multiscale tomograms](tasks/1.6-fabijan/) | Fabijan | Paused | [Baseline](tasks/1.6-fabijan/RESULTS.md) | P2 · high | Only 33/150 medium planes in the historical projection test. No verified 3D result. |
| [1.7 Align X-ray and electron volumes](tasks/1.7-fabijan/) | Fabijan | Paused | [Preliminary](tasks/1.7-fabijan/RESULTS.md) | P1 · high | 2/3 planar slabs matched by both magnitude and displaced controls. No verified 3D registration. |
| [1.8 Rank segmentation quality](tasks/1.8-fabijan/) | Fabijan | Paused | [Replayed gain](tasks/1.8-fabijan/RESULTS.md) | P0 · medium | 73/169 → 83/169 correct on public lamella images. Unseen set unscored. |
| [1.9 TEM focus and diffraction](tasks/1.9-lovro/) | Lovro | Done | [Preliminary](tasks/1.9-lovro/RESULTS.md) | P1 · medium | 82.7 → 84.8 combined on 64 locally simulated cases. All 92 organizer cases remain unscored. On the held-out synthetic set s1 (160 cases) Lovro’s combined fitter scores 94.2 against 92.8 for the bias-corrected reference. |
| [1.10 Sample, instrument or beam?](tasks/1.10-lovro/) | Lovro | Done | [Replayed gain](tasks/1.10-lovro/RESULTS.md) | P0 · medium | 30 labelled series, 51.2 → 58.0 verified. Guard reached 65.9 in a preliminary comparison. Lovro’s thresholds score 90.7 (27/30) under leave-one-out, against 30/30 in sample. |
| [1.11 Lung basement membrane segmentation](tasks/1.11-frane/) | Frane | Reserved | [Held](tasks/1.11-frane/RESULTS.md) | P2 · high | Frane’s ensemble averaged 0.6782 Dice on nine TEM masks. External SBF-SEM check fell to 0.0422. |
| [1.12 Grade silicon AFM scans](tasks/1.12-fabijan/) | Fabijan | Deferred | [Blocked](tasks/1.12-fabijan/RESULTS.md) | P2 · high | Polymer proxy only. Gradient agreement fell from 0.809 to 0.757 with added noise and row offsets. |
| [1.13 Segment force spectroscopy maps](tasks/1.13-frane/) | Frane | In progress | [Preliminary](tasks/1.13-frane/RESULTS.md) | P1 · medium | Real maps with a known recipe (10 maps, 7 independent samples): ours names the right count on 7 maps (5 of 7 samples), the trivial rule Otsu on adhesion, always 2, on 9 (6 of 7). All 3 misses are block copolymers answered confident 1. A post-hoc not sure 1-2 rule (set after seeing one locked map) cut confident wrong answers on 144 new simulated maps from 25 to 11, but turned 20 of 20 correct one-material gradient maps into not sure. |
| [1.14 Reconstruct sparse force curves](tasks/1.14-frane/) | Frane | In progress | [Replayed gain](tasks/1.14-frane/RESULTS.md) | P0 · medium | The reduced sampling is done in software. With 200 to 1,000 calibration curves the final method needs 451 to 667 kB for 10,000 curves against 1,660 kB lossless, at 1.25 to 1.12% curve error on development rows (straight lines 5.70%). The headline 7.21% to 1.07% on 2,500 final curves scored once (15 of 150 points, adhesion 4.94% to 0.53%, peak a tie) uses 7,000 calibration curves and 2.29 MB, bigger than lossless. Neighbouring rows of one map, not independent cases. |
| [1.15 Detect first contact on force curves](tasks/1.15-frane/) | Frane | In progress | [Replayed gain](tasks/1.15-frane/RESULTS.md) | P1 · medium | Verified timing agreement within two samples rose from 55.50% to 59.82% on one scan. |
| [1.16 SPARE low-exposure SEM recovery](tasks/1.16-fabijan/) | Fabijan | Deferred | [Blocked](tasks/1.16-fabijan/RESULTS.md) | P2 · unknown | Four synthetic frames reached 28.20 dB and 0.9095 Dice overlap. No experimental score. |
| [1.17 Segment grains in oxide films](tasks/1.17-frane/) | Frane | Paused | [Negative](tasks/1.17-frane/RESULTS.md) | P2 · high | No stability wins across nine fields. Grain accuracy remains unknown. |
| [1.18 Check atomic measurements after denoising](tasks/1.18-fabijan/) | Fabijan | Paused | [Baseline](tasks/1.18-fabijan/RESULTS.md) | P2 · medium | Historical experimental F1 fell from 0.9436 to 0.9274 after smoothing across ten images. |
| [1.19 TileBac membrane image assessment](tasks/1.19-fabijan/) | Fabijan | Paused | [Baseline](tasks/1.19-fabijan/RESULTS.md) | P2 · unknown | Historical inner-region overlap 0.866 on 52 tiles. No discontinuity score. |
| [1.20 Measure interatomic distances in STEM](tasks/1.20-fabijan/) | Fabijan | Done | [Preliminary](tasks/1.20-fabijan/RESULTS.md) | P0 · medium | On ten simulated geometries, mean spacing error was 0.373 pm clean and 0.559 pm noisy, versus 0.571 and 0.750 pm for Atomap with the same fit. |
| [1.21 Compare agent designs for steel segmentation](tasks/1.21-fabijan/) | Fabijan | Paused | [Baseline](tasks/1.21-fabijan/RESULTS.md) | P2 · high | Public steel proxy, 144 training and 20 validation images. Mean overlap rose from 0.680 for smoothed Otsu to 0.760 for gradient boosting. |
| [1.22 Rank features across microscopy channels](tasks/1.22-frane/) | Frane | Paused | [Preliminary](tasks/1.22-frane/RESULTS.md) | P2 · high | Brass only, top-40 enrichment 1.294× → 1.376×. Polymer and wire are unevaluated. |
| [1.23 Estimate displacement and strain faster](tasks/1.23-frane/) | Frane | Paused | [Negative](tasks/1.23-frane/RESULTS.md) | P1 · high | TIFF, optical flow took 2.32 s vs 16.47 s for correlation, with higher image error of 19.17 vs 15.00. |
| [1.24 Track MoS₂ defects across voltages](tasks/1.24-fabijan/) | Fabijan | In progress | [Preliminary](tasks/1.24-fabijan/RESULTS.md) | P1 · high | Assignment gave the lowest repeat error on 45 shared trace pairs at 0.09021 nA, versus 0.10058 for discovery and 0.10302 for tracking. |
| [1.25 Locate defects from sparse STEM samples](tasks/1.25-fabijan/) | Fabijan | Done | [Negative](tasks/1.25-fabijan/RESULTS.md) | P1 · high | At 25% sampling, direct detection scored 0.8710 F1 versus 0.8719 for mask-aware reconstruction. No clear accuracy or speed gain. |
| [1.26 Viral attachment](tasks/1.26-held/) | Unassigned | Safety hold | [Held](tasks/1.26-held/RESULTS.md) | P2 · unknown | Safety hold. No score. |

<a id="track-2"></a>

## 2 · Physics discovery (11)

| Task | Owner | State | Evidence history | Priority / effort | Best local evidence or blocker |
|---|---|---|---|---|---|
| [2.1 Ferroelectric domain motion](tasks/2.1-fabijan/) | Fabijan | Paused | [Negative](tasks/2.1-fabijan/RESULTS.md) | P1 · medium | Copying the previous frame led at 5.334% error vs 5.503% for warping across three movies. |
| [2.2 Graphene interaction model](tasks/2.2-lovro/) | Lovro | In progress | [Negative](tasks/2.2-lovro/RESULTS.md) | P2 · high | Species-aware prediction lost to no motion, 3.015 vs 2.853 pixels median frame error. |
| [2.3 Match graphene cascades](tasks/2.3-fabijan/) | Fabijan | Paused | [Replayed gain](tasks/2.3-fabijan/RESULTS.md) | P0 · medium | Weighted near hits rose from 110/120 to 114/120 on 60 public cases. Hard exact hits fell 15 → 13. |
| [2.4 Recover microscope column geometry](tasks/2.4-lovro/) | Lovro | In progress | [Replayed gain](tasks/2.4-lovro/RESULTS.md) | P1 · high | Retained four-shot ridge 0.40957 → 0.43117, winning on nine of ten public columns. |
| [2.5 Fast TEM image simulation](tasks/2.5-fabijan/) | Fabijan | Paused | [Replayed gain](tasks/2.5-fabijan/RESULTS.md) | P0 · high | Full-frame control 0.33875 vs frozen taper 0.33862 and coarse 0 on 17 local specimens. Film only. |
| [2.6 Learn symmetry-aware image features](tasks/2.6-fabijan/) | Fabijan | Paused | [Negative](tasks/2.6-fabijan/RESULTS.md) | P1 · medium | Hybrid missed 1/2,400 in ordinary folds but 409/1,800 under shift. Radial missed 170 under shift. |
| [2.7 Simulate AFM scanning](tasks/2.7-frane/) | Frane | In progress | [Preliminary](tasks/2.7-frane/RESULTS.md) | P1 · medium | Simulation only: a contact- and tapping-mode AFM twin with a Python API, an offline page with a live force needle and 25 written checks and predictions: 20 of 25 met, 5 missed (T4, C6, A3, A5, A6). It was 19 of 25 at first; the energy check passed only after a later fix of the simulator, limits unchanged. Two tests of diagnosing a bad scan from its images both failed. |
| [2.8 Recover crystals from STEM](tasks/2.8-lovro/) | Lovro | In progress | [Baseline](tasks/2.8-lovro/RESULTS.md) | P2 · high | Formula-grouped training split, 620 held-out rows. Mean lattice length error fell from 0.438 to 0.373 Å. Tight matches fell from 190 to 94. |
| [2.9 Laser pulse heating in TEM](tasks/2.9-frane/) | Frane | Paused | [Preliminary](tasks/2.9-frane/RESULTS.md) | P1 · medium | Frane’s model predicts MoSe₂ medians of 605 K at 10 ms and 536 K at 300 µs, both at 9.2 mW. |
| [2.10 Simulate thermal drift in AFM](tasks/2.10-frane/) | Frane | In progress | [Replayed gain](tasks/2.10-frane/RESULTS.md) | P0 · medium | Simulation only: in Run 1 the stage is steady yet drift continues 87 / 50 / 182 nm (X / Y / Z) in the first 10 min of the hold. Across 40 random simulated instruments (160 early temperature holds), our slow-lag sensor bank cuts 3D drift error from 108 to 6.3 nm (old two-lag: 24.2 nm). |
| [2.11 Single-bond kinetics](tasks/2.11-held/) | Unassigned | Safety hold | [Held](tasks/2.11-held/RESULTS.md) | P2 · unknown | Safety hold. No active work or eligible result. |

<a id="track-3"></a>

## 3 · Active experiment (25)

| Task | Owner | State | Evidence history | Priority / effort | Best local evidence or blocker |
|---|---|---|---|---|---|
| [3.1 Tune AC-mode AFM imaging](tasks/3.1-lovro/) | Lovro | Deferred | [Blocked](tasks/3.1-lovro/RESULTS.md) | P2 · high | Synthetic tracking error fell from 0.1545 to 0.0344 on 16 lines. No hosted result. |
| [3.2 Find defects in a simulated SEM](tasks/3.2-lovro/) | Lovro | Slack parked | [Blocked](tasks/3.2-lovro/RESULTS.md) | P2 · high | No practice or scored result yet. Access works since 17 Dec, 10:50. |
| [3.3 Measure features in a simulated SEM](tasks/3.3-lovro/) | Lovro | Slack parked | [Blocked](tasks/3.3-lovro/RESULTS.md) | P2 · high | 16 measurement prompts documented. No simulator result yet. Access works since 17 Dec, 10:50. |
| [3.4 RAINBOT color calibration](tasks/3.4-lovro/) | Lovro | Deferred | [Blocked](tasks/3.4-lovro/RESULTS.md) | P2 · medium | Synthetic color error fell from 5.362 to 0.645. No qualification result. |
| [3.5 Map tip and surface interaction energy](tasks/3.5-frane/) | Frane | Paused | [Baseline](tasks/3.5-frane/RESULTS.md) | P2 · high | Cleaned CoPc scan. Near-surface spacing reduced interpolation error from 0.03365 to 0.01284 Hz. On three shifted grids it reduced error by factors of 2.67 to 3.43. |
| [3.6 Estimate nanotube diameter distributions](tasks/3.6-frane/) | Frane | In progress | [Replayed gain](tasks/3.6-frane/RESULTS.md) | P0 · medium | Simulation only: 0.152 against 0.430 nm for the log-only rule on 25 public-replay specimens (not blind; without S15 and S24, opened earlier: 0.158 against 0.391), 19 better, 6 worse; 0.172 against 0.502 on 27 recipes. Version 2 (post hoc; safer if the 0.85 rule is in doubt): 0.169 and 0.193. Depends on the 0.85 rule; images alone: 0.551 (27 recipes). |
| [3.7 Calibrate a simulated TEM instrument](tasks/3.7-lovro/) | Lovro | Done | [Blocked](tasks/3.7-lovro/RESULTS.md) | P2 · high | Synthetic instruments only, starter 8.76 → 23.98 out of 100 on five cases. |
| [3.8 Automate TEM focus and probe correction](tasks/3.8-lovro/) | Lovro | Done | [Replayed gain](tasks/3.8-lovro/RESULTS.md) | P0 · high | Fresh organizer simulation on the mini, 40 episodes. Equal-task mean 99.933 versus 46.867 for the baseline. |
| [3.9 Audit TEM-view physics](tasks/3.9-lovro/) | Lovro | Done | [Negative](tasks/3.9-lovro/RESULTS.md) | P1 · medium | No defocus discrepancy in 12 comparisons. Global intensity cancellation reproduced separately. SrTiO3 HAADF is frozen in both global level and within-image contrast from 2 to 80 nm. |
| [3.10 Detect probe wear during scanning](tasks/3.10-frane/) | Frane | In progress | [Preliminary](tasks/3.10-frane/RESULTS.md) | P1 · high | Simulated damage only. Scored once on the 50 public validation scans: 35 of 40 caught (organisers' baseline 16), mean delay 74.5 lines (baseline 283.2), median 3; 1 of 10 clean scans alarmed. |
| [3.11 Find nanoparticles and align a zone axis](tasks/3.11-lovro/) | Lovro | Paused | [Preliminary](tasks/3.11-lovro/RESULTS.md) | P2 · high | Nonzero practice scores on MgO small cubes: 0.890, 0.622 and 0.536 with nano-beam zone-axis alignment. Other specimens still score zero. Earlier review: all 32 practice cases scored zero. |
| [3.12 Screenshot-only microscope control](tasks/3.12-frane/) | Frane | In progress | [Replayed gain](tasks/3.12-frane/RESULTS.md) | P1 · high | Level 1 replay 0.1735 single click vs 0.1367 fixed repeat |
| [3.13 Reusable microscopy skills](tasks/3.13-frane/) | Frane | In progress | [Replayed gain](tasks/3.13-frane/RESULTS.md) | P0 · medium | Simulator only. Submitted skills 0.942, 25 of 25 runs on seeds 701–705, counting 14 of 14 on 701–714, organisers’ scorer. Three of five skills are the factory’s alone; an outside AI agent changed find_particles and rewrote raster_count. |
| [3.14 Novelty or imaging artifact](tasks/3.14-lovro/) | Lovro | Deferred | [Blocked](tasks/3.14-lovro/RESULTS.md) | P2 · high | Synthetic novelty recall 1.000 at full strength, 0.003 at half strength. Physical labels missing. |
| [3.15 Faster WaveMode imaging](tasks/3.15-frane/) | Frane | Deferred | [Blocked](tasks/3.15-frane/RESULTS.md) | P2 · high | Synthetic speed 1 to 8 increased tracking error from 0.0355 to 0.3272 in arbitrary units. |
| [3.16 Locate the AFM tip](tasks/3.16-frane/) | Frane | Deferred | [Blocked](tasks/3.16-frane/RESULTS.md) | P2 · high | Synthetic grid search averaged 0.409 model units over 100 trials with 36 contacts each. |
| [3.17 Navigate vertical AFM surfaces](tasks/3.17-frane/) | Frane | Deferred | [Blocked](tasks/3.17-frane/RESULTS.md) | P2 · high | Synthetic wall with 300 points and 583 triangles yielded 0.00125 model-unit wall error. |
| [3.18 AtomFab fabrication policy](tasks/3.18-lovro/) | Lovro | Done | [Preliminary](tasks/3.18-lovro/RESULTS.md) | P0 · medium | Lovro’s fenced hexagon 176/200 vs graph planner 166/200 and greedy 136/200 on paired simulations |
| [3.19 When to stop SEM imaging](tasks/3.19-frane/) | Frane | In progress | [Preliminary](tasks/3.19-frane/RESULTS.md) | P0 · medium | On 124 unused BSE pairs of the same 12 regions: frozen rule cuts error from 5.12 to 3.32 pp at 75% answered (cost 5.11 vs 12.26 M us for always slow; beats random p=0.037; reviewer-reported within-state p=0.237, not reproduced), but 17 of 93 accepted answers (18%) are wrong, FAILING our 5% safety limit (12/17 at 5 kV). A post-hoc baseline, slow at 5 kV and quick otherwise, scores 3.18 pp at 100% answered for 4.90 M us (24/124 wrong): the rule's edge is only that it abstains. |
| [3.20 Reliable holographic phase measurements](tasks/3.20-fabijan/) | Fabijan | Paused | [Negative](tasks/3.20-fabijan/RESULTS.md) | P2 · high | Real repeat measurements. Aligning each frame reduced phase disagreement from 0.12314 to 0.01863 rad. The extra fringe correction tied. |
| [3.21 TwinLitho dose optimization](tasks/3.21-lovro/) | Lovro | Done | [Replayed gain](tasks/3.21-lovro/RESULTS.md) | P0 · medium | Nominal overlap 0.3198 to 0.9922 on 12 layouts in replay. Lovro reports 0.993 on his branch. |
| [3.22 Browser-based virtual TEM agent](tasks/3.22-fabijan/) | Fabijan | Paused | [Preliminary](tasks/3.22-fabijan/RESULTS.md) | P1 · medium | Mini recorded 9/10 automated successes, including 9/9 revised starts in one UCF scenario |
| [3.23 SEM all-in-focus surfaces and 3D models](tasks/3.23-lovro/) | Lovro | In progress | [Replayed gain](tasks/3.23-lovro/RESULTS.md) | P1 · high | S2 seed 3 replay 0.00691 to 0.01322. Lovro reports 0.435 and 0.518 on tin over five seeds. |
| [3.24 SEM resolution, sampling and dose](tasks/3.24-lovro/) | Lovro | Done | [Replayed gain](tasks/3.24-lovro/RESULTS.md) | P0 · low | Lovro reports 36/36 passes at 0.933. Independent replay of an earlier policy scored 0.777 on 30/30. |
| [3.25 SEM autofocus and astigmatism](tasks/3.25-lovro/) | Lovro | In progress | [Preliminary](tasks/3.25-lovro/RESULTS.md) | P1 · high | Whole-frame selection 144/512 vs 138 matched stops, with worse distance. Pretrained 503/512 in sample. |

Update one [task record](tasks/1.2-fabijan/task.json) and run `python3 tools/board.py`. See [editing and checks](TEAM.md#editing-and-checks).

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
