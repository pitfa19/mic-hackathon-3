> **Historical snapshot.** Use the [task board](../../README.md) for status and the [team split](../../TEAM.md) for ownership. Automation is paused.

# Frane’s handoff · Graz MIC · 16 December 2026

**15 tasks remain outside the 47-task focus.** The lists below cover 12 deferred tasks, Frane’s 1.11 and two safety holds. For 3.2 and 3.3, the same authorized simulator access could unlock both. For 1.21, check the exact steel dataset split first.

Check [claims](CLAIMS.md), [Frane’s latest notes](NOTES.md) and the [research board](karla-reports/README.md) before starting. Frane welcomes independent comparisons on 3.12, 3.13 and 3.19. Preserve separate results. Keep private datasets, access links and credentials out of Git.

## Five tasks reopened for input checks

These are in the 47. [Access checks](ACCESS.md) are leads. The board records actual admissions and reviews. Earlier blocked verdicts stand until the inputs and results pass review.

| Task | Next check |
|---|---|
| [2.8](../../shared/brief/problems.md#L547) Crystal structure from STEM | Isolate answers from researchers and tuning. Verify disjoint development inputs and a permitted scorer. |
| [1.19](../../shared/brief/problems.md#L309) TileBac | Verify the annotated 640p subset. Leave untrusted weights unopened and skip the full catalog. |
| [1.22](../../shared/brief/problems.md#L368) Correlative microscopy | Verify the 21 measured exports and independent landmarks. Metadata alone gave conflicting alignment. |
| [2.9](../../shared/brief/problems.md#L555) Laser heating | Frane has the starter and a draft. Freeze the independent approach before comparing results. Match exposure details and reference frames. |
| [1.1](../../shared/brief/problems.md#L4) Diffraction indexing | Verify permitted access to the 664 original TIFFs and the reference indexing. |

## Approved volume recovery

The 500 GB cap includes retained files, caches, extraction and working space. The board may lag while the coordinator applies the scope change. Authorization alone does not mean data arrived.

| Task | Next check |
|---|---|
| [1.6](../../shared/brief/problems.md#L98) Multiscale tomograms | Start with one high and medium pair. Verify the [scoring slices](../../tasks/1.6-fabijan/research/experiments/1.6.md) before extending across high volumes. |
| [1.7](../../tasks/1.7-fabijan/research/recovery/1.7-2.md) X-ray and electron microscopy | Keep the planar baseline. Check the original 3D volumes and independent landmarks. |
| 1.5 Light maps | Revalidate the partial file before resuming. Keep the recovered temporal benchmark and check spatial and temporal leakage. |
| 2.5 TEM simulation | Public metadata still marked the additional frames unpublished on 16 December. Keep the existing benchmark until access changes. |

The scorer at revision `07daee43` takes 11, 10 and 11 slices after transforming the lower-resolution volume. For 1.6 and 1.7, keep the full scored region and its interpolation inputs out of fitting or use independent volumes.

## Simulator access · 3

| Task | Why it stopped | First check |
|---|---|---|
| [3.2](../../shared/brief/problems.md#L618) SEM defect hunt | The public starter lacks access to the practice simulator. | With an authorized invitation, check that a practice episode opens. [Agent notes](../../tasks/3.2-lovro/research/dossier.md) |
| [3.3](../../shared/brief/problems.md#L638) SEM metrology | The 16 measurement prompts need the same simulator. | Confirm practice measurements are available with the same access. [Agent notes](../../tasks/3.3-lovro/research/dossier.md) |
| [3.1](../../shared/brief/problems.md#L595) AFM imaging | The hosted imaging simulator requires a login. | Check for authorized simulator access or an offline release. |

## Missing original data · 3

| Task | Why it stopped | What would unlock it |
|---|---|---|
| [1.21](../../shared/brief/problems.md#L353) Steel segmentation | The public archive differs from the prepared dataset. | The original 170 cropped pairs and the exact 143 training, 20 validation and 7 test assignments. |
| [1.12](../../shared/brief/problems.md#L205) AFM image quality | The bundled force example cannot answer the image-quality question. | Silicon images with acquisition metadata and independent quality references. |
| [1.16](../../shared/brief/problems.md#L262) SPARE | The organizer repository returned 404. | A working authorized release with SEM image stacks, frame counts and evaluation rules. |

## Missing evaluation evidence · 2

| Task | Why it stopped | What would unlock it |
|---|---|---|
| [1.18](../../shared/brief/problems.md#L293) Atomic uncertainty | [Available files](../../tasks/1.18-fabijan/research/experiments/1.18.md) mix validation and hidden evaluation content. | A permitted numeric export of the nine validation groups alone. |
| [3.14](../../shared/brief/problems.md#L810) Novelty or artifact | [Repeatable output](../../tasks/3.14-lovro/research/experiments/3.14.md) cannot establish physical accuracy. | Independent labels, a held-out test set and a scoring rule. |

## Missing instrument records · 4

Use permitted offline records only. Installing a reader cannot recreate the measurements. No live hardware runs.

| Task | Missing evidence |
|---|---|
| [3.4](../../shared/brief/problems.md#L659) RAINBOT colour matching | Time series from three plates, reference wells, target colours and held-out evaluation rules. |
| [3.15](../../shared/brief/problems.md#L822) Faster WaveMode imaging | Archived real scans, acquisition conditions and acceptable quality limits. |
| [3.16](../../shared/brief/problems.md#L836) Real tip position | Optical references paired with measurements, contact and travel records. |
| [3.17](../../shared/brief/problems.md#L850) 3D navigation | Sensor point clouds aligned to instrument coordinates and archived operator validation. |

## Already assigned or held · 3

| Task | Status |
|---|---|
| [1.11](../../shared/brief/problems.md#L186) Basement membrane segmentation | Already Frane’s. Continue the existing work on the `frane` branch. |
| 1.26 | Safety hold. Do not start or reassign. |
| 2.11 | Safety hold. Do not start or reassign. |
