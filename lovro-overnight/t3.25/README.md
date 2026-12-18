# 3.25 SEM autofocus and astigmatism: failure to visit vs failure to stop (17 Dec 2026)

**Status: partial.** Analysis and GP-UCB search delivered on 17 of the 40 SEM-FASTGym volumes (all 13 of the 7³
volumes, plus 4 of the 27 9³/11³ volumes); the other 23 were not fetched.

Task record, next test 1: "Separate failure to visit the optimum from failure to stop there."

**Protocol:** the same as the team's `sem_bench.py`.
* `evaluate_controller` on the fold-0 held-out 7³ volumes vol_01, 02, 05 and 09.
* 128 random starts per volume (512 episodes), seed 0, cap 50 acquisitions, open-world margin 2.
* Metric: variance of Laplacian after a σ 2 Gaussian, the baseline's own metric (not re-selected).
* Validation: section 4 repeats the analysis on five more volumes.
* The controllers are training-free, so every volume is unseen for them. The authors' pretrained RL controller was
  trained on all 40 volumes, so it is shown only as an in-sample reference (section 6).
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

## 5. Eight more volumes (17 of 40), same protocol, nothing re-tuned

**Data:** 8 more volumes were fetched with `sparse_fetch.py`, one volume per call. They take **377 MB on disk**.
* The successful fetches transferred 402 MB (each call re-reads the 1.9 MB zip directory).
* About 100 MB more was lost to transfers that Zenodo aborted (HTTP 500/502/504 errors, retried).
* Ten volumes don't fit under 400 MB: the 9³ volumes are 57–96 MB each.

**Groups:**
* **7³ (vol_03, 06, 08, 10):** these are all the remaining 7³ volumes. They are `sem_search.py`'s dev set, where
  GP-UCB's ℓ 1.5 and κ 2 were chosen. So for GP-UCB they are **not** a held-out check. For the hill climb and for
  the metric question they are unseen.
* **9³ (vol_20, 21, 22, 34), unseen by everything.** These are the four smallest 9³ volumes:
  * vol_20, 21 and 22 come from the 2026-10-08 session (15 DAC steps on all three axes, magnification 18000);
  * vol_34 comes from 2026-10-31 (10 DAC steps, magnification 30000).

**Protocol:** `evaluate_controller`, 128 starts per volume, seed 0, cap 50, open-world margin 2. Each group was run as
one call, as in sections 2 and 4.

**One structural issue on 9³ volumes.** `sem_search.py` hard-codes the 7³ lattice.
* GP-UCB and the coordinate scan only search the relative box [−3, 3]³.
* On a 9³ volume (half-width 4), a start at ±4 on any axis has its optimum outside that box, so those starts can
  never succeed. That is 279 of the 512 sampled starts (`ext9_inbox_starts.log`).
* So the 9³ volumes were run twice:
  * **unchanged:** `visit_stop.py`, code exactly as in sections 2–4;
  * **lattice-sized:** `visit_stop_lattice.py`. The search box is set to the volume's own half-width h, and the
    safety gate is extended by the same rule: step to |r| = k > 2 only once the best point sits at k−1 on that side.
    For h = 3 this is the original code, and on vol_04 it reproduces `visit_stop.py` episode for episode. ℓ, κ,
    budget and stopping rule are unchanged, and nothing was chosen by looking at results.

### Exact stops per volume

| controller | vol_03 | vol_06 | vol_08 | vol_10 | **7³ dev, of 512** | vol_20 | vol_21 | vol_22 | vol_34 | **9³, of 512** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| hill climb | 24 | 31 | 29 | 85 | **169 (33 %)** | 39 | 21 | 23 | 43 | **126 (25 %)** |
| coordinate scan, unchanged | 29 | 24 | 38 | 128 | 219 | 20 | 21 | 12 | 39 | 92 |
| coordinate scan, lattice-sized | = | = | = | = | = | 32 | 27 | 12 | 70 | 141 |
| GP-UCB, unchanged | 57 | 88 | 74 | 128 | **347 (68 %)** | 61 | 55 | 55 | 56 | **227 (44 %)** |
| GP-UCB, lattice-sized | = | = | = | = | = | **128** | **109** | **127** | **127** | **491 (96 %)** |

("=" marks rows where the lattice-sized code is identical to the unchanged code on 7³.)
* Unchanged GP-UCB on 9³: its 227 exact stops come from **233 starts whose optimum is inside its box** (97 %).
  It fails only where it is not allowed to look.
* Mean acquisitions for GP-UCB: 20.1 on the 7³ dev set, 21.0 on 9³ (lattice-sized). The hill climb uses 14.5 and
  19.3.

### Where every episode ends

