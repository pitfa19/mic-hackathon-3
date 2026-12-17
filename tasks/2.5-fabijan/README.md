# 2.5 · Fast TEM image simulation

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L508-L520) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md) · [Worker brief](RESTART.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P0 · high effort · Replayed gain

Generate a seamless atomic-resolution TEM image from a specimen description while reducing simulation cost.

[Data](../../tasks/2.5-fabijan/data) · [Research](../../tasks/2.5-fabijan/research) · [mlm3-physics notes](../../shared/mlm3-physics/BASELINE.md)

**Local evidence** · Full-frame control 0.33875 vs frozen taper 0.33862 and coarse 0 on 17 local specimens. Film only.

Earlier Karla and Slavica experiments used local simulation, four film-only calibration patches and synthetic controls. Full-frame 0.33875 versus tapered 0.33862 established no object-resolution gain. The old CPU limits, GPU restriction and four-patch scope were internal. The earlier conclusion that NOMAD files were inaccessible is superseded.

[Current restart brief](../../tasks/2.5-fabijan/RESTART.md) · Pre-restart review [38](../../archive/swarm/karla-reports/reviews/38.md) · negative. Earlier gain [06](../../archive/swarm/karla-reports/reviews/06.md) still stands. Credit applies only to the replayed comparison.

## Scoring

The 17-specimen score combines particle and crystal resolution, film spectrum and a seam penalty. Report time and peak memory per 1024 × 1024 image.

## Data and access

The organizer advertises 54,400 NeXus patches over 17 specimen types, with object descriptions, mesoscale exit wave, thickness, class maps, optics and multislice targets. The NOMAD anonymous raw directory listed 17 specimen folders, 800 NeXus files per folder (13,600 listed files), totaling about 38.1 GB with the root README. A direct FeOx patch returned HTTP 200 and HDF5 signature bytes. That establishes access to one file header. Full file coverage and contents remain to be verified on Slavica. The task Slack channel supplied no additional release.

## Reproduction

Compare aggregate scores in review 06 and timings in review 38. The 17 individual scores are missing from review 06. Only the sample data description is tracked here. Full replay needs the matching kit and frozen full-frame implementation.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 2.5 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Worker acknowledged on Slavica with personal Codex Astra 6.2 High Fast. Return the first review in the approved brief.
2. Reconcile the 13,600 publicly listed NeXus files with the 54,400 advertised patches.
3. Run the description interface on held-out realizations across all 17 specimens with seam and resource measurements.

## Delivery requirements

Deliver the full-frame generator, official per-specimen scores and matched runtime and memory measurements.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
