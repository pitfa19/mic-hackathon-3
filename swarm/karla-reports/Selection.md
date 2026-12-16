# Selection notes

[Board and writeups](README.md)

The coordinator ranks the current shortlist by demonstrated gains, independent review, breadth, demo potential and remaining risks. Novelty and effort are estimates.

| Task | Evidence | Score | Novelty | Headroom | Demo | Effort | Findings and limitations |
|---|---|---|---|---|---|---|---|
| 1.1 Diffraction Indexing | Blocked | No original frames | Unrated | 664-frame dataset | Medium | Access review | FOCUS41 deferred. Archived audit only. No original TIFFs. |
| 1.2 Fill the Gaps | Preliminary | 41.31 → 41.71 dB | Medium | Texture | High | Low | At 25% dropout. Follow-up missed spectrum target at both rates. |
| 1.3 Decision Forensics | Preliminary | 27.1 → 38.6% | Medium | New scans | Medium | Low | Chronological GPT decisions. One scan and two candidate sequences. |
| 1.4 Molecule from AFM | In progress | 50 → 56 of 57 | Medium | Independent graph labels | High | High | Retrieval only. Checking eight new CDXML files for an explicit link to acquisitions. No graph accuracy claim. |
| 1.5 Sharper Light Maps | Preliminary | 108.19 vs 116.89 RMSE | Medium | Timing traces | High | Medium | Static curvature still leads temporal in preliminary replay. Review trigger amendment. No further bulk. |
| 1.6 Multiscale Tomograms | Blocked | — | Unrated | Unknown | Unrated | High | FOCUS41 deferred. Readers verified. Volumes deferred. |
| 1.7 X-ray to EM Reg | Preliminary | 0 → 1 of 3 slabs | Unrated | Unknown | Unrated | High | Preliminary planar only. Displaced and magnitude each scored 2/3. No volume work. |
| 1.8 Segmentation Quality | Preliminary | 73 → 83 of 169 | Medium | Replication | High | Low | Closest-pair 83/169 remains ahead of persistence at 81. Secondary replay pending. |
| 1.9 TEM Focus & Diff | In progress | — | Unrated | Unknown | High | Assess | Check original truth and local TEM-view dependency |
| 1.10 Sample/Inst/Beam | Preliminary | 51.2 → 58.0 | Medium | Contested labels | High | Medium | Verified on development cases. Preliminary guarded score 65.9 with one regression on ice. No untouched labels. |
| 1.11 Lung Basement Membranes | Reserved | — | Unrated | Unknown | Unrated | Assess | FOCUS41 deferred. Frane owns this task. |
| 1.12 AFM Image Quality | Access check | No original score | Unrated | Access or data | Unrated | Access review | FOCUS41 deferred. Silicon image stack with acquisition metadata and independent quality references needed. No SharePoint or new imaging. The polymer demonstration cannot replace the silicon data. |
| 1.13 Force-Curve Seg | Preliminary | 0.577 → 0.214 | Low | New features | Medium | Medium | Clipping missed both criteria. Single specimen, replay pending. |
| 1.14 Force-Curve Recon | Preliminary | 5.809 → 5.696% | Low | Tail error | Medium | Low | H7 at 15 knots. S4 regressed on 9,160 traces at 38 knots in preliminary replay. |
| 1.15 Contact Point | Preliminary | 55.50 → 59.82% | Medium | Independent labels | Medium | Medium | Agreement only. New S5 lost to H2. Single acquisition. |
| 1.16 SPARE | Access check | No original score | Unrated | Access or data | Unrated | Access review | FOCUS41 deferred. Public repository metadata returned HTTP 404 again. Missing versus private remains unknown. Need released SEM training stacks, frame counts, current metadata and public development criteria. No hidden references. |
| 1.17 HfO2 Grain Seg | Unresolved | 0/9 stability wins | Medium | Independent outlines | High | High | Inconclusive for accuracy. Independent rescoring recovered masks but found weak verifier checks. No outlines. |
| 1.18 Trust the Atoms? | Blocked | No benchmark | Unrated | Validation data | Medium | Access review | FOCUS41 deferred. Partial data preserved. Evaluation export missing. |
| 1.19 TileBac | Blocked | — | Unrated | Unknown | Unrated | Access review | FOCUS41 deferred. 51 of 52 receipts passed, 45 decoded. One missing image and the checkpoint remain deferred. No scoring. |
| 1.20 Atom Distances | Preliminary | Detection 0.8732 → 1.0000 · radial 7.76 → 3.797789 pm | Unrated | Pair distances | High | Medium | Mini M4, simulated development images 200–999. 71,735 eligible columns. Alternate scorer found zero misses, extras or collisions on the same checkpoint. Training 78 s, total 222 s. Needs separate retraining, independent review and interatomic distance error. |
| 1.21 Agent Steel Seg | Access check | — | Unrated | Exact membership | High | Access review | FOCUS41 deferred. Partial retained. Prepared 143/20/7 membership unavailable. The 144/20/7 proxy is separate. |
| 1.22 Find It, Measure It | Blocked | No benchmark score | Unrated | 21 measurement files | Medium | Access review | FOCUS41 deferred. Missing 21 exports. Independent metadata check found a 10.0585 µm landmark discrepancy. Reconcile signed and absolute residuals before testing H2. |
| 1.23 Fast Strain Maps | Preliminary | 21.0876 → 21.0842 MAE | Unrated | Unknown | Unrated | Assess | Preliminary BMP warp proxy. Round trip worsened. Review TIFF separately. |
| 1.24 Defects in MoS2 | Preliminary | 44.3% lower disagreement | Medium | Physical validation | High | Medium | Inconclusive on original 82 scans. Reliability flags accepted higher disagreement. Recovered 161 more scans. Second field reserved. |
| 1.25 Sparse STEM Defects | Reproduced negative | 0.4153 → 0.4068 F1 | Medium | Sparse sampling | High | Medium | Verified local negative at 25%. Positive 10% secondary result. No official masks or sequence mapping. |
| 1.26 Viral Attachment | Reserved | — | Unrated | Unknown | Unrated | Assess | FOCUS41 deferred. Safety hold. |
| 2.1 Ferroelectric Domains | Preliminary | 7.285% vs 5.334% error | Medium | Independent movies | Medium | Medium | Signed extrapolation lost to persistence on each movie. Boundary error improved. 191 overlapping cuts across three renders. |
| 2.2 Graphene Force Field | Preliminary | 3.015 vs 2.853 px | Medium | Silicon tracking | Medium | High | Species-aware forecast lost to persistence on nine frames. Only 49 of 178 Si sites matched. Single movie. No validated force law. |
| 2.3 Cascade Hunters | Preliminary | 110 → 114/120 | Medium | Hard cases | High | Medium | Original development weighted near-hit. Hard exact fell from 15 to 13 of 20. Paired p = .625. Midranks failed. |
| 2.4 Reverse-Eng Column | Preliminary | 0.40957 → 0.43117 | Medium | Uncertainty | High | Medium | Prior gain independently verified in review 06. Pending follow-up. PCA scored 0.427588 below full ridge. Coverage improved to 174/180. Nine wins on ten public seeds. Coverage fell from 176 to 172 of 180. |
| 2.5 Fast TEM Sim | Preliminary | 0 → 0.33875 | Medium | Object detail | High | Low | Prior gain independently verified in review 06. Pending follow-up. Overlap fit scored 0.338620 and worsened seam error despite reducing overlap error. 17 native specimens. Full-frame correction leads. Only film spectra improved. |
| 2.6 Learned Descriptors | Preliminary | 2,391 vs 2,396/2,400 | Medium | Distribution shift | Medium | Medium | Preliminary shift result improved to 311 errors vs 409, still above radial at 170. 10 seeds reserved. |
| 2.7 AFM Digital Twin | Preliminary | 10/10 fast height wins | Medium | Force overshoot | High | Medium | 30 paired simulations. Residuals improved peak force but lost height accuracy on 29 pairs. Pending review. |
| 2.8 Crystal from STEM | Blocked | No evaluation | Unrated | Evaluation access | Medium | Access review | FOCUS41 deferred. 3,155 training IDs and two wheels verified. Evaluation split and authorized scoring route unresolved. |
| 2.9 Laser Heating | Blocked | No thermometry | Medium | Transient thermometry | High | High | FOCUS41 deferred. Archived audit found 60/90 sign reversals. |
| 2.10 Thermal Drift Twin | Reproduced negative | 1.399 → 0.287 nm | Medium | Exact temperature holds | High | Low | Earlier verified simulation. Shared bias removal regressed on 26 of 26 replay scans. |
| 2.11 Phage Bond Counting | Reserved | — | Unrated | Unknown | Unrated | Assess | FOCUS41 deferred. Safety hold. |
| 3.1 AFM Imaging Twin | Access check | No original score | Unrated | Access or data | Unrated | Access review | FOCUS41 deferred. Archived response requires authentication. Need permitted simulation access via an agreed mini handoff or a released offline simulator. No credentials on Karla. |
| 3.2 SEM Defect Hunt | Access check | No original score | Unrated | Access or data | Unrated | Access review | FOCUS41 deferred. Public starter lacks authorized operator practice access. Invitation required. No account requests. |
| 3.3 SEM Metrology | Access check | No original score | Unrated | Access or data | Unrated | Access review | FOCUS41 deferred. The local list of 16 measurements does not provide simulator access. Same invitation constraint as 3.2. |
| 3.4 RAINBOT Colour | Access check | No original score | Unrated | Access or data | Unrated | Access review | FOCUS41 deferred. Need time series from three plates, designated reference wells, colors, sample filter and held-out protocol. Phase 1 offline only. The physical run is out of scope. |
| 3.5 Chemical Mapping | Blocked | No benchmark | Unrated | Original CoPc HDF5 | Medium | Access review | Independent fixture replay only. CoPc HDF5 subsequently staged as opaque bytes. Independent energy labels unresolved. |
| 3.6 Nanotube Sizing | Preliminary | 1.141 → 0.867 nm W1 | Medium | Image specificity | High | Medium | Verified reactor-log gain on 21/25 public cases. Shared image control undermines specificity. Follow-up residual failed in preliminary replay. |
| 3.7 Calibration | Blocked | 8.76 → 23.98/100 | Medium | Labelled data | High | Access review | Synthetic only. Fresh midpoint 28.60 vs matched 28.61. Organizer key unavailable. |
| 3.8 Autonomous Alignment | Preliminary | 93.6 → 98.1 TEM | Medium | Corrector | High | Medium | Saved replay only. Stopping saved 15 calls but lost to always repeating, 48.8 vs 49.0. Pending review. |
| 3.9 Physics Audit | Reproduced negative | ≤0.046 Fourier bins | Medium | Off-grid sampling | High | Medium | All 36 finest-grid minima agreed with theory. Four apparent stationary rings were sampling artifacts. Offline simulation only. |
| 3.10 Tip Wear Detection | Preliminary | 308.64 → 408.29 lines | Medium | Detection delay | High | Medium | Preliminary negative. False alarm removed, 13 of 14 events missed versus 7. Review pending. |
| 3.11 Zone-Axis Search | Preliminary | 0 → 0 | Low | Focus and tilt | Medium | High | All arms scored zero. |
| 3.12 GUI Agent | Reproduced gain | 0.1367 → 0.1734 | Low | Generalization | High | Medium | Frane claim hold. No new assignment. Single click matched all binary outcomes with fewer clicks. |
| 3.13 AI Skill Factory | Reproduced gain | 0.1622 → 0.1840 | Medium | Seed robustness | High | High | Frane claim hold. No new assignment. Three seeds only. Ten additional seeds reversed the result. |
| 3.14 Novelty or Artifact | Blocked | No physical score | Unrated | Independent labels | Medium | High | FOCUS41 deferred. All 45 outputs matched both runs. No independent physical labels, split or scorer. Curvature missed every strong synthetic patch. |
| 3.15 Faster WaveMode | Access check | No original score | Unrated | Access or data | Unrated | Access review | FOCUS41 deferred. Need archived real scans, scan conditions and quality limits. No hardware runs. |
| 3.16 Real Tip Position | Access check | No original score | Unrated | Access or data | Unrated | Access review | FOCUS41 deferred. Need matched optical references and real measurements with contact and travel records. No hardware runs. |
| 3.17 3D Navigation | Access check | No original score | Unrated | Access or data | Unrated | Access review | FOCUS41 deferred. Need actual position-sensor clouds registered to instrument coordinates and archived operator validation. Synthetic clouds cannot meet the brief. No hardware runs. |
| 3.18 Atom Fab RL | Preliminary | 532/640 vs 534/640 | Low | Policy improvement | High | Medium | Exposure-aware retry scored 41/48 vs graph planner 43/48. More exposure and damage. 16 reserved trials. |
| 3.19 Know When to Stop | Inventory | 48/48 pairs staged | Unrated | HCCI images and masks | Medium | Access review | Frane claim hold. Original blocked verdict retained. Archive verified and 48 pairs decoded across 12 regions. No new score or research start. |
| 3.20 Trust the Field | Preliminary | 0/6 procedural | Medium | Eligibility control | Medium | Medium | Earlier procedural negative. On vacuum data spatial prediction worsened MAE from 0.00930 to 0.02293 rad. Pending independent replay. |
| 3.21 TwinLitho | Preliminary | 0.3198 → 0.9922 IoU | High | Process shift | High | Medium | Prior gain independently verified in review 03. Pending follow-up. Inverse radial weighting dropped nominal IoU to 0.563811 and more than doubled mean dose. 12 nominal layouts. Shift IoU 0.141 trails prior 0.290. Dose +66%. |
| 3.22 Browser TEM Agent | Reserved | Pending mini run | Unrated | Browser replay | High | Medium | Exclusive mini handoff for public virtual browser simulator only. No accounts or hardware. Original Karla attempt remains blocked. |
| 3.23 SEM 3D Surfaces | Preliminary | 0.00691 → 0.01322 | Medium | Surface error | High | Medium | S2 secondary filter. Primary transfer failed. |
| 3.24 SEM Res & Dose | Preliminary | 0.281 → 0.777 | Medium | Unseen conditions | High | Medium | Single estimate. Thirty extra passes out of 30. Stopping transfer failed. |
| 3.25 SEM Autofocus Gym | Blocked | Original ZIP verified | Unrated | V1.0 originals | High | Access review | Original V1.0 ZIP passed release size and MD5. No original score yet. Prior self-test and synthetic runs do not establish benchmark performance. |