| set | controller | exact | never visited: false local max | never visited: not at a max | visited, sharpest, ended elsewhere | visited, outranked |
|---|---|---:|---:|---:|---:|---:|
| 7³ dev | hill climb | 169 | 259 | 44 | 40 | 0 |
| 7³ dev | GP-UCB | 347 | 86 | 79 | 0 | 0 |
| 9³ | hill climb | 126 | 178 | 147 | 61 | 0 |
| 9³ | GP-UCB, unchanged | 227 | 53 | 232 | 0 | 0 |
| 9³ | GP-UCB, lattice-sized | 491 | 19 | 2 | 0 | 0 |

### Lattice check: metric maximum vs expert optimum

| volume | grid | argmax of the metric | strict 6-neighbour local maxima |
|---|---|---|---:|
| vol_03 / 06 / 08 / 10 | 7³ | (0, 0, 0) in all four | 27 / 32 / 22 / **1** |
| vol_20 / 21 / 22 / 34 | 9³ | (0, 0, 0) in all four | 10 / 9 / 11 / 6 |

### Do the earlier conclusions hold?

* **The metric's maximum is the expert optimum: holds.** It does in all 8 new volumes, so 16 of 17 volumes.
  * vol_13 stays the only exception.
  * No new volume produced a "visited but outranked" episode.
  * The 9³ volumes have far fewer false maxima (6–11 among 729 points) than most 7³ volumes (20–42 among 343;
    vol_10 is the exception, with only one).
* **Failures come from exploration, not from stopping: holds for GP-UCB, and mostly for the hill climb.**
  * GP-UCB never visited the optimum without stopping there: 0 of 1536 episodes across both runs here.
  * The hill climb's visit-then-lose share grows: 40 of 343 failures on 7³ dev, 61 of 386 on 9³.
    * 35 of the 40 come from **vol_10**, which is unimodal (one local maximum). There the hill climb reaches the
      optimum and is truncated at the cap while stepping back from rejected neighbours.
    * On 9³, 216 of the hill climb's 512 episodes hit the 50-step cap. Smaller DAC steps mean longer walks, so the
      cap matters more there than on 7³.
  * Most hill-climb failures are still never-visited: 303 of 343 and 325 of 386.
* **GP-UCB beats the hill climb: holds on every one of the 8 new volumes**, unchanged code included.
  * 7³ dev: 347 vs 169.
  * 9³: unchanged 227 vs 126, lattice-sized 491 vs 126.
  * Weakest margin: vol_34 unchanged, 56 vs 43.

### Pooled

| volumes | episodes | hill climb | GP-UCB (unchanged code) | GP-UCB (lattice-sized on 9³) |
|---|---:|---:|---:|---:|
| all 13 of the 7³ volumes | 1664 | 458 (28 %) | 1053 (63 %) | = |
| held out for GP-UCB: 9 earlier + 4 9³ | 1664 | 415 (25 %) | 933 (56 %) | **1197 (72 %)** |
| all 17 | 2176 | 584 (27 %) | 1280 (59 %) | **1544 (71 %)** |

* The three groups were each run with seed 0, so pooled counts add separate runs.
* The 7³ dev set is excluded from the held-out row because GP-UCB's ℓ and κ were chosen there.

### Equal acquisition caps on the 7³ dev volumes (`budget_curve.py`, as in section 3)

Unchanged code: on 7³ the lattice-sized version is identical. Steps:
* focus is 20 DAC on vol_03 and 06, and **40 DAC on vol_08 and 10**;
* the stigmators are 60 DAC on all four.

GP-UCB's ℓ and κ were chosen on these volumes, so its row is not a held-out result.

| cap | hill climb exact | coord scan exact | GP-UCB exact | GP-UCB \|Δfocus\| / \|Δstig\| | hill climb \|Δfocus\| / \|Δstig\| |
|---:|---:|---:|---:|---:|---:|
| 10 | 0 | 29 | **64** | 22.4 / 118 DAC | 37.0 / 151 |
| 15 | 5 | 149 | **208** | 16.7 / 79 | 35.1 / 146 |
| 20 | 10 | 184 | **301** | 14.5 / 63 | 35.4 / 135 |
| 30 | 64 | 219 | **341** | 13.8 / 57 | 31.8 / 121 |
| 50 | 169 | 219 | **347** | 13.8 / 56 | 30.7 / 104 |

* **Same shape as section 3:**
  * GP-UCB leads at every cap. With 15 acquisitions it beats the hill climb's 50-acquisition result (208 vs 169).
  * The hill climb gets 0 at cap 10 and 10 at cap 20.
  * GP-UCB stops on its own by about 21 acquisitions.
