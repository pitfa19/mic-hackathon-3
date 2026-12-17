# 1.12 · Grade silicon AFM scans

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L205-L218) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Preliminary

Grade silicon AFM scan quality as an offline optimization reward. Report possible tip wear separately with uncertainty.

[Baseline](../../tasks/1.12-fabijan/baseline) · [Solutions](../../tasks/1.12-fabijan/solutions) · [nanosurf notes](../../shared/nanosurf/BASELINE.md)

**Local evidence** · All 40 silicon scans were used. On eight Clara scans the score ordered 96/96 injected degradation steps correctly. It also rewarded a synthetic blurred-and-noisy image above its original. Physical tip wear is unverified.

The original laptop baseline used a polymer example. Karla ran the real silicon scorer on forward/backward topography, with 32 lead scans and eight Clara review scans. The mini coordinated replay. Header locations and sessions identify 35 candidate same-location pairs. Of 21 adjacent same-location pairs checked, 15 exceeded the held-patch correlation threshold. The other 14 nonadjacent pairs lack a frozen registration result. No warning fired for any of the 16 Clara noise or 16 spike injections. Later mini/Karla rounds tested generated cases. Historical team constraints included 18 lead starts, six review starts, 65 compute minutes, a 1.1 GiB acquisition cap and fixed thresholds on this grid. In Albert_A_1, both directions also contain deflection, scanner position, controller signals and WaveMode baseline. The packaged scorer reads only Topography.

No independent review in this snapshot.

## Scoring

Assess whether a quality score rewards reproducible silicon surface detail and penalizes noise or artifacts. Use aligned repeat measurements as real evidence and describe their limitations. Scores on injected defects and on synthetic fixtures are separate diagnostics. No organizer quality or tip-wear labels or numeric scorer are documented.

## Data and access

The official Google Drive listing and the two Karla raw directories matched on all 40 filenames and byte lengths, totaling 902,502,480 bytes. Albert, Clara and Diana have eight scans each and Bob has 16. The 500 × 500 WaveMode scans cover 1 µm square in both directions. Use item_name and scanner offsets within session to identify repeats. The meanings of the series names and probe history are unconfirmed. Fabijan sent the separate public-figure permission request on 17 December at 13:22 CET. No reply was located in the checked FER Outlook thread.

## Reproduction

From solutions/silicon run python3 -B check_review.py for the saved comparison. The README documents replay from the original silicon files.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.12 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Score all 40 silicon scans offline on Karla using the recorded channels in both directions. Compare against the frozen topography-only baseline.
2. Attempt all 35 repeat pairs and show private coverage, a convincing repeat, an ambiguous pair and the blur-plus-noise counterexample.
3. Deliver per-scan quality scores and confidence, repeat evidence and replay commands. Document possible wear separately.

## Delivery requirements

Provide an image-quality score with examples showing how it distinguishes reproducible surface detail from noise and artifacts. Report when the reward fails and what the evidence can support about tip degradation.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
