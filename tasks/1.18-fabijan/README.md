# 1.18 · Check atomic measurements after denoising

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L293-L307) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P2 · medium effort · Baseline

Measure which atomic columns enhancement loses, adds or shifts in scanning transmission electron microscopy images, and flag unreliable measurements.

[Solutions](../../tasks/1.18-fabijan/solutions) · [Research](../../tasks/1.18-fabijan/research) · [dl4em notes](../../shared/dl4em/BASELINE.md)

**Local evidence** · On ten labeled experimental images, smoothing increased misses from 25 to 51 and reduced mean position error among matched columns from 0.4103 to 0.2609 pixels. Raw and smoothed detection F1 were 0.9436 and 0.9274.

The Apple M5 laptop ran the organizer baseline. On the 21-scene synthetic test subset smoothing increased F1 from 0.8429 to 0.9692. All ten real images passed the image-level F1 threshold with both settings. Karla later tested alternatives on private synthetic scenes. The separate-export requirement, closed real-data evaluation, fixed run allowances and tenfold recovery target were internal choices. These runs did not establish experimental transfer.

[Current restart brief](../../tasks/1.18-fabijan/RESTART.md) · Pre-restart review [05](../../archive/swarm/karla-reports/reviews/05.md) · blocked or inconclusive.

## Scoring

Use the same finder on raw and enhanced images. The organizer scorer matches coordinates one-to-one within two pixels. Report missing and extra columns, matched position error, full coverage, and failure rate and reliable yield at 25%, 50%, 75% and 100% requested image coverage. Image success is F1 of at least 0.8. Group variants by scene and freeze on development data before experimental evaluation.

## Data and access

The catalog includes ten labeled ParticleLocSeg experimental images, the 500-scene noise ladder with 12 variants per scene, optional 10,000-image synthetic training data and optional Wei raw transfer. The current organizer importer retains 94 of 104 Wei experimental records. The laptop prepared 30 ladder scenes. Karla has an additional 968-TIFF ZIP and two complete weight files. See the audit for file roles and cache status.

## Reproduction

Use organizer revision cd3a2869 or a documented successor. Its downloader verifies source files, and its converter writes numeric arrays and grouped manifests. Replay the historical ten-image and 30-scene baseline with the official scorer. Record any newly evaluated data and preserve earlier split exposure.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.18 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Worker running on Karla with personal Codex Astra 6.2 High Fast. Verify the input inventory and replay the exposed baseline.
2. Show the paired experimental failure review and all-ten counts while organizer-data recovery proceeds.
3. Evaluate the frozen method on the full grouped ladder and corrected Wei transfer set and deliver the reproducible organizer package.

## Delivery requirements

The organizer asks for a runnable method and environment instructions, coordinate and confidence CSV, full and selective scores, a raw/enhanced overlay showing at least one failure, and a short scientific interpretation.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