* **The coordinate scan does better here than on the held-out set** (219 vs 122 at cap 50). Most of that is vol_10,
  which is unimodal: 128/128 for the scan, against 85 for the hill climb.
* **Per volume, mean focus error in DAC:**

  | controller | vol_03 | vol_06 | vol_08 | vol_10 |
  |---|---:|---:|---:|---:|
  | GP-UCB, cap 30 | 33.4 | 10.5 | 11.2 | 0.0 |
  | hill climb, cap 50 | 50.8 | 37.2 | 33.4 | 1.2 |

  vol_03 is GP-UCB's worst 7³ volume (57/128). Four of its five strongest false maxima lie on the focus face
  z = −3.

### Equal acquisition caps on the 9³ volumes (`budget_curve.py`, as in section 3)

Same 512 starts, with the cap varied. Errors are in DAC, using each volume's own steps:
* vol_20, 21 and 22: 15 DAC on focus and both stigmators;
* vol_34: 10 DAC.

Unlike the 7³ volumes (20 or 40 DAC focus, 60 DAC stigmator), focus and stigmator steps are equal here. So DAC errors
are not comparable across the two tables.

The unchanged run is `budget_curve.py`. The lattice-sized run is `budget_curve_lattice.py`: it executes
`budget_curve.py` with the lattice-sized GP-UCB and coordinate scan swapped in; the hill climb is the same in both.

| cap | hill climb exact | coord scan exact (unchanged / lattice) | GP-UCB exact, unchanged | **GP-UCB exact, lattice-sized** | GP-UCB lattice \|Δfocus\| / \|Δstig\| | hill climb \|Δfocus\| / \|Δstig\| |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 0 | 17 / 17 | 32 | **32** | 18.5 / 26.8 DAC | 30.5 / 43.9 |
| 15 | 0 | 37 / 41 | 179 | **272** | 5.6 / 10.7 | 27.9 / 40.5 |
| 20 | 7 | 69 / 99 | 216 | **429** | 2.3 / 5.0 | 26.5 / 37.3 |
| 30 | 31 | 92 / 141 | 226 | **485** | 1.3 / 2.4 | 23.0 / 32.3 |
| 50 | 126 | 92 / 141 | 227 | **491** | 1.2 / 2.0 | 17.9 / 24.6 |

* **The section 3 pattern holds on 9³.**
  * GP-UCB leads at every cap.
  * With 15 acquisitions the lattice-sized GP-UCB beats the hill climb's full 50-acquisition result: 272 vs 126
    (on 7³ it was 201 vs 129).
  * GP-UCB stops on its own by about 22 acquisitions, so caps above 30 change little.
* **The hill climb depends on the cap even more than on 7³.**
  * 0/512 at caps 10 and 15, 31/512 at cap 30.
  * It is still improving at cap 50, where 216 of its 512 episodes are truncated.
  * On these finer lattices (half-width 4, smaller steps), its walk plus step-backs is longer.
* **Unchanged GP-UCB levels off at about 226 from cap 30 on.** It is limited by its 7³ box, not by the budget.
* **Per volume, mean focus error in DAC:**

  | controller | vol_20 | vol_21 | vol_22 | vol_34 |
  |---|---:|---:|---:|---:|
  | GP-UCB lattice-sized, cap 30 | 0.0 | 4.6 | 0.5 | 0.3 |
  | GP-UCB unchanged, cap 30 | 3.5 | 8.7 | 6.3 | 2.3 |
  | hill climb, cap 50 | 17.6 | 23.3 | 24.3 | 6.3 |

  vol_21 is GP-UCB's hardest 9³ volume (109/128 at cap 50). Its strongest false maximum, (1, 1, 0), is only two lattice
  steps (L1) from the optimum.

**Files:**
* `visit_stop_vol_03-vol_06-vol_08-vol_10.json` and `visit_stop_ext7.log`;
* `visit_stop_vol_20-vol_21-vol_22-vol_34.json` and `visit_stop_ext9.log` (unchanged);
* `visit_stop_lattice_vol_20-vol_21-vol_22-vol_34.json` and `visit_stop_lattice_ext9.log` (lattice-sized);
* `budget_curve_vol_03-vol_06-vol_08-vol_10.json` and `budget_curve_ext7.log`;
* `budget_curve_vol_20-vol_21-vol_22-vol_34.json` and `budget_curve_ext9.log` (unchanged);
* `budget_curve_lattice_vol_20-vol_21-vol_22-vol_34.json` and `budget_curve_lattice_ext9.log` (lattice-sized);
* `ext9_inbox_starts.log` and `fetch_ext.log`.

## 6. Reference: the authors' pretrained RL policy, in-sample (`rl_eval.py`)

