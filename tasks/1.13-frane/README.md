# 1.13 · Segment force spectroscopy maps

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L220-L232) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Frane](../../team/FRANE.md) · P1 · medium effort · Preliminary

Divide a spatial grid of force curves into regions and estimate how many materials are present.

[Baseline](../../tasks/1.13-frane/baseline) · [Solutions](../../tasks/1.13-frane/solutions) · [Research](../../tasks/1.13-frane/research) · [nanosurf notes](../../shared/nanosurf/BASELINE.md)

**Local evidence** · Real maps with a known recipe (10 maps, 7 independent samples): ours names the right count on 7 maps (5 of 7 samples), the trivial rule Otsu on adhesion, always 2, on 9 (6 of 7). All 3 misses are block copolymers answered confident 1. A post-hoc not sure 1-2 rule (set after seeing one locked map) cut confident wrong answers on 144 new simulated maps from 25 to 11, but turned 20 of 20 correct one-material gradient maps into not sure.

Locked scoring of 20 maps is unchanged and never repeated. Simulator is circular (materials built from the measured features). Locked simulations 8 of 8 exact; 120 fresh maps 119. Harder simulators: 12 % contrast 2 of 10 exact with 6 confident wrong; tip wear 4 of 10. On 144 new maps the locked answer is right 80, unsure 39, confident wrong 25; version 2 right 60, unsure 73, confident wrong 11. SBS-PS map: 2 regions, boundary uncertainty above 0.5 on 1 percent of pixels. Cross-scan ARI 0.959 on one development pair. Earlier results kept: four clusters, silhouette 0.577 and direction ARI 0.397; rank scaling reduced both to 0.214 and 0.164. One-sided clipping also lost on both criteria. A separate two-cluster smoothing experiment reached ARI 0.540 but sacrificed separation. Different cluster counts prevent a direct comparison. Edge weighting improved direction agreement in all six replay blocks. Agreement between directions does not establish material identity. Fabijan's audits, independent local replay (synthetic diagnostic): plain spatial clustering beat boundary adaptation on all 12 maps. Independent synthetic check: alignment increased shifted agreement from 0.364 to 0.783 but failed the cluster separation requirement. No independent review of the final version beyond one review whose fixes are included.

Last review [04](../../archive/swarm/karla-reports/reviews/04.md) · negative.

## Scoring

Compare cluster separation by silhouette and agreement between scan directions by adjusted Rand index (ARI). Neither metric establishes material identity.

## Data and access

Nanosurf package SBS-PS example (MIT). Zenodo record 15326266 force-volume maps (CC BY-NC-ND 4.0): numbers only, no picture or pixel stored. Bruker PeakForce maps from 4TU.ResearchData (CC BY-NC-SA 4.0): numbers only. Truth counts are recipes, not measured labels.

## Reproduction

In tasks/1.13-frane/solutions/frane run uv run reproduce.py (10 s, saved files only). Add --rerun with scipy, scikit-learn, h5py and nanosurf to re-score the 144 new maps. python3 v2/segment_v2.py SBS-PS prints the locked and version 2 answer. Tests: python3 -m unittest discover -s . -p test_*.py. The older four-cluster baseline is tasks/1.13-frane/baseline/t113_segment.py.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.13 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Frane writes the paper text, description and listed owner notes in submission/OWNER_TODO.md. No video.
2. Test on a second Nanosurf file and on own AFM maps with a known recipe, including a PS-b-PMMA sample.
3. Compare the regions with an independent chemical channel (Bruker AFM-IR) as numbers only, if allowed.

## Delivery requirements

Package in submission/ with a two page paper (prose slots empty), figures, REVIEW.md and OWNER_TODO.md. No video. Nothing public or submitted.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
