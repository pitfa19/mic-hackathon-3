# BASELINE (data-access-a), 2026-12-14, MacBook Air M5, 10 cores, 24 GB, CPU only

## 1.17 Grain segmentation HfO2 / SDM (SKKU): RUNS
- Data IS available now, inside the linked repo itself (the "link to be confirmed" text is stale): https://github.com/yunseokAFM/Machine-Learning-for-Microscopy-Hackathon-3 , 22 MB clone, pushed 2026-11-27.
- Content: 3 compositions (HZO, HfO2, ZrO2) x 3 positions x 4 channels = 36 Park Systems TIFFs, 256x256 px, 0.5 x 0.5 um (1.953 nm/px). Channels: Z Height (flattened), Aux4 = SDM amplitude, Aux5 = SDM phase, KPFM potential.
- Mismatches with the task text: no error-signal (deflection) channel, KPFM instead. No PFM folders. No "processing conditions" metadata beyond composition. No grain labels, no ground truth.
- Loader caveat: the plain TIFF image is an 8-bit palette preview. Real float32 data sits in private tag 50434, header in tag 50435 (parsed in `park.py`, preview-vs-data correlation printed 0.989).
- Command: `.venv/bin/python -I seg117.py` (gaussian sigma 1.5 px, local-maxima markers min_distance 3, space-filling watershed). Wall: 0.42 s compute, 8 s first run incl. imports.
- Printed, mean over 3 positions (grains per 0.25 um2 frame, mean area nm2, mean equivalent diameter nm):
  - HZO: topo 212.0 / 1179.5 / 36.97 ; SDM amp (maxima) 414.0 / 606.2 / 26.44
  - HfO2: topo 205.3 / 1225.9 / 37.59 ; SDM amp 436.7 / 572.7 / 25.84
  - ZrO2: topo 222.7 / 1124.8 / 36.17 ; SDM amp 390.0 / 643.3 / 27.29
- These numbers are NOT validated grain sizes. `sweep117.py` (HZO P1) printed grain count vs sigma 1.0/1.5/2.0/3.0/4.0: topo 244/215/191/152/119, SDM amp 521/400/313/214/156, and a phase-randomized surrogate of the same image gives 279/233/196/145/112 and 596/443/331/207/143. So the count follows the filter scale and the power spectrum, a noise image gives about the same count. Mean area is frame area / count by construction.
- Scoring: no metric, no labels. Judged on method + channel comparison + grain-size distributions across compositions.
- Estimate (not measured): 6 to 10 h to a demo for 3 people. Hard part is a defensible boundary criterion without ground truth, not compute.
- Verdict: data in hand, trivially cheap, but unscored and the naive baseline is not distinguishable from noise.

## 1.1 NanoMEGAS | Experimental aspirin diffraction

Peak detection ran on the entire stack. These are candidate spots, with no validation of indexing or a/c ambiguity resolution. The script's 255 saturation check is inapplicable to uint32 data.

From data-access-a run `/usr/bin/time -p .venv/bin/python peaks11.py`. Wall 34.32 s including startup.

```
n_frames 664
shape (512, 512) dtype uint32 pages 1
spots/frame: mean 192.5 median 158 p10 116 p90 232 min 0 max 2104
frames with >=5 spots: 663 of 664
frames with >=10 spots: 663 of 664
frames with >=20 spots: 663 of 664
frames with >=40 spots: 662 of 664
centre row mean 251.7 sd 28.9 ; col mean 250.8 sd 31.3
frames with saturated max (255): 0 ; max of max 160717
spot |g| [1/A]: p5 0.230 median 0.549 p95 1.271 max 2.329 -> d-spacing at p95 0.79 A, at max 0.43 A
total spots 127788 wall_s 34.1
```

## 1.4 Yale/BNL | Experimental AFM

The baseline retrieves a known image stack from another slice. It uses experimental frequency maps in d14/unz, with alternating sorted slices for templates and queries. Bandpass filtering and rotation search precede correlation. Adjacent slices share the same specimen and imaging conditions. Accuracy measures stack recognition only. Atom identities and connectivity remain untested. The ppafm example was unnecessary.

`/usr/bin/time -p .venv/bin/python structure14.py` took 0.39 s.

```
H2Pc correct 12 queries 13
PTCDA correct 7 queries 7
TOAT-Cl-2Br correct 9 queries 10
TOAT_exp correct 5 queries 5
meteorite0 correct 2 queries 3
meteorite1 correct 11 queries 11
meteorite2 correct 4 queries 8
stack retrieval 50 / 57 accuracy 0.8772
```

## 1.16 SPARE | Historical synthetic baseline

The later [team task record](../../tasks/1.16-fabijan/README.md) covers the organizer portal, real Pattern 1 result and current scoring rules.

The public link in central/1.16_README.md returned 404 on 2026-12-14. The README names the acquiring lab without a separate dataset URL. A private repository could also return 404.

```sh
/usr/bin/time -p curl -sSL -o /dev/null -w '%{http_code} %{url_effective}\n' https://github.com/AiSciA-Informatics/spare-sem-challenge
# 404 https://github.com/AiSciA-Informatics/spare-sem-challenge
# real 0.52
/usr/bin/time -p curl -sSL -w '%{http_code}\n' https://api.github.com/repos/AiSciA-Informatics/spare-sem-challenge | head
# "message": "Not Found"
# "status": "404"
# 404
# real 0.35
```

Averaging and smoothing recover noisy sinusoidal stripes. Residuals against a median template with known period locate contrast reversals. PSNR measures reconstruction fidelity against the clean image. Dice and IoU measure overlap with the simulated defect mask. No beam current model or real SEM evaluation.

`/usr/bin/time -p .venv/bin/python spare16.py` took 0.15 s.

```
synthetic frames 4 PSNR dB single 13.2063 denoised 28.1983
defect Dice 0.9095 IoU 0.8341
```
