# 3.23 SEM S2: in focus everywhere, with a height map (tin balls; silk paper attempted)

**Status: partial.** Tin balls delivered (S2-a 0.435, S2-b 0.518); the silk-paper case is unsolved (about baseline).

**Tool:** `s2_tool.py` (`S2Tool.run_tin`, `S2Tool.run_paper`) with `spheres.py` and `dff.py`. **Evaluation:**
`eval_s2.py` on the official harness (option B) with the official `mlm3.sem.score.score_s2`.
Score = in-focus fraction × 1/(1 + height RMS/100 nm) × 1/(1 + t/600 s).

## Results (seeds 1–5, `eval_final_a.log`, `eval_final_b.log`)

| task | seed 1 | 2 | 3 | 4 | 5 | **mean** | height RMS | in-focus | instrument time | frames |
|---|---|---|---|---|---|---|---|---|---|---|
| S2-a tin, 15 kV, 25 nm | 0.531 | 0.479 | 0.352 | 0.408 | 0.404 | **0.435** | 86–179 nm | 0.998–1.000 | 6–14 s | 3–8 |
| S2-b tin, 5 kV, 15 nm | 0.557 | 0.501 | 0.482 | 0.439 | 0.610 | **0.518** | 61–121 nm | 0.999–1.000 | 11–18 s | 5–10 |
| S2-c / S2-d paper | – | | | | | ≈0.004 / 0.002 | 20–30 µm | 0.5–0.8 | | |

Mean over the four S2 tasks: **0.24** against **0.056** for the example notebook (paper scored with the example's
stack, `baseline.py`; our `run_paper` did not beat it: S2-c 0.003, S2-d 0.001).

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

## Failure modes

* A ball whose visible part is a sliver in a corner, merged with a neighbour (S2-a/3: 30×40 px of a ball with a 7.5 µm top),
  is underestimated by up to 5 µm on those pixels. Those few pixels carry 40 % of the squared error of that seed.
* Balls sitting on other balls, or partly sunk, break the resting-sphere assumption. A per-ball check of the model against
  DFF inside large balls would catch them; not done.
* **Silk paper (S2-c, S2-d) is unsolved.** At 98 nm pixels and a 36 µm depth of field the image barely changes through
  focus, and every DFF variant we tried is worse than a constant height (22 µm RMS). Even a 3 µm RMS would score
  only ~0.03 there. The paper's fibres are cylinders, so the next step would be the same idea as for the balls
  (segment fibres, fit cylinders, order the layers by occlusion), with DFF only for the layer heights.

## Reproduce

```bash
cd t3.23 && source ../.venv/bin/activate
python eval_s2.py S2-a,S2-b 1,2,3,4,5        # final tool, official scorer
python baseline.py S2-a,S2-b,S2-c,S2-d 1     # the example notebook's stack
python ablate.py S2-a,S2-b 1,2,3,4,5         # height x focus ablation on identical frames (~25 min)
python collect.py S2-a 5 3 1.0 && python figure.py   # cached practice stacks (truth) and the figure
```
The depth of field passed to the tool comes from the column model (`TwinColumn`), as in the example notebook. It is a
property of the column, not of the specimen. Everything else uses images and SmartSEM read-backs only.
