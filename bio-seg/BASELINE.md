# bio-seg feasibility baselines (1.8, 1.19, 1.11)

Measured 2026-12-14 on an Apple M5 laptop, 24 GB RAM, MPS. Every number below was printed by the command shown.
Work dir: `/Users/fabijanpitlovic/Documents/mic-hackathon-3/bio-seg/`, venv `.venv` (Python 3.12, uv).
Downloaded in total: about 1.23 GB (lamella zip 1.07 GB, TileBac 139 MB, NOMAD 13 MB). No logins, no tokens.

## 1.8 Segmentation Quality Assessment Without Ground Truth: RUNS

Command: `.venv/bin/python -I scripts/lamella_baseline.py dl_lamella` (86 s wall, CPU only).

Plain result: the simplest heuristics pick the proofread mask 43% of the time, chance is 25%.

| heuristic (pick argmax, key.csv not used) | accuracy | 95% CI |
|---|---|---|
| class_intensity_homog (lowest within-class grey variance) | 0.432 (73/169) | +-0.075 |
| fewest_components | 0.414 (70/169) | +-0.074 |
| consensus_max (most agreement with other 3) | 0.337 (57/169) | +-0.071 |
| shortest_boundary | 0.166 (28/169) | +-0.056 |
| edge_align_max (image gradient on label borders) | 0.160 (27/169) | +-0.055 |
| consensus_min (outlier) | 0.154 (26/169) | +-0.054 |

Chance rate 0.250 (169 images, exactly 4 candidates each, exactly 1 proofread). Choosing the heuristic on one half and
scoring on the other half gives 0.432 held-out (folds 0.405 and 0.459), so the 0.432 is not only selection luck.
Three heuristics score below chance: they pick model_1 most often, so inverting them is itself a signal.

Data: images 1024x1536 uint8, labels uint8 with classes 0 to 4, the 4 "sem-A..D" images per id are byte-identical.
Candidates differ by about 1% of pixels, so the signal is in fine boundary detail. Licence CC BY 4.0.
A second set of 169 images is held back by the organisers for testing.

Other two datasets (listed through HTTP Range on the zip directory, not downloaded):
- Zenodo 24830753 synaptic vesicles cryoET: zip 3.39 GB, 4.04 GB unpacked. 47 image tiffs (3983 MB), 376 segmentation
  tifs (57 MB, 8 per tomogram), 5 ground-truth tiffs (0.8 MB). CC0.
- Zenodo 24831145 placenta synchrotron CT: zip 9.36 GB, 11.6 GB unpacked. 20 image tifs (10739 MB, about 537 MB
  each), 200 segmentation tifs (596 MB, 10 per tomogram), 2 ground-truth tifs (269 MB). CC0.

Starter repo `rosalindfranklininstitute/ML4MicroscopyHackathon3`: README says "Initial Code for the Alignment
challenge". It holds only `hackathon_alignment` (MRC stack registration). Nothing for 1.8. The central repo folder for
1.8 holds only `1.8_README.md`, same text as the brief.

Labels exist: yes for lamella (full key), 5 of 47 and 2 of 20 for the 3D sets. Hardware: laptop is enough for
lamella. The CT set needs about 12 GB disk and chunked reading.
Hours to demo (estimate): 4 to 6 h for a learned ranker with cross-validation on lamella plus error maps, 10 to 14 h
to add one 3D set.
Verdict: strong candidate. Clear metric, full key, baseline leaves a large measurable gap (0.43 against 1.0).

## 1.19 TileBac bacterial cell envelope integrity: RUNS

Command: `.venv/bin/python scripts/tilebac_infer.py "dl_tilebac/ds/annotated/640p-COCO/BCET Montage 2048-Tile.v9i.coco-segmentation/test" dl_tilebac/640-YOLOv11-ULDM/640-YOLOv11-ULDM.pt 52`
(9 s wall in total, 4.9 s for inference on 52 tiles, MPS). Overlay saved to `tilebac_pred_overlay.png`.

Plain result: the pretrained YOLOv11 finds the inner-membrane region well on the authors' 52 test tiles.
- pixel IoU IM: 0.866
- pixel IoU OM, class against class: 0.065
- pixel IoU OM ring (annotated OM minus IM, against predicted OM): 0.456
- pixel IoU OM enclosed (predicted IM or OM, against annotated OM): 0.868

Finding: the annotations are filled regions (OM contains IM), but this model outputs OM as a thin ring around IM
(median predicted area 995 px against 19195 px annotated). Any break metric must handle that mismatch first.
Not verified: whether these 52 tiles were excluded from the model's training.

