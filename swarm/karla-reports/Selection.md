# Selection notes

[Board and writeups](README.md)

The coordinator ranks the current shortlist by demonstrated gains, independent review, breadth, demo potential and remaining risks. Novelty and effort are estimates.

| Task | Evidence | Score | Novelty | Headroom | Demo | Effort | Findings and limitations |
|---|---|---|---|---|---|---|---|
| 1.1 Diffraction Indexing | Inventory | — | Unrated | Unknown | Medium | Assess | AspirinData frame inventory before OneDrive share |
| 1.2 Fill the Gaps | Reproduced gain | 41.31 → 41.71 dB | Medium | Texture | High | Low | 25% missing. Texture worsened on all 24 frames. |
| 1.3 Decision Forensics | Reproduced gain | 27.1 → 38.6% | Medium | New scans | Medium | Low | Chronological GPT decisions. One scan and two candidate sequences. |
| 1.4 Molecule from AFM | Inventory | — | Unrated | Unknown | Medium | Assess | BNLBox AFM archive and ppafm reference |
| 1.5 Sharper Light Maps | In progress | — | Unrated | Unknown | High | Assess | Zenodo 24968106 and UW support, match PL registration |
| 1.6 Multiscale Tomograms | Blocked | — | Unrated | Unknown | Unrated | High | Zenodo 24986409 high + 24981332 medium, RFI 07daee4, mrcfile + mdocfile, reconcile slice scorer first |
| 1.7 X-ray to EM Reg | Blocked | — | Unrated | Unknown | Unrated | High | Zenodo 25072419 planar pair first, 25104872 slabs 10/11 and 25104929 slab 15 only after 3D pairing and footprint agreement, same RFI readers |
| 1.8 Segmentation Quality | Reproduced gain | 73 → 83 of 169 | Medium | Replication | High | Low | Secondary rule. Weak paired evidence. |
| 1.9 TEM Focus & Diff | In progress | — | Unrated | Unknown | High | Assess | Check original truth and local TEM-view dependency |
| 1.10 Sample/Inst/Beam | Reproduced gain | 51.2 → 58.0 | Medium | Contested labels | High | Medium | Specimen rule gained three without losses. The 59.0 combination lost two instrument cases. Contested unchanged. |
| 1.11 Lung Basement Membranes | Reserved | — | Unrated | Unknown | Unrated | Assess | Human ownership |
| 1.12 AFM Image Quality | Access check | No original score | Unrated | Access or data | Unrated | Access review | Silicon image stack with acquisition metadata and independent quality references needed. No SharePoint or new imaging. The polymer demonstration cannot replace the silicon data. |
| 1.13 Force-Curve Seg | Reproduced negative | 0.577 → 0.214 | Low | New features | Medium | Medium | Silhouette fell. Direction agreement also worsened. |
| 1.14 Force-Curve Recon | Reproduced gain | 5.809 → 5.696% error | Low | Tail error | Medium | Low | 15-point median. Single specimen and worse tail. |
| 1.15 Contact Point | Reproduced gain | 55.50 → 59.82% | Medium | Independent labels | Medium | Medium | Agreement only. Shuffle-adjusted gain 0.47 percentage points. |
| 1.16 SPARE | Access check | No original score | Unrated | Access or data | Unrated | Access review | Public repository metadata returned HTTP 404 again. Missing versus private remains unknown. Need released SEM training stacks, frame counts, current metadata and public development criteria. No hidden references. |
| 1.17 HfO2 Grain Seg | In progress | — | Unrated | Unknown | High | Assess | Organizer repository images, historical 191bd07 |
| 1.18 Trust the Atoms? | Blocked | No benchmark | Unrated | Validation data | Medium | Access review | Provenance verified. Missing original archives and a permitted validation-only selection. Public endpoint returned HTTP 403. |
| 1.19 TileBac | Blocked | — | Unrated | Unknown | Unrated | Access review | HF LynnMass/tilebac-ULDM-benchmark-dataset 640 COCO test 52 + 640-YOLOv11-ULDM.pt, verify model source, Torch Ultralytics pycocotools |
| 1.20 Atom Distances | Preliminary | Detection 0.8732 → 1.0000 · radial 7.76 → 3.797789 pm | Unrated | Pair distances | High | Medium | Mini M4, simulated development images 200–999. 71,735 eligible columns. Alternate scorer found zero misses, extras or collisions on the same checkpoint. Training 78 s, total 222 s. Needs separate retraining, independent review and interatomic distance error. |
| 1.21 Agent Steel Seg | Access check | — | Unrated | Exact membership | High | Access review | Separate prepared DP800 split 143/20/7 required. Historical 144/20/7 is a proxy. Archive returned HTTP 403. No training. |
| 1.22 Find It, Measure It | Blocked | No benchmark score | Unrated | 21 measurement files | Medium | Access review | Missing 21 exports. Independent metadata check found a 10.0585 µm landmark discrepancy. Reconcile signed and absolute residuals before testing H2. |
| 1.23 Fast Strain Maps | Blocked | — | Unrated | Unknown | Unrated | Access review | Saarland ZIP Referenz/Test BMP and TIFF pairs, require conventional DIC reference and timing definition |
| 1.24 Defects in MoS2 | Inventory | — | Unrated | Unknown | High | Assess | Box data and UC Merced code, check matching release |
| 1.25 Sparse STEM Defects | In progress | — | Unrated | Unknown | High | Assess | HF EMSeek WSe2 subset and sparse sampling repo |
| 1.26 Viral Attachment | Reserved | — | Unrated | Unknown | Unrated | Assess | Safety hold |
| 2.1 Ferroelectric Domains | In progress | Replay pending | Unrated | Causal prediction | High | Medium | Three public movies and metadata verified across 200 frame positions. Fresh attempt dispatched. Full-stack masks can leak later frames. |
| 2.2 Graphene Force Field | Reproduced negative | 3.015 vs 2.853 px | Medium | Silicon tracking | Medium | High | Species-aware forecast lost to persistence on nine frames. Only 49 of 178 Si sites matched. Single movie. No validated force law. |
| 2.3 Cascade Hunters | Preliminary | 0.9167 → 0.9500 | Medium | Hard-tier errors | High | Medium | Original development only. Net near-hit gain from medium cases. Hard exact fell from 15 to 13 of 20. Midrank transfer scored 0.6167. Historical revision inferred. |
| 2.4 Reverse-Eng Column | Reproduced gain | 0.40957 → 0.43117 | Medium | Uncertainty | High | Medium | Nine wins on ten public seeds. Coverage fell from 176 to 172 of 180. |
| 2.5 Fast TEM Sim | Reproduced gain | 0 → 0.33875 | Medium | Object detail | High | Low | 17 native specimens. Full-frame correction leads. Only film spectra improved. |
| 2.6 Learned Descriptors | Preliminary | 238 → 239/240 | Medium | Distribution shift | Medium | Medium | Local hybrid trailed notebook physics at 240/240 on original cases. Tied physics on ten new seeds. Midranks failed. No official criteria. |
| 2.7 AFM Digital Twin | Reproduced negative | 10/10 fast height wins | Medium | Force overshoot | High | Medium | Simulation only. None of the 30 speed and profile pairs met the joint force and height criterion. |
| 2.8 Crystal from STEM | Blocked | No evaluation | Unrated | Evaluation access | Medium | Access review | 3,155 training IDs and two wheels verified. Evaluation split and authorized scoring route unresolved. |
| 2.9 Laser Heating | Inventory | — | Unrated | Unknown | Medium | Assess | Dropbox starter and Figshare reference, check thermal parameters |
| 2.10 Thermal Drift Twin | Reproduced gain | 1.399 → 0.287 nm RMSE | Medium | Exact temperature holds | High | Low | Simulation met the demonstration requirements. The estimator improved all 11 power programmes but lost to instantaneous regression on both temperature programmes. No official score or physical validation. |
| 2.11 Phage Bond Counting | Reserved | — | Unrated | Unknown | Unrated | Assess | Safety hold |
| 3.1 AFM Imaging Twin | Access check | No original score | Unrated | Access or data | Unrated | Access review | Archived response requires authentication. Need permitted simulation access via an agreed mini handoff or a released offline simulator. No credentials on Karla. |
| 3.2 SEM Defect Hunt | Access check | No original score | Unrated | Access or data | Unrated | Access review | Public starter lacks authorized operator practice access. Invitation required. No account requests. |
| 3.3 SEM Metrology | Access check | No original score | Unrated | Access or data | Unrated | Access review | The local list of 16 measurements does not provide simulator access. Same invitation constraint as 3.2. |
| 3.4 RAINBOT Colour | Access check | No original score | Unrated | Access or data | Unrated | Access review | Need time series from three plates, designated reference wells, colors, sample filter and held-out protocol. Phase 1 offline only. The physical run is out of scope. |
| 3.5 Chemical Mapping | In progress | — | Unrated | Unknown | High | Assess | Zenodo 25105350 and TipVoxel, check partial coverage |
| 3.6 Nanotube Sizing | In progress | — | Unrated | Unknown | High | Assess | Karla Rust first, restore tem_sim 1cd7776 and tem_cnt_data 712f1dd if compatible |
| 3.7 Calibration | In progress | — | Unrated | Unknown | High | Assess | Local TEM-view only, verify calibration truth |
| 3.8 Autonomous Alignment | Reproduced gain | 93.6 → 98.1 TEM | Medium | Corrector | High | Medium | Combined 46.8 to 49.0 using eight extra calls per seed. Corrector zero. Fixed beat conditional. |
| 3.9 Physics Audit | Inventory | — | Unrated | Unknown | High | Assess | Check local TEM-view version and reference cases |
| 3.10 Tip Wear Detection | Blocked | — | Unrated | Unknown | Unrated | Access review | Auburn Box original package, verify brief SHA256 then validation scan inventory |
| 3.11 Zone-Axis Search | Preliminary | 0 → 0 | Low | Focus and tilt | Medium | High | All arms scored zero. |
| 3.12 GUI Agent | Reproduced gain | 0.1367 → 0.1734 | Low | Generalization | High | Medium | Single click matched all binary outcomes with fewer clicks. |
| 3.13 AI Skill Factory | Reproduced gain | 0.1622 → 0.1840 | Medium | Seed robustness | High | High | Three seeds only. Ten additional seeds reversed the result. |
| 3.14 Novelty or Artifact | Blocked | No physical score | Unrated | Independent labels | Medium | High | All 45 outputs matched both runs. No independent physical labels, split or scorer. Curvature missed every strong synthetic patch. |
| 3.15 Faster WaveMode | Access check | No original score | Unrated | Access or data | Unrated | Access review | Need archived real scans, scan conditions and quality limits. No hardware runs. |
| 3.16 Real Tip Position | Access check | No original score | Unrated | Access or data | Unrated | Access review | Need matched optical references and real measurements with contact and travel records. No hardware runs. |
| 3.17 3D Navigation | Access check | No original score | Unrated | Access or data | Unrated | Access review | Need actual position-sensor clouds registered to instrument coordinates and archived operator validation. Synthetic clouds cannot meet the brief. No hardware runs. |
| 3.18 Atom Fab RL | Reproduced negative | 532/640 vs 534/640 | Low | Policy improvement | High | Medium | Conditional tied always. Unchanged learner 534, planner 565. Only 548 distinct target and start pairs. |
| 3.19 Know When to Stop | Blocked | — | Unrated | Unknown | Unrated | Access review | Restore reliable_sem 9521d94 and scorer, Zenodo 21931379 authorized subset via organizer downloader, verify views masks folds |
| 3.20 Trust the Field | Preliminary | 0/6 accepted | Low | Abstention | High | Medium | Procedural test only. Gradient priority matched fringe priority. Five of fifteen equal-budget alternatives accepted one correct scene. |
| 3.21 TwinLitho | Reproduced gain | 0.3198 → 0.9922 IoU | High | Process shift | High | Medium | 12 nominal layouts. Shift IoU 0.141 trails prior 0.290. Dose +66%. |
| 3.22 Browser TEM Agent | Reserved | Pending mini run | Unrated | Browser replay | High | Medium | Exclusive mini handoff for public virtual browser simulator only. No accounts or hardware. Original Karla attempt remains blocked. |
| 3.23 SEM 3D Surfaces | Preliminary | 0.00691 → 0.01322 | Medium | Surface error | High | Medium | S2 secondary filter. Primary transfer failed. |
| 3.24 SEM Res & Dose | Preliminary | 0.281 → 0.777 | Medium | Unseen conditions | High | Medium | Single estimate. Thirty extra passes out of 30. Stopping transfer failed. |
| 3.25 SEM Autofocus Gym | Preliminary | No original score | Unrated | Four volumes | High | Access review | Scorer and ONNX self-check ran. Three gradient variants tied on 375 fixture starts. Missing SEM-FASTGym V1.0 originals. Public record returned HTTP 403 on Karla. |
