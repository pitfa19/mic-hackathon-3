# 1.1 · Aspirin diffraction indexing

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L4-L14) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Baseline

Assign reflection indices consistently when two crystal axes differ by only 0.3%.

[Baseline](../../tasks/1.1-fabijan/baseline) · [Data](../../tasks/1.1-fabijan/data) · [Research](../../tasks/1.1-fabijan/research) · [data-access-a notes](../../shared/data-access-a/BASELINE.md)

**Local evidence** · 663/664 frames had at least 20 candidate spots on the laptop. Indexing remains untested.

The detector found 127,788 spots. That says little about whether each frame has the correct axis assignment. The detector also checks saturation at 255 on 32-bit images. On 144 distinguishable synthetic frames the selected aspect fit made eight mistakes, least squares made 49 and the penalized switch made four. The switch also made fewer mistakes on the earlier two panels. Original diffraction frames remain unavailable. Independent local replay (synthetic diagnostic). Indexing errors fell from 81 to 54, but aligned distortion still regressed. Independent synthetic check. Shared calibration made 13 errors in 480 distinguishable synthetic frames against 46 for disk fitting. All 96 ambiguous frames retained half loss. Independent synthetic check. Partial pooling made 91 wrong choices in 1,920 frame conditions, against 247 for full sharing and 332 for separate disk fits. At zero drift full sharing won by one. Independent synthetic check. Partial pooling made 163 branch errors across 1,912 distinguishable conditions, versus 328 for disk and 391 for full pooling. At the largest calibration jump it made 33 errors near the boundary versus 21 for disk. Independent synthetic replay. Detecting calibration jumps cut wrong branches from 189 to 119 of 1,916 compared with partial pooling. The paired reduction was 3.65 percentage points, with a 95% interval of 2.47 to 4.91. Eighteen individual cases regressed. Independent synthetic replay. Two changes reduced errors from 227 to 114 in 1,916 distinguishable observations. The no-change control rose from 11 to 12 errors in 479, failing the frozen requirement. Synthetic replay. Switch made 370 errors against 515 for partial and 358 for unconditional two. All 58 replay checks passed. Earlier directional vetoes stand. In 3,346 distinguishable synthetic observations, fitting a separate final calibration made 308 errors versus 489 for partial and 300 for two. Three placebo checks and two independent-direction checks failed.

Last review [34](../../archive/swarm/karla-reports/reviews/34.md) · blocked or inconclusive.

## Scoring

Use only the unit-cell dimensions and angles. The organizers try to solve the aspirin structure from the indexed reflections and intensities. No local reference score exists.

## Data and access

All 664 original TIFFs are on Fabijan’s laptop under data-access-a/d11/data/AspirinData/raw. Each file is 1,048,710 bytes, consistent with 512×512 32-bit frames. The Karla copy stayed empty, which caused the earlier stop. No independent indexing reference exists. A CSD aspirin structure file sits beside the frames and must stay out of fitting.

## Reproduction

With verified originals under data-access-a/d11/data/AspirinData/raw, run python3 peaks11.py from data-access-a and compare the frame count and median of 158 spots. This checks detection only.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.1 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Compare both axis assignments on identical spots using metric residuals without structural information.
2. Check consistency across frames and export the usable reflections with rejection reasons.
3. Check the exported reflections against the bundled CSD aspirin structure only after indexing is frozen.

## Delivery requirements

Supply runnable software, instructions and a reflection table containing h, k, l and intensity. Structure recovery remains unchecked.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
