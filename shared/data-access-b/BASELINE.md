# Experimental baselines | 2026-12-14

Run from data-access-b. Wall times include imports and exclude downloads. Task IDs follow ../_brief/problems.md.

## 1.11 Lung basement membranes

The training-fold threshold beat the short U-Net run. Three folds held out whole images. Dice and intersection over union (IoU) measure membrane mask overlap at full resolution. The time limit makes training iterations variable.

`/usr/bin/time -p .venv/bin/python -I scripts/bm_unet_cv.py dl_nomad 8` took 37.17 s.

```
device mps | images 9 | full (2048, 2048) | train res (1024, 1024) | membrane frac mean 2.24%
U-Net (plain TIF input)    mean Dice 0.022 (sd 0.029, min 0.000, max 0.082) | mean IoU 0.011
intensity threshold        mean Dice 0.077 (sd 0.038, min 0.031, max 0.133) | mean IoU 0.040
all-foreground             mean Dice 0.044 (sd 0.023, min 0.017, max 0.080) | mean IoU 0.022
all-background             mean Dice 0.000 | mean IoU 0.000 (no membrane pixel predicted)
wall_s total 36
```

## 1.22 Quantum Design

Brass only. From the extracted brass archive inside dl_qd/qd.zip, rank complete tiles by summed contrast ranks in secondary electron and backscatter composition images. Evaluate against withheld elemental maps using within-tile variability of Zn/(Cu+Zn) signal. Lift compares the selected mean to all eligible tiles. This measures enrichment for heterogeneous regions in one field. Polymer and wire remain untested.

`/usr/bin/time -p .venv/bin/python scripts/rank22.py` took 0.36 s.

```
brass tiles 380 budget 40 Spearman 0.20931
Zn fraction SD selected 0.010595 all 0.008190 lift 1.2937x
top 5 centers (x,y) px [(475, 175), (475, 225), (475, 125), (425, 275), (325, 375)]
```

## 1.23 Saarland

Pyramidal Lucas-Kanade optical flow tracked a grid on both reference/load pairs. Forward-backward error measures return distance over successful bidirectional tracks before filtering. It cannot establish absolute accuracy against conventional DIC. Tracks returning less than one pixel away feed the displacement gradients. The NPZ files contain grid coordinates, displacement vectors and normal strain components. OpenCV warned about unknown TIFF tag 34118 but decoded both files.

`/usr/bin/time -p .venv/bin/python scripts/strain23.py` took 0.28 s.

```
bmp kept 2230 / 2240 median dx dy px 14.6231 -9.2047 median FB error px 0.0624 median exx eyy -0.001369 -0.007092 seconds 0.0636
tif kept 5430 / 5632 median dx dy px 13.9784 -11.9537 median FB error px 0.0048 median exx eyy 0.000858 0.000643 seconds 0.1232
```

## 1.24 UC Merced

[Box dataset 1](https://ucmerced.box.com/s/spb7ag52o64ahdscqbahuyvs6evp7nsm/folder/445088233490) allowed direct anonymous downloads. The script includes the public download commands and file IDs. Install with `uv pip install --python .venv/bin/python igor2==0.5.17`. Raw CurrentTrace waves 0042 through 0045 cover two repeated bias settings according to dl_merced/README.md. Phase correlation estimates translation against the first scan. Track the strongest separated contrast extrema there and compare each aligned disk with its surrounding annulus. These are candidates without labels. Correlation dropped slightly on scan 44. A full voltage sweep remains untested.

`/usr/bin/time -p .venv/bin/python scripts/track24.py` took 0.22 s with cached files.

```
reference yx [[167, 165], [70, 85]]
42 dx dy 0.000 -0.000 corr 1.0000 -> 1.0000
 current bg delta nA 0.34588 0.97735 -0.63147
 current bg delta nA 0.43611 0.85805 -0.42194
43 dx dy -1.672 -0.312 corr 0.4306 -> 0.4724
 current bg delta nA 0.35934 0.95142 -0.59207
 current bg delta nA 0.55128 0.84211 -0.29082
44 dx dy -0.784 0.804 corr 0.3212 -> 0.3178
 current bg delta nA 0.16330 0.56978 -0.40648
 current bg delta nA 0.28879 0.52236 -0.23357
45 dx dy 3.757 -0.158 corr 0.3831 -> 0.5626
 current bg delta nA 0.21574 0.52760 -0.31186
 current bg delta nA 0.32208 0.58255 -0.26047
```
