# What can I reproduce from a clean clone?

[Home](README.md) · [Task directory](tasks/) · [Older layouts](SOURCES.md#reproduction) · [Submit](SUBMISSION.md)

**18 December 2026.** The checkout is a collection of task code, evidence and handoffs. Some headline results depend on experiments kept outside Git. A complete task page does not certify a runnable release.

## Quick checks

Use Python 3.10 or later from the repository root. Keep assertions enabled.

```sh
python3 -B tools/board.py --check
python3 -B -m unittest discover -s tools
python3 -B tasks/3.8/research/replay-1217/check.py
```

The first two commands check the index, records, path mapping and tools. The third recomputes scores from stored episodes. Expect an equal-task mean near 46.87 for the baseline and 99.93 for the solution on that comparison.

For an older command, run `python3 tools/prepare.py 1.8 /absolute/new/folder` with the relevant ID and an unused directory outside the clone. This restores legacy paths only. The two printed-table checks run directly from their task directories.

## Reading the audit

A fresh clone passed preparation for all 60 supported IDs. All 633 task Python files compiled with the audit interpreter. Five selected offline checks below ran successfully. No new experiments, remote evaluations or training runs were performed.

- **Checked** means a saved-result or arithmetic check ran. The commands in the table start inside the linked task directory.
- **Package** means the latest claim needs a separate run bundle or code revision. Earlier code may address a different question.
- **Inputs** identifies a dataset, dependency or simulator to supply. **Service** requires a hosted environment.
- **Example** covers a narrower simulation. **Evidence** points to recorded results. Neither certifies a full replay.

For each release, record the code revision, dependency versions, data source and hashes, seeds, command, expected metric and tolerance. Confirm that someone outside the team can repeat it with permitted inputs.

| Task | Scope | What to run or recover |
|---|---|---|
| <a id="task-1-1"></a>[1.1 Aspirin diffraction indexing](tasks/1.1/#reproduction) | Package | The peak baseline is here. The full indexing pipeline needs the raw TIFFs, calibration, solver and external replay.sh. |
| <a id="task-1-2"></a>[1.2 Fill missing scan lines](tasks/1.2/#reproduction) | Package | Earlier fill code is present. The final adaptive policy needs the scan archive, frozen model, split and replay package. |
| <a id="task-1-3"></a>[1.3 Predict microscopy patch choices](tasks/1.3/#reproduction) | Package | The chronological comparison runner is external. Preserve trace order and the observed prefix. |
| <a id="task-1-4"></a>[1.4 Molecular structure from AFM](tasks/1.4/#reproduction) | Inputs | Restore the experimental archive before running structure14.py in its original layout. |
| <a id="task-1-5"></a>[1.5 Predict nanoscale light emission](tasks/1.5/#reproduction) | Package | Earlier brightness code is present. The final analysis needs the organizer files and review_run.sh. |
| <a id="task-1-6"></a>[1.6 Align multiscale tomograms](tasks/1.6/#reproduction) | Package | Obtain the multiscale volumes, transforms and follow-up METHODS.md to verify the latest placement assessment. |
| <a id="task-1-7"></a>[1.7 Align X-ray and electron volumes](tasks/1.7/#reproduction) | Package | The volume archive, controls and final REPLAY.md are separate. Treat placements as unresolved. |
| <a id="task-1-8"></a>[1.8 Rank segmentation quality](tasks/1.8/#reproduction) | Package | The scripts here cover earlier rankings. Obtain the final scorer, ordered exports, source masks and REPLAY.md. Hidden labels remain unavailable. |
| <a id="task-1-9"></a>[1.9 TEM focus and diffraction](tasks/1.9/#reproduction) | Inputs | The external TEM kit supplies score_analysis.py. Local truth and saved predictions must match. |
| <a id="task-1-10"></a>[1.10 Sample, instrument or beam?](tasks/1.10/#reproduction) | Package | The probe requires the labeled subset and kit. The exact Guard implementation is missing. |
| <a id="task-1-11"></a>[1.11 Lung basement membrane segmentation](tasks/1.11/#reproduction) | Evidence | Inspect the saved ensemble and measurement tables. These do not recreate training. |
| <a id="task-1-12"></a>[1.12 Grade silicon AFM scans](tasks/1.12/#reproduction) | Package | The silicon solution has its own instructions. The latest review needs its run bundle and permitted native scans. |
| <a id="task-1-13"></a>[1.13 Segment force spectroscopy maps](tasks/1.13/#reproduction) | Inputs | Use the Nanosurf example package and the clustering settings on the task page. |
| <a id="task-1-14"></a>[1.14 Reconstruct sparse force curves](tasks/1.14/#reproduction) | Inputs | Install the Nanosurf package and examples before running both reconstruction scripts. |
| <a id="task-1-15"></a>[1.15 Detect first contact on force curves](tasks/1.15/#reproduction) | Inputs | Use the matching Nanosurf force curves. Distinguish the threshold and earlier fitted comparison. |
| <a id="task-1-16"></a>[1.16 SPARE low-exposure SEM recovery](tasks/1.16/#reproduction) | Package | The Pattern 1 baseline requires portal inputs. Confirm the submitted revision, frame declaration and Pattern 2 solver separately. |
| <a id="task-1-17"></a>[1.17 Segment grains in oxide films](tasks/1.17/#reproduction) | Inputs | Resolve the local loader path and provide calibrated microscope files before segmentation. |
| <a id="task-1-18"></a>[1.18 Check atomic measurements after denoising](tasks/1.18/#reproduction) | Package | The latest counts need the paired raw and smoothed images, references and follow-up notebook. |
| <a id="task-1-19"></a>[1.19 TileBac membrane image assessment](tasks/1.19/#reproduction) | Package | The annotated review and replay files are external. The measured intervals describe signal visibility only. |
| <a id="task-1-20"></a>[1.20 Measure interatomic distances in STEM](tasks/1.20/#reproduction) | Package | The metrology examples are here. The latest spacing study uses a separate run and matching reference coordinates. |
| <a id="task-1-21"></a>[1.21 Compare agent designs for steel segmentation](tasks/1.21/#reproduction) | Package | Bring the frozen checkpoints, checksum and proxy split from the steel package. The official split remains unresolved. |
| <a id="task-1-22"></a>[1.22 Rank features across microscopy channels](tasks/1.22/#reproduction) | Inputs | Extract the brass data at the location used by the ranking script. |
| <a id="task-1-23"></a>[1.23 Estimate displacement and strain faster](tasks/1.23/#reproduction) | Inputs | Restore the paired images and distinguish round-trip error from the separate reference test. |
| <a id="task-1-24"></a>[1.24 Track MoS₂ defects across voltages](tasks/1.24/#reproduction) | Package | Earlier tracking methods are present. The final curves need the four-sweep scan inventory and run package. |
| <a id="task-1-25"></a>[1.25 Locate defects from sparse STEM samples](tasks/1.25/#reproduction) | Package | The direct detector README describes an earlier comparison. Obtain the final masks, checkpoints and notebook for the latest scores. |
| <a id="task-1-26"></a>[1.26 Viral attachment](tasks/1.26/#reproduction) | Checked | Run `python3 -B results/score-check/check.py` for the printed aggregate table only. |
| <a id="task-2-1"></a>[2.1 Ferroelectric domain motion](tasks/2.1/#reproduction) | Package | Use the native frame series, calibration and native-run package for the latest motion results. |
| <a id="task-2-2"></a>[2.2 Graphene interaction model](tasks/2.2/#reproduction) | Inputs | Supply the organizer coordinate array to the physics baseline. |
| <a id="task-2-3"></a>[2.3 Match graphene cascades](tasks/2.3/#reproduction) | Package | The cascade README covers the original public release. The replacement roster and final blind CSV generator require the later run. |
| <a id="task-2-4"></a>[2.4 Recover microscope column geometry](tasks/2.4/#reproduction) | Inputs | Use the matching column simulator and scorer with the declared submission JSON and seed. |
| <a id="task-2-5"></a>[2.5 Fast TEM image simulation](tasks/2.5/#reproduction) | Package | Only reports and data notes are present. Supply the generator, organizer simulator, scoring code and matching specimen roster. |
| <a id="task-2-6"></a>[2.6 Learn symmetry-aware image features](tasks/2.6/#reproduction) | Package | Earlier transfer code is here. The latest image and movie comparisons use a separate run with generator extensions. |
| <a id="task-2-7"></a>[2.7 Simulate AFM scanning](tasks/2.7/#reproduction) | Inputs | Match the AFM simulation setup and reference before interpreting the later comparison. |
| <a id="task-2-8"></a>[2.8 Recover crystals from STEM](tasks/2.8/#reproduction) | Inputs | Supply the training parquet and run preparation, fitting and scoring in sequence. |
| <a id="task-2-9"></a>[2.9 Laser pulse heating in TEM](tasks/2.9/#reproduction) | Inputs | Read the saved tables or restore the verified heat starter before recomputing. |
| <a id="task-2-10"></a>[2.10 Simulate thermal drift in AFM](tasks/2.10/#reproduction) | Inputs | Use matching thermal drift inputs. The original comparison and later two-lag analysis use different settings. |
| <a id="task-2-11"></a>[2.11 Single-bond kinetics](tasks/2.11/#reproduction) | Checked | Run `python3 -B results/score-check/check.py` for the printed pooled arithmetic only. |
| <a id="task-3-1"></a>[3.1 Tune AC-mode AFM imaging](tasks/3.1/#reproduction) | Example | The local smoke test uses synthetic scan lines. The hosted score needs the original service. |
| <a id="task-3-2"></a>[3.2 Find defects in a simulated SEM](tasks/3.2/#reproduction) | Service | The task inventory documents practice episodes. The hosted environment is needed for execution. |
| <a id="task-3-3"></a>[3.3 Measure features in a simulated SEM](tasks/3.3/#reproduction) | Service | The request examples and tolerances do not recreate the measurement service. |
| <a id="task-3-4"></a>[3.4 RAINBOT color calibration](tasks/3.4/#reproduction) | Example | The color example is synthetic. The organizer calibration is missing. |
| <a id="task-3-5"></a>[3.5 Map tip and surface interaction energy](tasks/3.5/#reproduction) | Inputs | Supply the COPC HDF5 input and the listed Python libraries. |
| <a id="task-3-6"></a>[3.6 Estimate nanotube diameter distributions](tasks/3.6/#reproduction) | Inputs | Use the pinned nanotube kit, its scorer and an empty output directory. |
| <a id="task-3-7"></a>[3.7 Calibrate a simulated TEM instrument](tasks/3.7/#reproduction) | Example | Local instruments are synthetic. Recover the evaluation environment for mystery cases. |
| <a id="task-3-8"></a>[3.8 Automate TEM focus and probe correction](tasks/3.8/#reproduction) | Checked | Run `python3 -B research/replay-1217/check.py` for saved episodes. Full simulation requires the listed evaluator revisions. |
| <a id="task-3-9"></a>[3.9 Audit TEM-view physics](tasks/3.9/#reproduction) | Evidence | The archived defocus and thickness comparisons require matching simulation conditions for a new run. |
| <a id="task-3-10"></a>[3.10 Detect probe wear during scanning](tasks/3.10/#reproduction) | Inputs | Match the validation manifest and penalty definition to the saved review. |
| <a id="task-3-11"></a>[3.11 Find nanoparticles and align a zone axis](tasks/3.11/#reproduction) | Inputs | A running TEM twin and the sample and seed list are required for new logs. |
| <a id="task-3-12"></a>[3.12 Screenshot-only microscope control](tasks/3.12/#reproduction) | Inputs | The GUI evaluator needs an isolated display and matching placements. |
| <a id="task-3-13"></a>[3.13 Reusable microscopy skills](tasks/3.13/#reproduction) | Checked | Run `python3 -B research/replay_1217.py` for archived outcomes. This does not start the simulator. |
| <a id="task-3-14"></a>[3.14 Novelty or imaging artifact](tasks/3.14/#reproduction) | Example | Use the synthetic strength sweep. It cannot establish physical accuracy. |
| <a id="task-3-15"></a>[3.15 Faster WaveMode imaging](tasks/3.15/#reproduction) | Example | Use the shared Nanosurf example for speed comparisons in arbitrary units. |
| <a id="task-3-16"></a>[3.16 Locate the AFM tip](tasks/3.16/#reproduction) | Example | The shared Nanosurf example checks a simulated contact task. |
| <a id="task-3-17"></a>[3.17 Navigate vertical AFM surfaces](tasks/3.17/#reproduction) | Example | The shared Nanosurf example checks simulated wall geometry. |
| <a id="task-3-18"></a>[3.18 AtomFab fabrication policy](tasks/3.18/#reproduction) | Inputs | Match the AtomFab environment, target and seed to the notebook and archived run. |
| <a id="task-3-19"></a>[3.19 When to stop SEM imaging](tasks/3.19/#reproduction) | Checked | Run `python3 -B research/stability_1217.py` for the retrospective single-view comparison only. |
| <a id="task-3-20"></a>[3.20 Reliable holographic phase measurements](tasks/3.20/#reproduction) | Package | Earlier reliability code is present. The final notebook, experimental data and decision traces are separate. |
| <a id="task-3-21"></a>[3.21 TwinLitho dose optimization](tasks/3.21/#reproduction) | Inputs | Match the TwinLitho evaluation splits and calibration cost before comparing saved summaries. |
| <a id="task-3-22"></a>[3.22 Browser-based virtual TEM agent](tasks/3.22/#reproduction) | Package | The offline guard is an earlier version. The final comparison needs the simulator setup, action logs, recordings and RUN.md. |
| <a id="task-3-23"></a>[3.23 SEM all-in-focus surfaces and 3D models](tasks/3.23/#reproduction) | Evidence | The evaluation notes cover particular seeds. Full matched logs are needed for direct comparison. |
| <a id="task-3-24"></a>[3.24 SEM resolution, sampling and dose](tasks/3.24/#reproduction) | Evidence | Use the reported task groups and pinned evaluation conditions. The independent single-estimate check has narrower scope. |
| <a id="task-3-25"></a>[3.25 SEM autofocus and astigmatism](tasks/3.25/#reproduction) | Inputs | Restore the original focus volumes and preserve the start positions and acquisition budget. |
