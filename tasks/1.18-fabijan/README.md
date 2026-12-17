# 1.18 · Check atomic measurements after denoising

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L293-L307) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P2 · medium effort · Baseline

Flag enhanced images where atom detection or position measurements become unreliable.

[Solutions](../../tasks/1.18-fabijan/solutions) · [Research](../../tasks/1.18-fabijan/research) · [dl4em notes](../../shared/dl4em/BASELINE.md)

**Local evidence** · Historical experimental F1 fell from 0.9436 to 0.9274 after smoothing across ten images.

Smoothing improved matched position error from 0.4103 to 0.2609 pixels but doubled misses from 25 to 51. The synthetic test improved from 0.8429 to 0.9692 F1. The experimental reversal makes transfer the main issue. The synthetic ranking gain failed to replicate. At matched retention, loss rose from 0.02283 to 0.02313 on 24 fresh groups. Keep the confidence baseline. Independent synthetic replay measured loss of 0.020053 for change ranking and 0.020042 for excess. Keep the confidence baseline under the selection rule. Independent synthetic check. Stability added 18 and 17 misses against change at 50% and 75% coverage respectively. Independent synthetic check. Penalizing unmatched peaks improved recall at both coverage levels but reduced precision. Independent synthetic check. Precision improved at both coverage levels but misses rose by eight and eleven respectively. Retain the control. Independent synthetic check. At four retained variants, suppression added 24 false detections and 27 misses versus prominence. At six it added 28 and 20. Full coverage was unchanged. Persistence missed two more points at each coverage on the same synthetic scene. False calls stayed unchanged. Adaptive detection removed 683 false calls at full coverage but missed 17 additional points. Precision rose from 94.61% to 97.61%.

Last review [05](../../archive/swarm/karla-reports/reviews/05.md) · blocked or inconclusive.

## Scoring

Use one fixed finder, match columns one-to-one within two pixels and report missing and extra columns, position error and error at retained coverage. Keep scene variants grouped.

## Data and access

Both raw files are on Fabijan’s laptop and match the published sizes and MD5 values. The prepared ladder-30 set lists 108 validation images in nine groups and 252 test images in 21 groups, with no shared group. The ten experimental images are prepared separately. Karla verified the 41,089,350-byte experimental ZIP. A standalone numeric validation export is still needed there.

## Reproduction

From dl4em/michack3-trustworthy-atoms, the ladder-30 manifest separates validation from test by group. Use the nine validation groups only. The historical laptop numbers have no replay yet.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.18 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Replay raw and smoothed detection on the nine validation groups with the fixed finder and two-pixel matching.
2. Build the reliability flag and coverage curves on validation groups only.
3. Run the experimental transfer check once, after the flag is frozen.

## Delivery requirements

The notebook still needs grouped validation, failure overlays, coverage curves and a separate authorized transfer check.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
