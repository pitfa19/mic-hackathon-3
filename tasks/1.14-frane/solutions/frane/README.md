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
- A constant force offset breaks both the simpler and the final version. At 15 points this can be repaired, see the next section.
- A time shift also hurts. One sample nearly doubles the error of the final version (1.06 to about 2 %, development rows). The offset repair does not help here ([offset/shift_15.txt](offset/shift_15.txt)).

## Constant force offset (development rows only)

We added a constant force to the test curves and not to the learning curves. W2 is our final method with two changes: the points are chosen again assuming that any constant offset is possible, and the model ignores the offset. **W2 was never scored on the final rows.** The headline belongs to the final method without this change.

Median curve error in %, rows 0-69, 7-fold test:

| Points | Offset | Straight lines | Final method | W2 |
|---:|---|---:|---:|---:|
| 15 | none | 5.70 | **1.06** | 1.08 |
| 15 | +25 % of the range | 5.70 | 11.94 | **1.08** |
| 15 | -25 % | 5.70 | 12.38 | **1.08** |
| 8 | none | 13.94 | **1.51** | 1.63 |
| 8 | +25 % | 13.94 | 17.10 | **1.63** |
| 38 | none | 2.61 | 0.62 | 0.62 |
| 38 | +25 % | 2.61 | 1.58 | **0.62** |

- That W2 gives the same error at every offset is built in. What we measured is the price: about 0.01 points at 15 points.
- With 8 points W2 **fails its own rule**, which was written down first ([offset/PLAN.md](offset/PLAN.md)). Curve error goes from 1.51 to 1.63 % and adhesion error from 0.71 to 0.90 %.
- Our example file is safe: its saved force already has the offset removed ([offset/audit_sbs.txt](offset/audit_sbs.txt)). The 12 Bruker maps still contain it ([offset/audit_bruker.txt](offset/audit_bruker.txt)).
- Six versions were compared on the same rows, so the W2 numbers are slightly optimistic. They are in [results/offset.json](results/offset.json).

```sh
uv run --python 3.12 --with-requirements requirements.txt offset/run_offset.py 15    # about 90 seconds
uv run --python 3.12 --with-requirements requirements.txt offset/ana_offset.py 15
```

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

## Third dataset

Force volume maps of polymer blends. Data: Wagner et al., [Zenodo 15326266](https://zenodo.org/records/15326266), CC BY-NC-ND 4.0. We publish numbers only. The data and pictures of it are not included.

The plan ([third_dataset/PLAN2.md](third_dataset/PLAN2.md)) was fixed before any error was computed, and the files were scored once. Seven files were scored. They show 4 independent areas plus one area that we had already used for development (FigS5). The method learned from 50 full curves of each map first. The planned main method is the **simpler version** (one Gaussian, even points).

**The result is mixed:**

| Points | Planned rule: better than straight lines on curve and adhesion error, on all 4 areas |
|---|---|
| 13 and 26 points (a separate, second test in the plan) | **passed** |
| 5, 10 and 25 % of the points (the main claim of the plan) | **failed**, mostly on adhesion |

At 13 and 26 points the curve error was 0.14 to 0.52 of the straight-line error. On PS-LDPE (Fig4) with 25 % of the points, straight lines were better: 2.4 times lower curve error.

Median curve error in %:

| Area | Points | Straight lines | Simpler version | Final method (exploratory) | W2 (exploratory) |
|---|---:|---:|---:|---:|---:|
| Fig4, PS-LDPE, two files | 13 of 1024 | 15.7 / 15.6 | 2.24 / 2.23 | 1.79 / 1.90 | 1.85 / 1.93 |
| | 26 | 9.5 / 9.5 | 1.82 / 1.80 | 1.51 / 1.59 | 1.56 / 1.55 |
| | 256 (25 %) | **0.36 / 0.37** | 0.89 / 0.90 | not run | not run |
| Fig2, PS-b-PMMA, two files | 13 of 128 | 8.2 / 8.7 | 2.15 / 2.01 | 0.22 / 0.18 | 0.22 / 0.17 |
| | 26 | 5.1 / 5.0 | 1.02 / 1.04 | 0.14 / 0.11 | 0.14 / 0.10 |
| Fig1, dPS-b-PMMA | 13 of 1024 | 4.9 | 2.27 | 0.35 | 0.32 |
| | 26 | 4.0 | 1.76 | 0.17 | 0.17 |
| Fig5, dPS-b-PMMA | 13 of 512 | 6.5 | 2.81 | 0.52 | 0.49 |
| | 26 | 4.6 | 2.11 | 0.18 | 0.16 |
| FigS5, PS-LDPE, **not independent** | 13 of 512 | 15.4 | 2.60 | 1.46 | 1.43 |
| | 26 | 5.4 | 2.52 | 0.86 | 0.81 |

- The last two columns are **exploratory**: no pass rule was set for them, and they use one draw of the 50 curves instead of five. On Fig4 with 51 points both have a worse adhesion error than straight lines.
- The 4 areas come from one research group and 3 probes. Points were removed in software.
- All numbers: [results/third_dataset.json](results/third_dataset.json) and [third_dataset/final3.txt](third_dataset/final3.txt) (GW is the simpler version, A1 the final method, T2 a fitted mean curve).

To try it, download the `.spm` files from Zenodo into `third_dataset/data/` (or set `AFM114_THIRD`), then score the development file:

```sh
uv run --python 3.12 --with-requirements requirements.txt third_dataset/score3.py 00031
```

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
| `offset/` | constant offset and time shift tests, with plan and saved output |
| `third_dataset/` | reader, scorer, plan and saved output for the Zenodo maps. `frozen3.txt` has the checksums from before scoring. Only folder paths were changed after that |
| `results/` | every number used in the paper and video. `collect.py` and `examples.py` show how they were made |
