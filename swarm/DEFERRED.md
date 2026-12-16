# Frane’s handoff · Graz MIC · 16 December 2026

**18 candidates for independent work, one existing Frane assignment and two safety holds.** These 21 sit outside Fabijan’s 41-task automated focus. This is the owner’s decision. Karla may still be closing reviews or transfers from the earlier queue.

**Start with 3.2 and 3.3 if you have simulator access.** One practice setup covers both. Without access, start with **1.21** if you have the prepared steel dataset or **2.9** if you have the organizer starter. For **1.6**, check the small subset and scorer before committing to a large download.

Check [claims](CLAIMS.md) and the [research board](karla-reports/README.md) first. Record the task ID and branch in the claims file when you pick something up. Keep private datasets, access links, keys and credentials out of Git. A link on a task number opens the original brief.

**Already on Frane’s branch** · [Frane’s notes](NOTES.md) also claim 3.12, 3.13 and 3.19. These three stay in the 41 for tracking. Check existing work before any further runs. Previous Karla results and the 3.19 archive can support review.

## Simulator access · 3

| Task | Why it stopped | First check |
|---|---|---|
| [3.2](../_brief/problems.md#L618) SEM defect hunt | The public starter lacks access to the practice simulator. | With an authorized invitation, check that a practice episode opens. [Agent notes](dossiers/3.2.md) |
| [3.3](../_brief/problems.md#L638) SEM metrology | The 16 measurement prompts need the same simulator. | Confirm practice measurements are available with the same access. [Agent notes](dossiers/3.3.md) |
| [3.1](../_brief/problems.md#L595) AFM imaging | The hosted imaging simulator requires a login. | Check for authorized simulator access or an offline release. |

## Missing original data · 6

| Task | Why it stopped | What would unlock it |
|---|---|---|
| [1.21](../_brief/problems.md#L353) Steel segmentation | The public archive differs from the prepared dataset. | The original 170 cropped pairs and the exact 143 training, 20 validation and 7 test assignments. |
| [2.9](../_brief/problems.md#L555) Laser heating | [Two movies](karla-reports/experiments/2.9.md) lack the starter package and exposure details. | Permitted starter files with exposure metadata, pulse schedule, reference data and frame mapping. |
| [1.1](../_brief/problems.md#L4) Diffraction indexing | The original OneDrive TIFFs are restricted. [Prior attempt](karla-reports/experiments/1.1.md) | An authorized copy of the AspirinData frames and reference indexing. |
| [1.12](../_brief/problems.md#L205) AFM image quality | The bundled force example cannot answer the image-quality question. | Silicon images with acquisition metadata and independent quality references. |
| [1.16](../_brief/problems.md#L262) SPARE | The organizer repository returned 404. | A working authorized release with SEM image stacks, frame counts and evaluation rules. |
| [1.22](../_brief/problems.md#L368) Correlative microscopy | [21 measured exports are missing](karla-reports/experiments/1.22.md). The metadata alone gave conflicting alignment. | Matching measured exports and independent reference landmarks. |

## Missing evaluation evidence or trusted software · 4

| Task | Why it stopped | What would unlock it |
|---|---|---|
| [1.18](../_brief/problems.md#L293) Atomic uncertainty | [Available files](karla-reports/experiments/1.18.md) mix validation and hidden evaluation content. | A permitted numeric export of the nine validation groups alone. |
| [1.19](../_brief/problems.md#L309) TileBac | [Model weights and runtime](karla-reports/experiments/1.19.md) lack a verified safe loading path. | A trusted, independently checked model release and isolated dependency checks. Leave untrusted weights unopened. |
| [2.8](../_brief/problems.md#L547) Crystal structure from STEM | [Test rows include answers](karla-reports/experiments/2.8.md). | Label-free inputs, confirmation of no overlap with training and a permitted scoring tool. |
| [3.14](../_brief/problems.md#L810) Novelty or artifact | [Repeatable output](karla-reports/experiments/3.14.md) cannot establish physical accuracy. | Independent labels, a held-out test set and a scoring rule. |

## Missing instrument records · 4

Use permitted offline records only. Installing a reader cannot recreate the measurements. No live hardware runs.

| Task | Missing evidence |
|---|---|
| [3.4](../_brief/problems.md#L659) RAINBOT colour matching | Time series from three plates, reference wells, target colours and held-out evaluation rules. |
| [3.15](../_brief/problems.md#L822) Faster WaveMode imaging | Archived real scans, acquisition conditions and acceptable quality limits. |
| [3.16](../_brief/problems.md#L836) Real tip position | Optical references paired with measurements, contact and travel records. |
| [3.17](../_brief/problems.md#L850) 3D navigation | Sensor point clouds aligned to instrument coordinates and archived operator validation. |

## Download cost · 1

| Task | Why it stopped | First check |
|---|---|---|
| [1.6](../_brief/problems.md#L98) Multiscale tomograms | Approximately 219 GB of remaining archives before extraction. | Check whether a permitted matched subset can reproduce the [slice scoring rule](karla-reports/experiments/1.6.md) before downloading. |

## Already assigned or held · 3

| Task | Status |
|---|---|
| [1.11](../_brief/problems.md#L186) Basement membrane segmentation | Already Frane’s. Continue the existing work on the `frane` branch. |
| 1.26 | Safety hold. Do not start or reassign. |
| 2.11 | Safety hold. Do not start or reassign. |

**Still in the 41** · 1.7 continues with [verified 2D data](karla-reports/recovery/1.7-2.md) only. 1.5 uses recovered temporal data and 2.5 keeps its existing benchmark. Only the extra bulk downloads are deferred for these three.