**Setup:**
* The policy is the ONNX bundle `pretrained/plain47_64_64_32`, driven by the repo's own `scripts/afas_rl_v2.py`
  through the simulator's SEMInterface adapter, as in the repo's tests.
* Each volume's DAC steps come from `volumes.csv`, so one policy index is one lattice step. Settle delays are off.
* Same protocol and the same starts as above: each group is run as one call, 128 starts per volume, seed 0, cap 50,
  margin 2.
* **Caveat: this bundle was trained on all 40 volumes** (`plain47_64_64_32_all40`). Every number below is
  in-sample, so it is not comparable to a held-out result. It shows what a trained policy reaches on data it has
  seen.

| group | RL policy (in-sample) | GP-UCB (lattice-sized on 9³) | hill climb |
|---|---:|---:|---:|
| fold-0 held-out vol_01, 02, 05, 09 | 503/512 | 329 | 129 |
| validation vol_04, 07, 11, 12, 13 | 547/640 | 377 | 160 |
| 7³ dev vol_03, 06, 08, 10 | 383/512 | 347 | 169 |
| 9³ vol_20, 21, 22, 34 | 400/512 | 491 | 126 |
| **all 17** | **1833/2176 (84 %)** | **1544 (71 %)** | 584 (27 %) |

Per volume, the RL policy's exact stops out of 128:
* vol_01 128, vol_02 123, vol_05 128, vol_09 124;
* vol_04 128, vol_07 90, vol_11 128, vol_12 119, vol_13 82;
* vol_03 126, vol_06 122, vol_08 128, vol_10 **7**;
* vol_20 121, vol_21 **41**, vol_22 111, vol_34 127.

What this shows:
* **In-sample, the trained policy is ahead overall (84 % vs 71 %).** GP-UCB is not the strongest controller on
  this dataset. Its case is that it needs no training and is evaluated on unseen volumes.
* **GP-UCB wins clearly on three volumes:**
  * vol_10: 128 vs 7. It is unimodal, with 40 DAC focus steps at magnification 3500, On it the policy never reaches the
    optimum in 73 episodes, ending at a point that isn't a maximum. In 48 more it passes through the optimum and ends
    elsewhere;
  * vol_21: 109 vs 41;
  * all four 9³ volumes together: 491 vs 400.
* **vol_13 is a metric problem, not a search problem.** The RL policy reaches 82/128 on it, against ≤ 7 for every
  controller using variance of Laplacian. The policy uses different features (`steer_lmin_s2`, `polar_total`). This
  supports section 4's point: on vol_13 a better metric matters more than better search.
* **A fair comparison still needs held-out numbers for the RL agent.** That means its 5-fold CV (`scripts/run_cv5.py`),
  which retrains per fold. It was not run here.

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

```bash
# section 5: fetch vol_03/ vol_06/ vol_08/ vol_10/ vol_20/ vol_21/ vol_22/ vol_34/ with the same sparse_fetch.py line
# (one volume per call, retried on Zenodo 5xx; 377 MB on disk), then (~1 min each)
../.venv/bin/python visit_stop.py 128 vol_03,vol_06,vol_08,vol_10
../.venv/bin/python visit_stop.py 128 vol_20,vol_21,vol_22,vol_34
../.venv/bin/python visit_stop_lattice.py 128 vol_20,vol_21,vol_22,vol_34
../.venv/bin/python budget_curve.py 128 vol_03,vol_06,vol_08,vol_10           # ~7 min, run from t3.25/
../.venv/bin/python budget_curve.py 128 vol_20,vol_21,vol_22,vol_34           # ~13 min
../.venv/bin/python budget_curve_lattice.py 128 vol_20,vol_21,vol_22,vol_34   # ~13 min
```

```bash
# section 6 (needs onnxruntime: uv pip install --python ../.venv/bin/python onnxruntime); ~1 min per group
for V in vol_01,vol_02,vol_05,vol_09 vol_04,vol_07,vol_11,vol_12,vol_13 vol_03,vol_06,vol_08,vol_10 vol_20,vol_21,vol_22,vol_34; do
  ../.venv/bin/python rl_eval.py 128 $V; done        # writes rl_eval_<vols>.json, log in rl_eval.log
```

* `sparse_fetch.py` and `sem_search.py` are copied unchanged from the team repo (`shared/gyms-data/scripts_local`,
  `tasks/3.25-lovro/solutions/scripts_local`). `sem_bench.py` stays in `tasks/3.25-lovro/baseline/scripts_local`.
* `visit_stop.py` imports `coord_scan`, `gp_bo` and `sharp` from `sem_search.py`. It copies the hill climb verbatim
  from `sem_bench.py`, whose module-level code can't be imported.
