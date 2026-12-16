# Selection notes

[Board and writeups](README.md)

The coordinator ranks the current shortlist by demonstrated gains, independent review, breadth, demo potential and remaining risks. Novelty and effort are estimates.

| Task | Evidence | Score | Novelty | Headroom | Demo | Effort | Findings and limitations |
|---|---|---|---|---|---|---|---|
| 1.1 Diffraction Indexing | Inventory | — | Unrated | Unknown | Medium | Assess | AspirinData frame inventory before OneDrive share |
| 1.2 Fill the Gaps | Reproduced gain | 41.31 → 41.71 dB | Medium | Texture | High | Low | 25% missing. Texture worsened on all 24 frames. |
| 1.3 Decision Forensics | Preliminary | 27.1 → 38.6% | Medium | New scans | Medium | Low | Chronological GPT decisions. One scan and two candidate sequences. |
| 1.4 Molecule from AFM | Inventory | — | Unrated | Unknown | Medium | Assess | BNLBox AFM archive and ppafm reference |
| 1.5 Sharper Light Maps | Inventory | — | Unrated | Unknown | High | Assess | Zenodo 24968106 and UW support, match PL registration |
| 1.6 Multiscale Tomograms | Blocked | — | Unrated | Unknown | Unrated | High | Zenodo 24986409 high + 24981332 medium, RFI 07daee4, mrcfile + mdocfile, reconcile slice scorer first |
| 1.7 X-ray to EM Reg | Blocked | — | Unrated | Unknown | Unrated | High | Zenodo 25072419 planar pair first, 25104872 slabs 10/11 and 25104929 slab 15 only after 3D pairing and footprint agreement, same RFI readers |
| 1.8 Segmentation Quality | Reproduced gain | 73 → 83 of 169 | Medium | Replication | High | Low | Secondary rule. Weak paired evidence. |
| 1.9 TEM Focus & Diff | In progress | — | Unrated | Unknown | High | Assess | Check original truth and local TEM-view dependency |
| 1.10 Sample/Inst/Beam | Preliminary | 51.2 → 58.0 | Medium | Contested labels | High | Medium | Specimen rules on 30 development cases. Contested unchanged. |
| 1.11 Lung Basement Membranes | Reserved | — | Unrated | Unknown | Unrated | Assess | Human ownership |
| 1.12 AFM Image Quality | Access check | — | Unrated | Unknown | Unrated | Access review | SharePoint image set, check independent quality labels |
| 1.13 Force-Curve Seg | Reproduced negative | 0.577 → 0.214 | Low | New features | Medium | Medium | Silhouette fell. Direction agreement also worsened. |
| 1.14 Force-Curve Recon | Reproduced gain | 5.809 → 5.696% error | Low | Tail error | Medium | Low | 15-point median. Single specimen and worse tail. |
| 1.15 Contact Point | Reproduced gain | 55.50 → 59.82% | Medium | Independent labels | Medium | Medium | Agreement only. Shuffle-adjusted gain 0.47 percentage points. |
| 1.16 SPARE | Access check | — | Unrated | Unknown | Unrated | Access review | Check SPARE repository release and terms, synthetic baseline only |
| 1.17 HfO2 Grain Seg | Inventory | — | Unrated | Unknown | High | Assess | Organizer repository images, historical 191bd07 |
| 1.18 Trust the Atoms? | Blocked | — | Unrated | Unknown | Unrated | Access review | Zenodo 10887716 experimental_test_set.pkl first then simulated_SSIM_test_set.pkl ladder-30, verify provenance before isolated decoding |
| 1.19 TileBac | Blocked | — | Unrated | Unknown | Unrated | Access review | HF LynnMass/tilebac-ULDM-benchmark-dataset 640 COCO test 52 + 640-YOLOv11-ULDM.pt, verify model source, Torch Ultralytics pycocotools |
| 1.20 Atom Distances | Preliminary | Detection 0.8732 → 1.0000 · radial 7.76 → 3.797789 pm | Unrated | Pair distances | High | Medium | Mini M4, simulated development images 200–999. 71,735 eligible columns. Alternate scorer found zero misses, extras or collisions on the same checkpoint. Training 78 s, total 222 s. Needs separate retraining, independent review and interatomic distance error. |
| 1.21 Agent Steel Seg | Access check | — | Unrated | Exact membership | High | Access review | Separate prepared DP800 split 143/20/7 required. Historical 144/20/7 is a proxy. Archive returned HTTP 403. No training. |
| 1.22 Find It, Measure It | Preliminary | No benchmark score | Unrated | 21 measurement files | Medium | Access review | Metadata-only registration discrepancy 10.06 µm. Missing measurement payloads. |
| 1.23 Fast Strain Maps | Blocked | — | Unrated | Unknown | Unrated | Access review | Saarland ZIP Referenz/Test BMP and TIFF pairs, require conventional DIC reference and timing definition |
| 1.24 Defects in MoS2 | Inventory | — | Unrated | Unknown | High | Assess | Box data and UC Merced code, check matching release |
| 1.25 Sparse STEM Defects | In progress | — | Unrated | Unknown | High | Assess | HF EMSeek WSe2 subset and sparse sampling repo |
| 1.26 Viral Attachment | Reserved | — | Unrated | Unknown | Unrated | Assess | Safety hold |
| 2.1 Ferroelectric Domains | Blocked | — | Unrated | Unknown | Unrated | Access review | Central 1f534a2 output/PZT_{CC,DD,HH}_series.gif + pfm_series_metadata.csv, match four blob IDs and 81/80/39 frames |
| 2.2 Graphene Force Field | Preliminary | C–C 0.5345 → 0.3594 kT | Medium | Silicon tracking | Medium | High | Pinned movie restored. Si–C error worsened from 0.3818 to 0.3903 kT. Species-aware springs lost to persistence. Local diagnostic only. |
| 2.3 Cascade Hunters | Blocked | — | Unrated | Unknown | Unrated | Access review | Restore cascade_hunters Baseline and score at historical 590e1a4, verify v2 compatibility, never mix disjoint original dev IDs, respect mixed licenses |
| 2.4 Reverse-Eng Column | Reproduced gain | 0.40957 → 0.43117 | Medium | Uncertainty | High | Medium | Nine wins on ten public seeds. Coverage fell from 176 to 172 of 180. |
| 2.5 Fast TEM Sim | Reproduced gain | 0 → 0.33875 | Medium | Object detail | High | Low | 17 native specimens. Full-frame correction leads. Only film spectra improved. |
| 2.6 Learned Descriptors | In progress | — | Unrated | Unknown | Medium | Assess | Workshop notebook and Ising reference, check generator |
| 2.7 AFM Digital Twin | In progress | — | Unrated | Unknown | High | Assess | Brief and local AFM model, synthetic only |
| 2.8 Crystal from STEM | Blocked | — | Unrated | Unknown | Unrated | Access review | HF knc6/microscopygpt-c2db-stem train and test Parquet, ASE + pyarrow, validate 3155/352 disjoint IDs |
| 2.9 Laser Heating | Inventory | — | Unrated | Unknown | Medium | Assess | Dropbox starter and Figshare reference, check thermal parameters |
| 2.10 Thermal Drift Twin | Preliminary | 1.399 → 0.287 nm RMSE | Medium | Temperature hold | High | Low | Local simulation on programme B. Two temperature-controlled programmes exposed a failure. No hardware evidence. |
| 2.11 Phage Bond Counting | Reserved | — | Unrated | Unknown | Unrated | Assess | Safety hold |
| 3.1 AFM Imaging Twin | Access check | — | Unrated | Unknown | Unrated | Access review | Account gated, synthetic only, no account requests |
| 3.2 SEM Defect Hunt | Access check | — | Unrated | Unknown | Unrated | Access review | Invite required, local starter only |
| 3.3 SEM Metrology | Access check | — | Unrated | Unknown | Unrated | Access review | Invite required, local starter only |
| 3.4 RAINBOT Colour | Access check | — | Unrated | Unknown | Unrated | Access review | Paper and local brief, synthetic only |
| 3.5 Chemical Mapping | Inventory | — | Unrated | Unknown | High | Assess | Zenodo 25105350 and TipVoxel, check partial coverage |
| 3.6 Nanotube Sizing | In progress | — | Unrated | Unknown | High | Assess | Karla Rust first, restore tem_sim 1cd7776 and tem_cnt_data 712f1dd if compatible |
| 3.7 Calibration | In progress | — | Unrated | Unknown | High | Assess | Local TEM-view only, verify calibration truth |
| 3.8 Autonomous Alignment | Preliminary | 93.6 → 98.1 TEM | Medium | Corrector | High | Medium | Eight extra calls per seed. Corrector zero. |
| 3.9 Physics Audit | Inventory | — | Unrated | Unknown | High | Assess | Check local TEM-view version and reference cases |
| 3.10 Tip Wear Detection | Blocked | — | Unrated | Unknown | Unrated | Access review | Auburn Box original package, verify brief SHA256 then validation scan inventory |
| 3.11 Zone-Axis Search | Preliminary | 0 → 0 | Low | Focus and tilt | Medium | High | All arms scored zero. |
| 3.12 GUI Agent | Reproduced gain | 0.1367 → 0.1734 | Low | Generalization | High | Medium | Single click matched all binary outcomes with fewer clicks. |
| 3.13 AI Skill Factory | Reproduced gain | 0.1622 → 0.1840 | Medium | Seed robustness | High | High | Three seeds only. Ten additional seeds reversed the result. |
| 3.14 Novelty or Artifact | Preliminary | No physical score | Unrated | Independent labels | Medium | High | Four presets recovered. All 45 local records replayed. Synthetic gains only. No organizer labels, split or scorer. |
| 3.15 Faster WaveMode | Access check | — | Unrated | Unknown | Unrated | Access review | PyPI nanosurf offline mock only |
| 3.16 Real Tip Position | Access check | — | Unrated | Unknown | Unrated | Access review | PyPI nanosurf offline mock only |
| 3.17 3D Navigation | Access check | — | Unrated | Unknown | Unrated | Access review | PyPI nanosurf offline mock only |
| 3.18 Atom Fab RL | In progress | — | Unrated | Unknown | High | Assess | Check hackathon config and pinned dependencies |
| 3.19 Know When to Stop | Blocked | — | Unrated | Unknown | Unrated | Access review | Restore reliable_sem 9521d94 and scorer, Zenodo 21931379 authorized subset via organizer downloader, verify views masks folds |
| 3.20 Trust the Field | Blocked | — | Unrated | Unknown | Unrated | Access review | Restore holo_challenge 6fdbd78 generator replay and scorer first, check validation/test definitions before optional real records |
| 3.21 TwinLitho | Reproduced gain | 0.3198 → 0.9922 IoU | High | Process shift | High | Medium | 12 nominal layouts. Shift IoU 0.141 trails prior 0.290. Dose +66%. |
| 3.22 Browser TEM Agent | Blocked | — | Unrated | Unknown | Unrated | Access review | Proposed mini handoff. No work started. UCF static HTML/WASM 03-au-hrtem, visible goal required, mini only on handoff |
| 3.23 SEM 3D Surfaces | Preliminary | 0.00691 → 0.01322 | Medium | Surface error | High | Medium | S2 secondary filter. Primary transfer failed. |
| 3.24 SEM Res & Dose | Preliminary | 0.281 → 0.777 | Medium | Unseen conditions | High | Medium | Single estimate. Thirty extra passes out of 30. Stopping transfer failed. |
| 3.25 SEM Autofocus Gym | In progress | — | Unrated | Unknown | High | Assess | Zenodo 25042491 verify fold-0, all40 weights in-sample |