https://huggingface.co/LynnMass, all public, not gated, downloaded with `token=False`:
- Datasets: `tilebac-ULDM-benchmark-dataset` 25.5 GB (13816 files, annotated part about 2.1 GB as COCO json and YOLO
  txt at 640, 1024 and 2048 px, splits 816/18/52), `tilebac-ULDM-tiles` 57.8 GB, `tilebac-stitched-montage` 9.5 GB,
  `tilebac-flag-dataset` 454 GB (annotated flagella part about 4 GB).
- Models at 640 and 1024 px: YOLOv11 6.0 MB, YOLO26 6.6 MB, U-Net 126 MB (plain state dict, 156 keys, 2 output
  channels, needs the model class from the code repo), Detectron2 351 MB, SAM3 10.1 GB each (6 SAM3 variants).
- Licence: MIT on datasets and models, SAM3 under the SAM licence. Mismatch: the Roboflow `data.yaml` inside the
  dataset says CC BY 4.0.
- Code: `github.com/Lynnicia/TileBac-ultralow-dose-montage-tiles` (MIT, 20 MB) with `unified_evaluation/` scripts and
  `tilebac_benchmark.ipynb`.

Labels exist: yes for IM and OM regions (categories are only `bacteria-q6d7`, IM, OM). No labels for membrane
breaks, which is the actual target, so accuracy of break detection has no provided ground truth.
Hardware: laptop is enough for YOLO, U-Net and Detectron2. SAM3 needs a GPU server and a 10 GB download.
Hours to demo (estimate): 6 to 10 h for break count and missing length from predicted contours with overlays. Proving
the breaks are real needs synthetic breaks or expert review.
Verdict: runs in minutes and is easy to build on, but the headline output has no ground truth to score against.

## 1.11 AI-Powered Basement Membrane Segmentation: PARTIAL (data opens, labels are few, no model run)

Commands: `.venv/bin/python scripts/nomad_ls.py > nomad_listing.txt` (full file list) and
`.venv/bin/python -I scripts/nomad_check.py dl_nomad/Os80_IIb_05_Basallamina.nxs dl_nomad/Os80_IIb_05_Basallamina.tif`
(0.08 s). Printed: `nxs image (2048, 2048) uint8 has_mask True`, `mask ... unique [0 1] marked_px 61658 frac_pct 1.47`,
`tif (2099, 2048, 3) uint8`.

Access: the project page is a JavaScript app, but the API works without login:
`https://nomad.physik.hu-berlin.de/backend/api/v1/uploads/NE1mfyAZTMGXYMzBg_bhCQ/rawdir/` (list) and `.../raw/<path>`
(download). Upload is `published: False` with `viewer_groups: ['all']`, licence CC BY 4.0. Total 773 MB, 139 files.

Files:
- `TEM_TIF_files` 239 MB: 46 plain TEM `.TIF` plus 9 annotated `*_Basallamina.tif` (RGB, annotation drawn in colour).
- `TEM_nxs_files` 206 MB: 55 NeXus/HDF5 files. The 9 annotated ones hold image in `event1` and a binary mask in
  `event2`. An unannotated one (`Os80_IIb_01.nxs`) printed `events: ['event1', 'instrument']`, so no mask.
- `SBFSEM TIF_Files` 160 MB: 7 slices (0025 to 0031, 4638x4068 per README, 18.9 MB each) plus 1 annotated slice.
- `SEM_nxs_files` 131 MB: 8 files, 1 with `_Basalamina`.
- `example_basallamina.ipynb` (loader plus skeleton thickness example), README, biology background PDF.

Labels exist: yes, but only 9 TEM masks and 1 SBF-SEM mask. All 9 annotated TEM images also exist as plain `.TIF`.
Mask covers 1.47% of pixels in the one checked. The organisers' notebook warns that the image inside the annotated
`.nxs` was made from the coloured TIFF, so the annotation tint leaks into the input. Train on the plain `.TIF` paired
with the mask. The mask width is brush width, not true thickness.
"SBF-SEM volume" is 7 consecutive slices, not a large stack.

Central repo folder `1.11_...` in `KalininGroup/2026_ML_for_Microscopy` holds only `1.11_README.md`, same text as
the brief. The NOMAD README calls the task "1.12".

Hardware: laptop is enough (55 images of 2048 px).
Hours to demo (estimate): 8 to 12 h for a patch U-Net on 9 masks with leave-one-image-out scores plus thickness and
gap metrics. Not measured here.
Verdict: feasible and a good fit for the histology member, but 9 masks make any accuracy claim weak.

## Docs against reality (mismatches)

- 1.8 starter repo is for the alignment challenge, not 1.8.
- 1.19 benchmark README lists `.jpg` files under `all/`. The repo has `.png` there.
- 1.19 dataset card says MIT, the Roboflow `data.yaml` inside it says CC BY 4.0.
- 1.19 OM annotation (filled region) and YOLOv11 OM output (ring) do not match.
- 1.11 brief promises "SBF-SEM volumes". There are 7 slices and 1 mask.
