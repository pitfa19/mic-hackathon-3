# Graz MIC Hackathon 3

[Team split](TEAM.md) · [Fabijan](team/FABIJAN.md) · [Frane](team/FRANE.md) · [Lovro](team/LOVRO.md) · [Source guide](SOURCES.md) · [Original brief](shared/brief/problems.md)

![Team 32 done, 10 in progress, 5 reviewed, 6 open, 9 waiting. Fabijan 21 done, 0 in progress, 0 reviewed, 1 open, 0 waiting. Frane 0 done, 10 in progress, 2 reviewed, 4 open, 4 waiting. Lovro 11 done, 0 in progress, 3 reviewed, 1 open, 5 waiting](team/progress.svg)

**In progress** · Frane [1.14](tasks/1.14-frane/), [2.10](tasks/2.10-frane/), [3.6](tasks/3.6-frane/), [3.13](tasks/3.13-frane/), [3.19](tasks/3.19-frane/), [1.13](tasks/1.13-frane/), [1.15](tasks/1.15-frane/), [3.10](tasks/3.10-frane/), [3.12](tasks/3.12-frane/), [1.4](tasks/1.4-frane/)

**Done** · Fabijan [1.2](tasks/1.2-fabijan/), [1.8](tasks/1.8-fabijan/), [1.20](tasks/1.20-fabijan/), [2.3](tasks/2.3-fabijan/), [2.5](tasks/2.5-fabijan/), [1.7](tasks/1.7-fabijan/), [1.24](tasks/1.24-fabijan/), [1.25](tasks/1.25-fabijan/), [2.1](tasks/2.1-fabijan/), [2.6](tasks/2.6-fabijan/), [3.22](tasks/3.22-fabijan/), [1.1](tasks/1.1-fabijan/), [1.5](tasks/1.5-fabijan/), [1.6](tasks/1.6-fabijan/), [1.12](tasks/1.12-fabijan/), [1.18](tasks/1.18-fabijan/), [1.19](tasks/1.19-fabijan/), [1.21](tasks/1.21-fabijan/), [1.26](tasks/1.26-fabijan/), [2.11](tasks/2.11-fabijan/), [3.20](tasks/3.20-fabijan/) · Lovro [1.10](tasks/1.10-lovro/), [3.8](tasks/3.8-lovro/), [3.18](tasks/3.18-lovro/), [3.21](tasks/3.21-lovro/), [3.24](tasks/3.24-lovro/), [1.9](tasks/1.9-lovro/), [3.9](tasks/3.9-lovro/), [3.23](tasks/3.23-lovro/), [2.2](tasks/2.2-lovro/), [2.8](tasks/2.8-lovro/), [3.7](tasks/3.7-lovro/)

