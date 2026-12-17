# 3.25 SEM autofocus and astigmatism: failure to visit vs failure to stop (17 Dec 2026)

**Status: partial.** Analysis and GP-UCB search delivered on 9 of the 40 SEM-FASTGym volumes; the other 31 were not fetched.

Task record, next test 1: "Separate failure to visit the optimum from failure to stop there."

**Protocol:** the same as the team's `sem_bench.py`.
* `evaluate_controller` on the fold-0 held-out 7³ volumes vol_01, 02, 05 and 09.
* 128 random starts per volume (512 episodes), seed 0, cap 50 acquisitions, open-world margin 2.
* Metric: variance of Laplacian after a σ 2 Gaussian, the baseline's own metric (not re-selected).
* Validation: section 4 repeats the analysis on five more volumes.
* The controllers are training-free, so every volume is unseen for them. The pretrained RL controller is left out: it
  was trained on all 40 volumes, and `onnxruntime` is not installed.
* **Check:** hill climb reproduces the historical **129/512** exact stops.

## 1. On the held-out volumes the metric is not the problem (vol_13 in section 4 is the exception)

Over each volume's whole recorded lattice (343 points), the metric's global maximum is **exactly the expert optimum
(0, 0, 0) in all four volumes**. If a controller acquired every point and stopped at the sharpest, it would be exact
every time.

What does cause failures: each volume has **29–32 strict 6-neighbour local maxima** besides the optimum, mostly
near the lattice edges.

## 2. Where every episode ends (`visit_stop.json`)

Every acquisition is logged. Each episode that does not stop exactly at the optimum is classified as one of:
* never visited the optimum, ending on a false local maximum of the metric;
* never visited the optimum, ending somewhere that isn't a maximum;
* visited the optimum and saw it as the sharpest acquired point, but ended elsewhere (a stopping failure);
* visited the optimum but saw a sharper point (a ranking failure).

| controller | exact | never visited: false local max | never visited: not at a max | visited, sharpest, ended elsewhere | visited, outranked | mean acquisitions |
|---|---:|---:|---:|---:|---:|---:|
| hill climb (team baseline) | **129** | 358 | 9 | 16 | 0 | 25.7 |
| coordinate scan (`sem_search.py`) | **122** | 348 | 42 | 0 | 0 | 19.7 |
| GP-UCB, ℓ 1.5, κ 2 (`sem_search.py`) | **329** | 111 | 72 | 0 | 0 | 17.6 |

What this shows:
* **The failures are exploration failures, not stopping failures.**
  * "Visited but outranked" never happens. Once the optimum is acquired, it is always the sharpest point acquired.
  * Only hill climb ever visits the optimum without stopping there (16/512). Those runs end one step from it (mean
    final distance 0.56) when the budget runs out (22 truncations), because the baseline pays a move to step back
    from each rejected neighbour.
  * GP-UCB and coordinate scan stop at the optimum every time they visit it.
* **Local searches are trapped by the false local maxima.** For hill climb and coordinate scan, ~70 % of all episodes
  end on one, a mean of 5.7 lattice steps (L1) from the optimum.
* **Global search (GP-UCB) cuts that trap from 358 to 111 episodes.** It reaches 329/512 (64 %) with fewer
  acquisitions (17.6). Its remaining failures split into:
  * 111 episodes on false maxima;
  * 72 episodes that stop on the GP's no-improvement rule before reaching any maximum (mean distance 2.9). Allowing
    a few more probes there would be the next lever.
* **The hardest volumes are vol_02 and vol_09:**

  | volume | hill climb | GP-UCB |
  |---|---:|---:|
  | vol_01 | 48 | 117 |
  | vol_02 | 14 | 47 |
  | vol_05 | 41 | 103 |
  | vol_09 | 26 | 62 |

  vol_02 has a strong secondary peak family at (−3, −3, ±1) and (−1, −1, 0).

**Consequence for the task's earlier result:** whole-frame selection (144/512, "every optimum already visited, yet
lost on terminal distance") fits the same picture. When the optimum is reached, picking it is easy. What limits
success is reaching it from a start that sits in another basin.

## 3. Equal acquisition caps and physical step sizes (`budget_curve.py`, test 2 and "error vs step counts")

Same 512 starts, with the cap (`max_steps`) varied. The final error is converted to DAC units with each volume's own
lattice steps from `volumes.csv`:
* the focus step is 20 DAC, except **vol_09, where it is 40 DAC**;
* the stigmator steps are 60 DAC.

Without that conversion, vol_09's lattice errors would count double in focus.

| cap | hill climb exact | coord scan exact | **GP-UCB exact** | GP-UCB \|Δfocus\| | GP-UCB \|Δstig\| | hill climb \|Δfocus\| / \|Δstig\| |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 0 | 26 | **59** | 28.7 DAC | 118 DAC | 40.4 / 150 |
| 15 | 5 | 60 | **201** | 19.7 | 78 | 39.1 / 142 |
| 20 | 9 | 70 | **293** | 14.5 | 56 | 38.3 / 135 |
| 30 | 57 | 122 | **329** | 11.7 | 48 | 36.4 / 128 |
| 50 | 129 | 122 | **329** | 11.7 | 48 | 35.4 / 121 |

