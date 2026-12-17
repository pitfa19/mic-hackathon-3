# 2.2 Graphene interaction model: pixel scale and Si matching (17 Dec 2026)

**Status: in progress.** Done: next tests 1 (pixel scale) and 2 (Si matching across radii). Open: test 3, motion prediction vs persistence on identical links; no force law is claimed.

This covers the board decision ("reconcile the nominal pixel scale with observed carbon pair distances") and next
test 2 (lost and unmatched Si sites across matching radii).

**Data:** the challenge's own `3DStack13-1-coord.npy` (50 frames of C/Si coordinates) and `3DStack13-1-exp.npy`
(the 50 raw 512 × 512 frames), from `repo/2. Physics Discovery/2.2 …/data`.

## 1. The nominal scale is wrong by exactly a factor of 2 (`pixel_scale.py`)

The dataset note says "16 nm FOV on 512 px", which gives **0.3125 Å/px**. At that scale the carbon first-neighbour
peak (9.07 px) would be a **2.83 Å bond**, twice graphene's 1.42 Å. Five measurements of the scale, frame by frame:

| method | uses the coordinates? | median scale (Å/px) | vs nominal |
|---|---|---:|---:|
| raw video, graphene {10-10} reflection (d = 2.130 Å) | **no** | 0.1572 | −49.7 % |
| raw video, graphene {11-20} reflection (d = 1.230 Å) | **no** | 0.1553 | −50.3 % |
| 1st C–C neighbour peak (1.42 Å) | yes | 0.1566 | −49.9 % |
| 2nd neighbour shell (2.46 Å) | yes | 0.1574 | −49.6 % |
| 3rd neighbour shell (2.84 Å) | yes | 0.1598 | −48.9 % |

* **The scale is 0.156 ± 0.001 Å/px,** so the field of view is about **8.0 nm**, not 16 nm.
* Two of the five methods (the Fourier reflections of the raw frames) never touch the extracted coordinates, so this
  is not an artefact of the atom finding. They agree with the coordinate methods to about 1 %.
* **The coordinates are atoms on a honeycomb, not hexagon centres:**
  * the median coordination is 3 neighbours within 1.3 × d₁;
  * the shell ratios are d₂/d₁ = 1.720 (√3 = 1.732) and d₃/d₁ = 1.954 (2).
* **Local bonds agree with the long-range lattice to about 1 %.** At the {11-20} scale, the first-neighbour peak is
  1.409 Å (graphene 1.42) and the second shell 2.428 Å (2.46).
  * The {10-10} and {11-20} rings themselves differ by 1.2 %, so this is the calibration limit.
  * Nothing here points to strain or to a localization bias above ~1 %.
* **Scan distortion is small.** The first-neighbour distance varies with direction by 1.2 % (0.6–1.9 % per frame).
* **Late frames degrade:**
  * the carbon count falls from 2,028 (frame 0) to about 1,350 (frames 45–49);
  * the Fourier rings weaken (frames 42–48 read 0.12–0.15 Å/px);
  * the coordinate-based scale stays at 0.150–0.162.
  * The decile medians drift from 0.1552 to 0.1587 (+2 %), consistent with damage-induced lattice changes, or a small
    magnification drift.

**What this means for the task:**
* The baseline (`task22_graphene_ff.py`) already rescales so that the median first-neighbour distance is 1.42 Å.
  That is **circular**: the fitted equilibrium C–C distance equals 1.42 Å by construction.
* With the Fourier calibration, the bond length becomes a **measurement** (1.409 Å, within the ~1 % calibration
  limit).
* Any pixel-based thresholds set while assuming the nominal scale are off by 2×. In particular, the 4 px matching
  radius used in the motion tests is 0.62 Å, not 1.25 Å.

## 2. Lost and unmatched Si sites across matching radii (`si_matching.py`)

Scale 0.1553 Å/px. The table covers Si sites in frame t that have a Si site within radius r in frame t+1, pooled
over all 49 frame pairs. There are 14–29 Si per frame (median 19).

| radius | Si matched | relabelled as C | nothing there (lost) | Si in t+1 with no Si in t |
|---:|---:|---:|---:|---:|
| 0.3 Å (1.9 px) | 11.9 % | 3.5 % | 84.6 % | 88.2 % |
| 0.5 Å (3.2 px) | 26.2 % | 7.7 % | 66.1 % | 74.1 % |
| **0.62 Å (4 px, the review's radius)** | 35.6 % | 12.5 % | 51.8 % | 64.7 % |
| 0.7 Å (4.5 px), half a bond | 39.4 % | 15.6 % | 45.0 % | 60.8 % |
| 1.0 Å (6.4 px) | 52.9 % | 20.9 % | 26.2 % | 47.3 % |
| 1.4 Å (9.0 px), one bond | 64.2 % | 22.3 % | 13.5 % | 35.6 % |
| 2.0 Å (12.9 px) | 72.7 % | 22.0 % | 5.4 % | 26.7 % |


* **Most Si identities don't persist between frames at any radius that stays inside one atomic site** (≤ 0.7 Å, half
  a bond).
  * Even beyond a full bond, 22 % of Si sites become C at the same place, and a quarter of next-frame Si sites have
    no Si predecessor.
  * So the Si labels flicker (labelling noise, or real substitution events). Position jitter alone can't explain it.
* The review's "49/178 silicon sites survived matching" (28 %) at 4 px fits the 35.6 % matched here.
* **Consequence:** a motion or force-law test on Si links mostly measures label and matching noise. A larger radius
  doesn't fix it: beyond ~0.7 Å it starts linking neighbouring sites. Si tracking needs labels that persist (e.g.
  intensity-based Si classification across frames) before any Si–C force law can be tested.

## Reproduce

```bash
../.venv/bin/python pixel_scale.py    # ~20 s, writes scale.json
../.venv/bin/python si_matching.py    # ~2 s, writes si_matching.json (needs scale.json)
```
