# 3.23 SEM S2: in focus everywhere, with a height map (tin balls; silk paper by tilt stereo)

**Status: delivered.** Tin balls S2-a 0.435, S2-b 0.518; silk paper by tilt stereo + a learned completion S2-c 0.037, S2-d 0.027 (9–14× the example; still far below the tin balls).

**Tool:** `s2_tool.py` (`S2Tool.run_tin`; paper: `S2Tool.run_paper_stereo`, the first focus-only `run_paper` kept for
reference) with `spheres.py`, `dff.py`, `stereo.py`, `paper_feat.py`, `paper_net.py`, `paper_refine.py`. **Evaluation:**
`eval_s2.py` on the official harness (option B) with the official `mlm3.sem.score.score_s2`.
Score = in-focus fraction × 1/(1 + height RMS/100 nm) × 1/(1 + t/600 s).

## Results (seeds 1–5, `eval_final_a.log`, `eval_final_b.log`, `eval_paper_stereo_c2.log`, `eval_paper_stereo_d.log`)

| task | seed 1 | 2 | 3 | 4 | 5 | **mean** | height RMS | in-focus | instrument time | frames |
|---|---|---|---|---|---|---|---|---|---|---|
| S2-a tin, 15 kV, 25 nm | 0.531 | 0.479 | 0.352 | 0.408 | 0.404 | **0.435** | 86–179 nm | 0.998–1.000 | 6–14 s | 3–8 |
| S2-b tin, 5 kV, 15 nm | 0.557 | 0.501 | 0.482 | 0.439 | 0.610 | **0.518** | 61–121 nm | 0.999–1.000 | 11–18 s | 5–10 |
| S2-c paper, 15 kV, 200 nm | 0.039 | 0.036 | 0.036 | 0.037 | 0.037 | **0.037** | 2.38–2.57 µm | 0.981–0.995 | 15–16 s | 5–6 |
| S2-d paper, 5 kV, 50 nm | 0.035 | 0.032 | 0.028 | 0.026 | 0.015 | **0.027** | 2.28–4.99 µm | 0.80–0.92 | 32–35 s | 20–22 |

Mean over the four S2 tasks: **0.254** against **0.056** for the example notebook. On the paper, the example's stack
(`baseline.py`, seed 1) scores S2-c 0.004 and S2-d 0.002, and our first focus-only `run_paper` S2-c 0.003 and S2-d 0.001
(`eval_paper_repro.log`, reproduced 17 Dec). Paper frames count the tilted frames (2 for S2-c, 6 smaller ones for S2-d).

The example notebook's focus stack (`baseline.py`) on seed 1 scores S2-a 0.110 (RMS 735 nm), S2-b 0.106 (710 nm),
S2-c 0.004, S2-d 0.002.

![heights](s2_heights.png)

## Key observation: on tin balls, the height error is the score, and depth from focus cannot fix it

Almost every pixel is in focus with any reasonable stack (in-focus ≈ 0.99), so **the height RMS decides the score**: 100 nm
halves it. Depth from focus (DFF) has an unavoidable trade-off. Small windows are noisy; windows large enough to be
stable blur the balls into the substrate. We measured 500–2000 nm RMS for the best DFF settings on cached stacks
(`dff.py`), and DFF never sees the tops of balls that the stack does not reach.

The twin's balls are **solid spheres resting on a flat substrate**: the README says so, and we checked it against
practice-seed truth. The substrate is a plane to 8.7 nm, and the tops of isolated balls sit at 1.8–2.0 × their
apparent radius. So the height map follows from **2-D geometry plus one plane**:

1. **Coarse focus sweep** (fast 512×384 frames over −12…+20 µm) → WD of the substrate, the bulk of the field.
   It finds the hidden read-back offset (−4 to +4 µm on the seeds we looked at) with no truth.
2. **Short full-resolution stack** around the substrate, step 0.4 × DOF, extended upwards until the highest visible
   point predicted by step 3 on the substrate frame is covered: 3–8 frames, 6–15 s of instrument time.
3. **All-in-focus fusion** (per-pixel sharpest frame), **tin segmentation** (Otsu × 0.85), **inscribed disks** from
   distance-transform peaks (radius and centre of each ball; ridge maxima inside a larger disk are dropped).
   Balls **cut by the field edge** are fitted from their visible arc: a RANSAC circle, trimmed of attached
   particles, accepted only if its visible disk is ≥93 % tin. The centre may lie outside the field: a 5.6 µm ball whose top is
   off-field is rendered correctly from its arc.
4. Height = plane + max over balls of R + √(R² − r²). The **plane** comes from a robust fit of
   (DFF height − window-averaged sphere relief) over the whole field.
5. Every pixel's **WD** = the recorded frame nearest its height (all within the depth of field).