* **At every cap, GP-UCB is ahead by a wide margin.** With 15 acquisitions it already beats the hill climb's full
  50-acquisition result (201 vs 129). It stops on its own by about 18 acquisitions, so caps above 30 change nothing.
* **The hill climb needs the budget only to step back:** 0/512 at cap 10, 9/512 at cap 20.
* **Physical error:** at cap 30, GP-UCB leaves a mean 11.7 DAC of focus and 48 DAC of stigmator error. The hill climb
  leaves 36 and 128 DAC. Most of the remaining error is stigmation, since one stigmator step is 3× a focus step in DAC.
* **Per volume, mean focus error in DAC:**

  | controller | vol_01 | vol_02 | vol_05 | vol_09 |
  |---|---:|---:|---:|---:|
  | GP-UCB, cap 30 | 3.1 | 24.8 | 6.7 | 12.2 |
  | hill climb, cap 50 | 26.4 | 38.3 | 30.6 | 46.2 |

  vol_02, with its strong secondary peaks, is GP-UCB's worst volume. vol_09's doubled focus step makes each lattice
  miss cost twice as much focus, which is why it is the hill climb's worst volume.

## 4. Validation on volumes never used before (test 3, `visit_stop.py 128 vol_04,...`)

**Validation set:** the 7³ volumes that were neither held out above nor used as `sem_search.py`'s dev set (03, 06,
08, 10): vol_04, 07, 11, 12 and 13. That is 640 episodes, fetched separately (179 MB).
* vol_11–13 come from a later session with 4× larger focus steps (80 DAC) and 3× larger stigmator steps (180 DAC).
* The dataset does not label specimens per volume, so "unseen session and step size" is the strongest claim possible
  here; "unseen specimen" can't be claimed.

| controller | exact (of 640) | vol_04 | vol_07 | vol_11 | vol_12 | vol_13 |
|---|---:|---:|---:|---:|---:|---:|
| hill climb | 160 (25 %) | 40 | 36 | 72 | 11 | 1 |
| coordinate scan | 172 (27 %) | 41 | 23 | 80 | 24 | 4 |
| **GP-UCB** | **377 (59 %)** | 97 | 100 | 108 | 65 | 7 |

* **The ranking and size of the gain carry over:**
  * held-out set: GP-UCB 64 % vs hill climb 25 %;
  * validation set: 59 % vs 25 %.
* **The failure classes carry over too.** Hill climb: 436 episodes on false local maxima, 32 that visited the optimum
  but were truncated. GP-UCB: 167 on false maxima, 90 not at a maximum.
* **vol_13 is the one volume where the metric itself fails.**
  * Its variance-of-Laplacian maximum is at the lattice corner (−3, −3, 3), not at the expert optimum, with 42 local
    maxima.
  * All controllers collapse there (1–7 of 128).
  * It is the only source of "visited but outranked" episodes (6 for GP-UCB): the optimum was acquired, and the
    metric preferred another point.
  * On this volume, a better metric matters more than better search.
* **vol_12** (41 local maxima) is the hardest volume where the metric still peaks at the optimum.

## Reproduce

```bash
# data: 4 volumes (140 MB) by HTTP range from Zenodo 25042491 (36 s); certifi supplies the CA bundle
SSL_CERT_FILE=$(../.venv/bin/python -c "import certifi;print(certifi.where())") \
  ../.venv/bin/python sparse_fetch.py "https://zenodo.org/api/records/25042491/files/SEM-FASTGym_v1.0.zip/content" \
  ../ext/SEM-FASTGym/data/sem_fastgym_v1 vol_01/ vol_02/ vol_05/ vol_09/ volumes.csv README.md
```

```bash
../.venv/bin/python visit_stop.py 128      # ~4 min, writes visit_stop.json
../.venv/bin/python budget_curve.py 128    # ~3.5 min, writes budget_curve.json
# validation volumes: fetch vol_04/ vol_07/ vol_11/ vol_12/ vol_13/ with the same sparse_fetch.py line, then
../.venv/bin/python visit_stop.py 128 vol_04,vol_07,vol_11,vol_12,vol_13   # writes visit_stop_vol_04-...json
```

* `sparse_fetch.py` and `sem_search.py` are copied unchanged from the team repo (`shared/gyms-data/scripts_local`,
  `tasks/3.25-lovro/solutions/scripts_local`). `sem_bench.py` stays in `tasks/3.25-lovro/baseline/scripts_local`.
* `visit_stop.py` imports `coord_scan`, `gp_bo` and `sharp` from `sem_search.py`. It copies the hill climb verbatim
  from `sem_bench.py`, whose module-level code can't be imported.
