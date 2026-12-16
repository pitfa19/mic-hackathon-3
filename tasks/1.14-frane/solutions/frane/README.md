# 1.14 · Rebuild AFM force curves from a few points

An AFM force curve here has 150 samples. We keep 15 of them and rebuild the rest with a model learned from full curves of the same kind.

```sh
uv run reproduce.py
```

This needs [uv](https://docs.astral.sh/uv/) and nothing else. The data is the SBS-PS example map inside the `nanosurf` 2.0.7 Python package (MIT licence), so it arrives with the install. The first run downloads many packages, including Qt, and took about 2 minutes here. Later runs take about 15 seconds. Without uv: `pip install -r requirements.txt`, then `python reproduce.py` (Python 3.12).

## Which rows the numbers come from

The map has 100 rows of 100 curves.

| Rows | Used for | How to score them |
|---|---|---|
| 0-69, development | learning, all choices, the default command | `uv run reproduce.py` |
| 70-74 | left unused as a gap | |
| 75-99, final | **the headline number**, scored once on 16 Dec 2026 | `uv run reproduce.py --final` |

We did not run `--final` ourselves after that one run. The code path was tested with development rows in place of the final ones. The saved output is [final/locked.txt](final/locked.txt) (only the folder path in its last part was shortened), made by [final/check.py](final/check.py).

The final rows are not completely fresh. Before this work, older and simpler methods had been scored on rows 50-99 and on the whole map. They also come from the same sample, probe and scan as the development rows.

## Results on the final rows

Median error over 2,500 curves, in % of each curve's own range. "Ours" is [a/a.py](a/a.py), chosen as the main version before the final run ([final/CHOICE.txt](final/CHOICE.txt)). It learned from 7,000 Forward curves in rows 0-69.

| Scan | Points | Curve, straight lines | Curve, ours | Adhesion, straight lines | Adhesion, ours | Peak, straight lines | Peak, ours |
|---|---:|---:|---:|---:|---:|---:|---:|
| Forward | 8 | 15.94 | **1.52** | 6.02 | **0.74** | 22.34 | **0.13** |
| Forward | 15 | 7.21 | **1.07** | 4.94 | **0.53** | 0.12 | 0.13 |
| Forward | 38 | 3.80 | **0.63** | 1.26 | **0.00** | 0.63 | **0.00** |
| Backward | 15 | 6.18 | **1.07** | 6.15 | **0.45** | 0.10 | 0.11 |

- At 15 points the peak is a **tie**. The even grid happens to contain sample 74, where most peaks sit.
- 0.00 means that the exact extreme point was measured on more than half of the curves. It is not model skill.
- With evenly spaced points, a different model ([b/b.py](b/b.py), kernel ridge regression) reaches 1.28 % at 15 points.

## Where it loses or does not help

| Test | Straight lines | Learned | Source |
|---|---:|---:|---|
| New material, no new full curves, curve error % | **4.02** | 10.79 | [results/new_material.json](results/new_material.json) |
| The same, plus 50 full curves of the new material | 4.02 | **3.17** | same file |
| Stiff/soft map agreement with the full map, 15 points (1 = identical) | 0.00 | 0.77 | [results/measurements.json](results/measurements.json) |
| The same, 38 points | | 0.90 | same file |

These four rows use a **simpler learned version** (one Gaussian, even points) on development rows. The final version was not run in these tests. The "new material" test splits the two materials of the same map. The learned version was trained on the less sticky one and tested on the sticky one.

- It saves data, not scan time. The file gives no sign that fewer stored points make the scan faster.
- It needs full calibration curves first: about 500 for the simpler version. For the final version, 200 gave 1.25 %, 1,000 gave 1.12 % and 5,000 gave 1.06 % at 15 points (development rows).
- If all samples are already measured, ordinary compression of full curves is smaller at the same error ([measurements/cost.txt](measurements/cost.txt)).
- A constant force offset or a time shift of several samples also breaks it ([new_material/summary.txt](new_material/summary.txt)).

## Second dataset

Twelve Bruker PeakForce maps of another polymer film, with other probes. Data: Haartsen et al., [4TU.ResearchData](https://data.4tu.nl/datasets/9d5817d4-b63f-42e9-a97b-678285d6f56d), CC BY-NC-SA 4.0. The data is not included here.

```sh
uv run second_dataset/reproduce.py --download
```

This fetches 880 MB from 4TU and tests one development map. Straight lines against the simpler learned version with even points, 26 of 255 points, curve error averaged over maps:

| Training | 9 development maps | 3 final maps | Maps won |
|---|---:|---:|---:|
| 50 full curves from the new map | 0.14 of the straight-line error (7.0 times smaller) | 0.18 (5.5 times smaller) | 12 of 12 |
| Only older maps, no new curves | 0.91 | 0.93 | 9 of 12 |

Without new curves, adhesion is worse than straight lines on 6 of 12 maps. A warning signal caught 94 % of the failures but also raised a false alarm in 60 % of the good cases (93 % and 70 % on the final maps).

## Files

| Path | What it is |
|---|---|
| `reproduce.py` | the one command |
| `a/` | the final method, unchanged since the final run |
| `b/` | the other model with even points, also unchanged |
| `common/` | data reader and scorer |
| `final/` | the one-time final check and its saved output. `check.py` refuses to run twice |
| `new_material/` | stress tests of the simpler version: new material, shifts, offsets, noise |
| `measurements/` | peak, adhesion, stiffness and data size |
| `second_dataset/` | reader and tests for the Bruker maps. Only the folder paths were changed after the final run |
| `results/` | every number used in the paper and video. `collect.py` and `examples.py` show how they were made |