Progress on the hardest cached cases (height RMS, nm):

| change | S2-a/1 | S2-a/3 | S2-a/5 | S2-b/3 |
|---|---|---|---|---|
| depth from focus (best window) | 503 | – | 684 | 2090 |
| spheres, inscribed disks only | 90 | 178 | 942 | 1187 |
| + circle fit to edge balls (trimmed) | 90 | 178 | 134 | 1187 |
| + RANSAC arc + tin-coverage guard (final) | 92 | 178 | 142 | 121 |

## Sphere fitting vs focus selection on identical frames (`ablate.py`, task test 1, 17 Dec)

**Setup:**
* One acquisition per task and seed with the final tool, so the frames and the instrument time are identical. The
  final scores reproduce `eval_final_*.log` exactly (S2-a 0.435, S2-b 0.518).
* Three height maps from that one stack:
  * **sphere**: plane plus resting-sphere relief, as submitted;
  * **dff**: depth from focus, window 31 with Gaussian peak interpolation;
  * **plane**: the fitted substrate plane alone.
* Three per-pixel focus (WD) maps:
  * **nearest**: the frame nearest the sphere height, as submitted;
  * **sharp**: the per-pixel sharpest frame, from the fusion step;
  * **dffnear**: the frame nearest the DFF height.
* All 9 pairs are scored with the official `score_s2` on the same session.

Means over seeds 1–5:

| height map | focus map | S2-a score | S2-b score | height RMS (a / b) | in-focus (a / b) |
|---|---|---:|---:|---:|---:|
| **sphere** | **nearest (submitted)** | **0.435** | **0.518** | 131 / 91 nm | 0.999 / 0.999 |
| sphere | sharp | 0.409 | 0.479 | 131 / 91 | 0.937 / 0.921 |
| sphere | dffnear | 0.426 | 0.495 | 131 / 91 | 0.977 / 0.952 |
| dff | nearest | 0.117 | 0.159 | 772 / 680 | 0.999 / 0.999 |
| dff | sharp | 0.110 | 0.149 | 772 / 680 | 0.937 / 0.921 |
| plane | nearest | 0.088 | 0.114 | 1206 / 1102 | 0.999 / 0.999 |

**The two parts separate cleanly, and the sphere fit carries almost all of the gain:**
* **Height (sphere fitting): ×3.3–3.7.** With the same frames and focus choice, swapping DFF heights for the sphere
  model raises S2-a from 0.117 to 0.435 and S2-b from 0.159 to 0.518. The RMS falls from 680–772 nm to 91–131 nm.
  DFF is only modestly better than a bare plane.
* **Focus selection: +6–8 %.** With the same sphere heights, choosing each pixel's frame from the model height
  instead of the sharpest frame lifts in-focus from 0.92–0.94 to 0.999. The score goes from 0.409 to 0.435 (S2-a)
  and from 0.479 to 0.518 (S2-b).
  * The per-pixel sharpest frame misses on flat, textureless substrate and at ball rims (worst seed 0.88).
  * The model height is never wrong by more than the depth of field.
* **The two effects multiply, as the score formula says** (score ∝ in-focus × 1/(1 + RMS/100 nm)). So the part to
  improve next is the height RMS: the field-edge slivers and stacked balls listed under failure modes.
* The same focus ranking holds with DFF heights (nearest > dffnear > sharp). Better focus selection can't rescue
  bad heights.

## Silk paper: height from a stage tilt, completed by a network trained on practice seeds (17 Dec)

**Why focus fails.** At 98 nm pixels and a ~36 µm depth of field (S2-c) the image barely changes through focus; every
depth-from-focus variant was worse than a constant height (22 µm RMS). The fibres' tops are smooth cylinders and the
tape below is textureless, so there is little to judge focus on anyway.

**Tilt stereo.** The S2 field sits on the tilt pivot (the centre of the stub surface). A point at height z, seen at
stage tilt T, moves along the stage y axis by z sin T (plus y(cos T − 1)). We checked this against the truth (`world_nm`
of tilted frames): the residual is 2 nm. After resampling both frames on a grid along the stage axes (scan angle from
`image_angle_deg`) and scaling the tilted frame by 1/cos T, the pair is rectified: the disparity is z tan T, an
**absolute** height from the stub surface. At 8° one pixel of disparity is 0.7 µm (S2-c).

* The stage tilts from −4° to 70° (asking for −8° gives −4°). We use **+8° and −4°**, so occlusions fall on both sides.
* **Semi-global matching alone does not work:** RMS 19 µm on seed 1. Only the fibre silhouettes carry disparity. The
  tape is pure noise at this scale (frame-to-frame correlation 0.006 per pixel), so the matcher gives it the fibres'
  disparity. Fibre tops are matched fronto-parallel to their edges (median −2 µm, one radius too low). Averaging 5
  frames for more signal changed little.