**62 assigned** · [0 unassigned](team/UNASSIGNED.md) · [Update progress](TEAM.md#update-progress)

Each segment is one task. Owners mark work in progress or done. Reviewed means an independent local check reached a result. Waiting includes blockers, deferrals and reservations.

The archived swarm export records the earlier pause. Current task pages carry the latest owner decisions and links to approved restart briefs.

## Workspace

Open [tasks](tasks/) for code, results and research. Folders show the task ID and owner. [Shared](shared/) contains cross-task dependencies, briefs and family baselines. [Archive](archive/) preserves previous coordination records and independent reviews.

Open a **task** for its goal, scoring rule, inputs, reproduction steps and next decision. Open **evidence** for the underlying code, comparisons and independent checks.

## Four results worth checking first

- **[3.8 · TEM focus and corrector](tasks/3.8-lovro/)**. The final solution scores 99.95 on the official evaluator over 110 seeds never used for tuning, with the corrector at 100 on all 60. Replay it independently before relying on it.
- **[3.13 · Reusable skills](tasks/3.13-frane/)**. Frane’s five skills passed 48 of 50 local checks. Compare with Lovro under equal time and seeds. Earlier autofocus stayed faster but lost a pass on extra seeds.
- **[1.20 · Atomic distances](tasks/1.20-fabijan/)**. U-Net reduced spacing error by 43% against equally refined Atomap on eight review geometries. Averaging across rows hid most of an isolated 7 pm shift. Use the local fit for that diagnostic.
- **[3.19 · SEM stopping](tasks/3.19-frane/)**. Frane’s rule accepted 10 of 12 regions with no wrong accepts. The rule was chosen after seeing errors. Test the frozen policy on new specimens.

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
| [1.1 Aspirin diffraction indexing](tasks/1.1-fabijan/) | Fabijan | Done | [Preliminary](tasks/1.1-fabijan/RESULTS.md) | P2 · high | Karla indexed 507 of 664 real frames and merged 275 into 1,329 unique reflections. A blind solution recovered all 13 non-hydrogen atoms. Frozen models matched the reference at 0.10 to 0.13 Å RMS after comparing axis settings. |
| [1.2 Fill missing scan lines](tasks/1.2-fabijan/) | Fabijan | Done | [Replayed gain](tasks/1.2-fabijan/RESULTS.md) | P0 · medium | On two held-out sequences (103 frames), adaptive scanning beat the best of four fixed schedules in 55 of 56 comparisons using current-frame reconstruction, with a mean gain of 1.7 dB. All measured pixels were preserved. |
| [1.3 Predict microscopy patch choices](tasks/1.3-lovro/) | Lovro | Paused | [Replayed gain](tasks/1.3-lovro/RESULTS.md) | P0 · medium | Chronological GPT choices, 57/210 → 81/210 correct (27.1% → 38.6%). |
| [1.4 Molecular structure from AFM](tasks/1.4-frane/) | Frane | In progress | [Baseline](tasks/1.4-frane/RESULTS.md) | P2 · high | Nearest slice identified the right stack for 56/57 queries vs 50/57. Molecular accuracy unknown. |
| [1.5 Predict nanoscale light emission](tasks/1.5-fabijan/) | Fabijan | Done | [Preliminary](tasks/1.5-fabijan/RESULTS.md) | P2 · high | On one organizer field the pooled held-out brightness RMSE was 99.79 optical counts for fixed height, 76.38 for registered height alone and 70.85 for the channel-selected procedure. On 264 additional pixels outside the crop, height alone scored 78.1 counts versus 121.2 for a constant. |
| [1.6 Align multiscale tomograms](tasks/1.6-fabijan/) | Fabijan | Done | [Preliminary](tasks/1.6-fabijan/RESULTS.md) | P2 · high | Regional correlations on the same valid image regions support 12 frozen high-to-medium placements and the measured 28.4% of TS008. TS006 remains unresolved. The point-landmark test verified no absolute placements. |
| [1.7 Align X-ray and electron volumes](tasks/1.7-fabijan/) | Fabijan | Done | [Negative](tasks/1.7-fabijan/RESULTS.md) | P1 · high | All 50 distinct electron volumes were attempted on Karla. Every placement remains unresolved. The 51 archive entries retain both Position 023 aliases, whose physical slab remains unknown. |
| [1.8 Rank segmentation quality](tasks/1.8-fabijan/) | Fabijan | Done | [Replayed gain](tasks/1.8-fabijan/RESULTS.md) | P0 · medium | Karla ranked 1,252 masks across 236 cases. On the reserved subset the learned ranker reduced mean Dice loss from 0.0958 to 0.0047 across two cryoET volumes, increased loss from 0 to 0.0493 on one placenta volume, and selected 42 of 44 proofread SEM masks versus 7 of 44 for the baseline. |
| [1.9 TEM focus and diffraction](tasks/1.9-lovro/) | Lovro | Done | [Preliminary](tasks/1.9-lovro/RESULTS.md) | P1 · medium | 82.7 → 84.8 combined on 64 locally simulated cases. All 92 organizer cases remain unscored. On the held-out synthetic set s1 (160 cases) Lovro’s combined fitter scores 94.2 against 92.8 for the bias-corrected reference. |
| [1.10 Sample, instrument or beam?](tasks/1.10-lovro/) | Lovro | Done | [Replayed gain](tasks/1.10-lovro/RESULTS.md) | P0 · medium | 30 labelled series, 51.2 → 58.0 verified. Guard reached 65.9 in a preliminary comparison. Lovro’s thresholds score 90.7 (27/30) under leave-one-out, against 30/30 in sample. |
| [1.11 Lung basement membrane segmentation](tasks/1.11-frane/) | Frane | Reserved | [Held](tasks/1.11-frane/RESULTS.md) | P2 · high | Frane’s ensemble averaged 0.6782 Dice on nine TEM masks. External SBF-SEM check fell to 0.0422. |
| [1.12 Grade silicon AFM scans](tasks/1.12-fabijan/) | Fabijan | Done | [Preliminary](tasks/1.12-fabijan/RESULTS.md) | P2 · high | Across 40 silicon scans, the candidate assigned lower quality to every one of 280 blur-then-noise alterations and preserved all 480 prior ordering checks. The fixed scorer incorrectly rewarded 276 alterations. All 35 same-location repeat pairs aligned. |
| [1.13 Segment force spectroscopy maps](tasks/1.13-frane/) | Frane | In progress | [Negative](tasks/1.13-frane/RESULTS.md) | P1 · medium | Four clusters, silhouette 0.577 and direction ARI 0.397. Rank scaling reduced both to 0.214 and 0.164. |
| [1.14 Reconstruct sparse force curves](tasks/1.14-frane/) | Frane | In progress | [Replayed gain](tasks/1.14-frane/RESULTS.md) | P0 · medium | Verified at 38 points, median error 2.678% → 2.613%. With extra calibration, 0.64% preliminary. |
| [1.15 Detect first contact on force curves](tasks/1.15-frane/) | Frane | In progress | [Replayed gain](tasks/1.15-frane/RESULTS.md) | P1 · medium | Verified timing agreement within two samples rose from 55.50% to 59.82% on one scan. |
| [1.16 SPARE low-exposure SEM recovery](tasks/1.16-fabijan/) | Fabijan | Paused | [Preliminary](tasks/1.16-fabijan/RESULTS.md) | P2 · unknown | Team anpit scored 95.41/100 on Pattern 1 with one 500 V frame (team record: submission 25). At the 17 December audit the public board listed anpit eighth. No anpit row appeared on the Pattern 2 board. |
| [1.17 Segment grains in oxide films](tasks/1.17-frane/) | Frane | Paused | [Negative](tasks/1.17-frane/RESULTS.md) | P2 · high | No stability wins across nine fields. Grain accuracy remains unknown. |
| [1.18 Check atomic measurements after denoising](tasks/1.18-fabijan/) | Fabijan | Done | [Preliminary](tasks/1.18-fabijan/RESULTS.md) | P2 · medium | At about 25% acceptance, raw/Gaussian agreement reduced failures from 82 to 2 on 4,596 new synthetic variants and from 12 to 11 on 24 accepted corrected Wei views. Full-coverage Gaussian F1 on Wei was 0.5828. |
| [1.19 TileBac membrane image assessment](tasks/1.19-fabijan/) | Fabijan | Done | [Preliminary](tasks/1.19-fabijan/RESULTS.md) | P2 · unknown | Both membranes were assessed on 342 annotated quadrants across 19 stitched fields. No reviewed site showed two distinguishable membrane ends. Biological gap counts, missing lengths and whole-membrane continuity remain undetermined. |
| [1.20 Measure interatomic distances in STEM](tasks/1.20-fabijan/) | Fabijan | Done | [Preliminary](tasks/1.20-fabijan/RESULTS.md) | P0 · medium | On 800 exposed organizer beta frames, mean outer-Se error toward In on clean and high-noise images was +9.151 and +5.114 pm for Atomap, +0.663 and +0.870 pm for refined Atomap, and −0.170 and +0.047 pm for equally refined U-Net. Both U-Net intervals included zero. |
| [1.21 Compare agent designs for steel segmentation](tasks/1.21-fabijan/) | Fabijan | Done | [Preliminary](tasks/1.21-fabijan/RESULTS.md) | P2 · high | On the 20-field validation proxy, the selected B2 model raised mean overlap from 0.7509 to 0.7927 and reduced phase-fraction error from 4.884 to 3.690 percentage points. Error fell from 5.564 to 4.060 points on seven exposed public fields. |
| [1.22 Rank features across microscopy channels](tasks/1.22-frane/) | Frane | Paused | [Preliminary](tasks/1.22-frane/RESULTS.md) | P2 · high | Brass only, top-40 enrichment 1.294× → 1.376×. Polymer and wire are unevaluated. |
| [1.23 Estimate displacement and strain faster](tasks/1.23-frane/) | Frane | Paused | [Negative](tasks/1.23-frane/RESULTS.md) | P1 · high | TIFF, optical flow took 2.32 s vs 16.47 s for correlation, with higher image error of 19.17 vs 15.00. |
| [1.24 Track MoS₂ defects across voltages](tasks/1.24-fabijan/) | Fabijan | Done | [Preliminary](tasks/1.24-fabijan/RESULTS.md) | P1 · high | All 328 organizer scans were recovered and decoded. Both repeats support 107 of 246 site–bias–sweep measurements. The independent pixel sampler reproduced all 214 released readings. |
| [1.25 Locate defects from sparse STEM samples](tasks/1.25-fabijan/) | Fabijan | Done | [Preliminary](tasks/1.25-fabijan/RESULTS.md) | P1 · high | 35% was the first tested sampling fraction where direct U-Net detection cleared the reliability criterion. F1 was 0.9289 (95% interval 0.9226 to 0.9351), versus 0.9264 after reconstruction (0.9192 to 0.9335). |
| [1.26 Viral attachment](tasks/1.26-fabijan/) | Fabijan | Done | [Preliminary](tasks/1.26-fabijan/RESULTS.md) | P2 · low | All three published score changes retain their sign at printed precision. Two independent implementations passed Hillclimb verification on all three rows in both runs. |

<a id="track-2"></a>

## 2 · Physics discovery (11)

| Task | Owner | State | Evidence history | Priority / effort | Best local evidence or blocker |
|---|---|---|---|---|---|
| [2.1 Ferroelectric domain motion](tasks/2.1-fabijan/) | Fabijan | Done | [Negative](tasks/2.1-fabijan/RESULTS.md) | P1 · medium | Signed displacement measured on 125 of 197 adjacent pairs across all 200 native frames. Prediction error was 30.58 nm versus 31.98 nm for persistence and 32.91 nm for simple warp. |
| [2.2 Graphene interaction model](tasks/2.2-lovro/) | Lovro | Done | [Negative](tasks/2.2-lovro/RESULTS.md) | P2 · high | Species-aware prediction lost to no motion, 3.015 vs 2.853 pixels median frame error. |
| [2.3 Match graphene cascades](tasks/2.3-fabijan/) | Fabijan | Done | [Replayed gain](tasks/2.3-fabijan/RESULTS.md) | P0 · medium | Replacement public development set, all 60 cases previously exposed. Exact parameter triples: full matcher 60/60, fixed matcher 56/60, nearest template 43/60. Full and fixed tied at 120/120 weighted near hits. Blind predictions cover 240 cases and remain unscored. |
| [2.4 Recover microscope column geometry](tasks/2.4-lovro/) | Lovro | Paused | [Replayed gain](tasks/2.4-lovro/RESULTS.md) | P1 · high | Retained four-shot ridge 0.40957 → 0.43117, winning on nine of ten public columns. |
| [2.5 Fast TEM image simulation](tasks/2.5-fabijan/) | Fabijan | Done | [Replayed gain](tasks/2.5-fabijan/RESULTS.md) | P0 · high | Frozen generator scored 0.39803 on 170 released frames across 17 specimens, gaining 0.06722 over the fixed full-frame baseline with one reserved realization per specimen. On fresh organizer CLI simulations the generator scored 0.3847 versus 0.3426. Both evaluations were private. |
| [2.6 Learn symmetry-aware image features](tasks/2.6-fabijan/) | Fabijan | Done | [Preliminary](tasks/2.6-fabijan/RESULTS.md) | P1 · medium | On fresh seeds, temperature transfer under changed diagonal interactions produced 17 errors in 64 cases for the learned method versus 40 for the fixed baseline. The baseline had fewer errors on the nearest-neighbor fine grid (70 versus 85 of 136) and more correct joint temperature and interaction-sign predictions (79 versus 66 of 96). |
| [2.7 Simulate AFM scanning](tasks/2.7-frane/) | Frane | Paused | [Negative](tasks/2.7-frane/RESULTS.md) | P1 · medium | 0/30 paired simulations passed both criteria. Correcting force worsened height error on 29 pairs. |
| [2.8 Recover crystals from STEM](tasks/2.8-lovro/) | Lovro | Done | [Baseline](tasks/2.8-lovro/RESULTS.md) | P2 · high | Formula-grouped training split, 620 held-out rows. Mean lattice length error fell from 0.438 to 0.373 Å. Tight matches fell from 190 to 94. On Lovro's formula-grouped dev split (638 rows), the learned ranker got 172 tight matches (27.0%) against 155 for formula fusion, +17 with a paired interval of [1, 33]. |
| [2.9 Laser pulse heating in TEM](tasks/2.9-frane/) | Frane | Paused | [Preliminary](tasks/2.9-frane/RESULTS.md) | P1 · medium | Frane’s model predicts MoSe₂ medians of 605 K at 10 ms and 536 K at 300 µs, both at 9.2 mW. |
| [2.10 Simulate thermal drift in AFM](tasks/2.10-frane/) | Frane | In progress | [Replayed gain](tasks/2.10-frane/RESULTS.md) | P0 · medium | Two-lag estimator cut synthetic rescan error from 1.399 to 0.287 nm on power programme B. |
| [2.11 Single-bond kinetics](tasks/2.11-fabijan/) | Fabijan | Done | [Preliminary](tasks/2.11-fabijan/RESULTS.md) | P2 · low | Independent replay confirmed all four printed pooled changes. Row 03 gained 9.299 percentage points over the refitted rolling control (reported as 9.30), or 9.095 points with equal movie weights. |

<a id="track-3"></a>

## 3 · Active experiment (25)

| Task | Owner | State | Evidence history | Priority / effort | Best local evidence or blocker |
|---|---|---|---|---|---|
| [3.1 Tune AC-mode AFM imaging](tasks/3.1-lovro/) | Lovro | Deferred | [Baseline](tasks/3.1-lovro/RESULTS.md) | P2 · high | Synthetic tracking error fell from 0.1545 to 0.0344 on 16 lines. No hosted result. |
| [3.2 Find defects in a simulated SEM](tasks/3.2-lovro/) | Lovro | Slack parked | [Blocked](tasks/3.2-lovro/RESULTS.md) | P2 · high | No practice or scored result yet. Access works since 17 Dec, 10:50. |
| [3.3 Measure features in a simulated SEM](tasks/3.3-lovro/) | Lovro | Slack parked | [Blocked](tasks/3.3-lovro/RESULTS.md) | P2 · high | 16 measurement prompts documented. No simulator result yet. Access works since 17 Dec, 10:50. |
| [3.4 RAINBOT color calibration](tasks/3.4-lovro/) | Lovro | Deferred | [Baseline](tasks/3.4-lovro/RESULTS.md) | P2 · medium | Synthetic color error fell from 5.362 to 0.645. No qualification result. |
| [3.5 Map tip and surface interaction energy](tasks/3.5-frane/) | Frane | Paused | [Baseline](tasks/3.5-frane/RESULTS.md) | P2 · high | Cleaned CoPc scan. Near-surface spacing reduced interpolation error from 0.03365 to 0.01284 Hz. On three shifted grids it reduced error by factors of 2.67 to 3.43. |
| [3.6 Estimate nanotube diameter distributions](tasks/3.6-frane/) | Frane | In progress | [Replayed gain](tasks/3.6-frane/RESULTS.md) | P0 · medium | Public evaluation, zero images. Mean diameter error fell from 0.867207 to 0.566006 nm over all 25 syntheses. |
| [3.7 Calibrate a simulated TEM instrument](tasks/3.7-lovro/) | Lovro | Done | [Baseline](tasks/3.7-lovro/RESULTS.md) | P2 · high | Synthetic instruments only, starter 8.76 → 23.98 out of 100 on five cases. |
| [3.8 Automate TEM focus and probe correction](tasks/3.8-lovro/) | Lovro | Done | [Replayed gain](tasks/3.8-lovro/RESULTS.md) | P0 · high | Fresh organizer simulation on the mini, 40 episodes. Equal-task mean 99.933 versus 46.867 for the baseline. |
| [3.9 Audit TEM-view physics](tasks/3.9-lovro/) | Lovro | Done | [Negative](tasks/3.9-lovro/RESULTS.md) | P1 · medium | No defocus discrepancy in 12 comparisons. Global intensity cancellation reproduced separately. SrTiO3 HAADF is frozen in both global level and within-image contrast from 2 to 80 nm. |
| [3.10 Detect probe wear during scanning](tasks/3.10-frane/) | Frane | In progress | [Negative](tasks/3.10-frane/RESULTS.md) | P1 · high | On 14 events, zero clean alarms cost six more misses. Mean delay rose from 309 to 408 lines. |
| [3.11 Find nanoparticles and align a zone axis](tasks/3.11-lovro/) | Lovro | Paused | [Preliminary](tasks/3.11-lovro/RESULTS.md) | P2 · high | Nonzero practice scores on MgO small cubes: 0.890, 0.622 and 0.536 with nano-beam zone-axis alignment. Other specimens still score zero. Earlier review: all 32 practice cases scored zero. |
| [3.12 Screenshot-only microscope control](tasks/3.12-frane/) | Frane | In progress | [Replayed gain](tasks/3.12-frane/RESULTS.md) | P1 · high | Level 1 replay 0.1735 single click vs 0.1367 fixed repeat |
| [3.13 Reusable microscopy skills](tasks/3.13-frane/) | Frane | In progress | [Replayed gain](tasks/3.13-frane/RESULTS.md) | P0 · medium | Frane 0.934 on seeds 201–210 (48/50), 0.905 on 1–3. Earlier speed gain independently replayed. |
| [3.14 Novelty or imaging artifact](tasks/3.14-lovro/) | Lovro | Deferred | [Negative](tasks/3.14-lovro/RESULTS.md) | P2 · high | Simulation on stored spectra: asking more questions gave 0.148 correct decisions per cost unit, below 0.177 for PCA alone. |
| [3.15 Faster WaveMode imaging](tasks/3.15-frane/) | Frane | Deferred | [Preliminary](tasks/3.15-frane/RESULTS.md) | P2 · high | Seven real maps: forward and backward scans differ by 5.69 nm at high drive angle and 2.07 nm at low angle (p = 0.11). |
| [3.16 Locate the AFM tip](tasks/3.16-frane/) | Frane | Deferred | [Preliminary](tasks/3.16-frane/RESULTS.md) | P2 · high | Real repeated scans with simulated touches: 69 percent of places found within 30 nm, none of 81 confidently wrong. |
| [3.17 Navigate vertical AFM surfaces](tasks/3.17-frane/) | Frane | Deferred | [Preliminary](tasks/3.17-frane/RESULTS.md) | P2 · high | One real wall scan: hidden patches filled with 1.22 nm error, against 1.44 nm for a spline. |
| [3.18 AtomFab fabrication policy](tasks/3.18-lovro/) | Lovro | Done | [Preliminary](tasks/3.18-lovro/RESULTS.md) | P0 · medium | Lovro’s fenced hexagon 176/200 vs graph planner 166/200 and greedy 136/200 on paired simulations |
| [3.19 When to stop SEM imaging](tasks/3.19-frane/) | Frane | In progress | [Preliminary](tasks/3.19-frane/RESULTS.md) | P0 · medium | Frane’s rule accepted 10/12. Error 1.68 percentage points, zero wrong accepts, 3.91M cost per region. |
| [3.20 Reliable holographic phase measurements](tasks/3.20-fabijan/) | Fabijan | Done | [Preliminary](tasks/3.20-fabijan/RESULTS.md) | P2 · high | On 96 fresh simulator scenes the frozen rule accepted 16 correctly and zero incorrectly. Fixed averaging on the same 2,048 object and reference frames accepted 39 correctly and 57 incorrectly. The rule gave up 23 correct measurements. |
| [3.21 TwinLitho dose optimization](tasks/3.21-lovro/) | Lovro | Done | [Replayed gain](tasks/3.21-lovro/RESULTS.md) | P0 · medium | Nominal overlap 0.3198 to 0.9922 on 12 layouts in replay. Lovro reports 0.993 on his branch. |
| [3.22 Browser-based virtual TEM agent](tasks/3.22-fabijan/) | Fabijan | Done | [Preliminary](tasks/3.22-fabijan/RESULTS.md) | P1 · medium | On Karla CPU the frozen v4 and revised virtual TEM controllers each completed all five matched gold-scenario starts unassisted. All ten final screenshots and video endpoints confirmed −60 nm and both goals. No completion advantage was observed. |
| [3.23 SEM all-in-focus surfaces and 3D models](tasks/3.23-lovro/) | Lovro | Done | [Replayed gain](tasks/3.23-lovro/RESULTS.md) | P1 · high | S2 seed 3 replay 0.00691 to 0.01322. Lovro reports 0.435 and 0.518 on tin over five seeds. Lovro reports silk paper by tilt stereo with a learned completion at S2-c 0.037 and S2-d 0.027 over five seeds, 9–14× the example. |
| [3.24 SEM resolution, sampling and dose](tasks/3.24-lovro/) | Lovro | Done | [Replayed gain](tasks/3.24-lovro/RESULTS.md) | P0 · low | Lovro reports 36/36 passes at 0.933. Independent replay of an earlier policy scored 0.777 on 30/30. |
| [3.25 SEM autofocus and astigmatism](tasks/3.25-lovro/) | Lovro | Paused | [Preliminary](tasks/3.25-lovro/RESULTS.md) | P1 · high | Whole-frame selection 144/512 vs 138 matched stops, with worse distance. Pretrained 503/512 in sample. Lovro reports GP-UCB search stopping exactly at the optimum in 329/512 episodes against 129/512 for hill climbing, on four held-out 7³ volumes. Most failures never visit the optimum. |

Update one [task record](tasks/1.2-fabijan/task.json) and run `python3 tools/board.py`. See [editing and checks](TEAM.md#editing-and-checks).

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