* **The fibres are cylinders: we learned the completion instead of fitting it.** A U-Net (`paper_net.py`) takes the
  image and the two stereo height maps with their validity, at 196 nm (S2-c) or 98 nm (S2-d). It is trained with an
  offset-free squared error on practice seeds **101–140 (S2-c) and 101–116 (S2-d)**, collected on the harness
  (`collect_train.py`; the challenge invites training data from the microscope). It fills fibre tops and pores from
  their context.
  * Its output level is tied to the stereo heights (median over the matched pixels).
  * A second, shallow U-Net at full resolution (`paper_refine.py`) sharpens the steps at the silhouettes: S2-c
    held-out RMS 2.7–3.2 → 2.35–2.86 µm, S2-d 3.82–3.93 → 3.72–3.85 µm.
* **In focus:** frames at tilt 0 every 0.7 DOF over the measured relief; each pixel takes the frame nearest its height.
  The hidden read-back offset of the WD is the median of (depth from focus − height) over confident pixels.
  * In-focus with that offset vs none: S2-c 0.98–0.995 (no offset 0.967–0.992: lower on 3 of 5 seeds); S2-d 0.80–0.92 (none 0.38–0.88).
  * A sharpness-maximising offset (`sharp_offset`) is logged as a diagnostic. It fails on S2-c (0.73–0.90) and is
    within ±0.02 of the median on S2-d. We kept the median, chosen before the run.
* **Instrument time:** 15–16 s for S2-c (2 tilted + 3–4 tilt-0 frames, ~7 s of stage moves); 32–35 s for S2-d
  (6 tilted frames at 1024 × 768, 14–16 tilt-0 frames).

| S2-c, seed 1 | height RMS | score |
|---|---:|---:|
| focus stack, first `run_paper` | 23.8 µm | 0.003 |
| stereo (semi-global matching) only, offline | 19 µm | – |
| stereo + U-Net (coarse, 196 nm), official | 2.45 µm | 0.038 |
| + full-resolution refinement, steps of 0.7 DOF, official | 2.38 µm | 0.039 |

**Where the paper error is now** (S2-c seed 1, coarse model): 84 % of the squared error is in the 18 % of pixels within
4 px of a height step (RMS 5.3 µm there, 1.1 µm elsewhere). The refinement removes only a little of it.
* The S2-d model has seen only 16 fields, and seed 5 (RMS 5.0 µm) is its weak case. S2-d also loses 8–20 % of its
  score to in-focus: its depth of field is ±3.5 µm, so every height error above ~3 µm costs focus as well.
* Next: more S2-d training fields, a third view (stage rotation 90°, for fibres parallel to the tilt's disparity), and
  a full-resolution model trained end to end.

## Failure modes

* A ball whose visible part is a sliver in a corner, merged with a neighbour (S2-a/3: 30×40 px of a ball with a 7.5 µm top),
  is underestimated by up to 5 µm on those pixels. Those few pixels carry 40 % of the squared error of that seed.
* Balls sitting on other balls, or partly sunk, break the resting-sphere assumption. A per-ball check of the model against
  DFF inside large balls would catch them; not done.
* **Silk paper (S2-c, S2-d)**: the height error at fibre silhouettes (steps of 10–60 µm) dominates; see the section
  above. Depth from focus alone stays worse than a constant height.

## Reproduce

```bash
cd t3.23 && source ../.venv/bin/activate
python eval_s2.py S2-a,S2-b 1,2,3,4,5        # final tool, official scorer
python baseline.py S2-a,S2-b,S2-c,S2-d 1     # the example notebook's stack
python ablate.py S2-a,S2-b 1,2,3,4,5         # height x focus ablation on identical frames (~25 min)
# silk paper: training data (practice seeds 101+), models, official evaluation
python collect_train.py S2-c 101 140                                 # ~30 s per seed
python collect_train.py S2-d 101 116 8,-4 10,30,50 3 1024            # ~2.5 min per seed
python make_feat.py S2-c && python paper_net.py S2-c 24 && python paper_refine.py S2-c 12
python make_feat.py S2-d && python paper_net.py S2-d 16 && python paper_refine.py S2-d 8
python eval_s2.py S2-c,S2-d 1,2,3,4,5 --stereo --step_dof=0.7 -v
python collect.py S2-a 5 3 1.0 && python figure.py   # cached practice stacks (truth) and the figure
```
The depth of field passed to the tool comes from the column model (`TwinColumn`), as in the example notebook. It is a
property of the column, not of the specimen. Everything else uses images and SmartSEM read-backs only.
