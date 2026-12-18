# 1.12 · Grade silicon AFM scans

[All tasks](../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L205-L218) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md) · [Worker brief](RESTART.md)

**Done** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Preliminary

Grade silicon AFM scan quality as an offline optimization reward. Report possible tip wear separately with uncertainty.

[Baseline](../../tasks/1.12/baseline) · [Solutions](../../tasks/1.12/solutions) · [Results](../../tasks/1.12/results) · [nanosurf notes](../../shared/nanosurf/BASELINE.md)

**Local evidence** · Across 40 silicon scans, the candidate assigned lower quality to every one of 280 blur-then-noise alterations and preserved all 480 prior ordering checks. The fixed scorer incorrectly rewarded 276 alterations. All 35 same-location repeat pairs aligned.

Hillclimb mean pass rate over seven checks rose from 0.857 to 0.960 on validation and 0.799 to 0.915 on the nominal holdout. All 40 scans were seen in design. Four changes followed verifier results on both splits. The detail component correlated with repeat reproducibility at 0.85 to 0.89 across 30 scans. Twelve of 28 holdout repeat-ranking checks failed for both scorers. Stripe sensitivity and physical wear remain unresolved. Prior team limits on starts, compute time, downloads and thresholds applied only to historical experiments.

No independent review in this snapshot.

## Scoring

Assess whether a quality score rewards reproducible silicon surface detail and penalizes noise or artifacts. Use aligned repeat measurements as real evidence and describe their limitations. Scores on injected defects and on synthetic fixtures are separate diagnostics. No organizer quality or tip-wear labels or numeric scorer are documented.

## Data and access

The official Google Drive listing and the two Karla raw directories matched on all 40 filenames and byte lengths, totaling 902,502,480 bytes. Albert, Clara and Diana have eight scans each and Bob has 16. The 500 × 500 WaveMode scans cover 1 µm square in both directions. Use item_name and scanner offsets within session to identify repeats. The meanings of the series names and probe history are unconfirmed. Fabijan sent the separate public-figure permission request on 17 December at 13:22 CET. No reply was located in the checked FER Outlook thread.

## Reproduction

[Checkout requirements](../../REPRODUCIBILITY.md#task-1-12) · [Submission checklist](../../SUBMISSION.md)

From the repository root run `python3 -B tools/reproduce.py 1.12 --details`. [Replay files and scope](reproduction/)

**Original run notes**

On Karla use restart/README.md in silicon-scan-quality and results/REPORT.md for all-scan scores, 35 pair records, 880 usable signal records, exposure and verifier details. The first review and scan-derived images are private.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.12 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Fabijan can decide how strongly the reward should penalize feedback lag and row stripes, and whether to use the feedback channel only as a diagnostic.

## Delivery requirements

Private offline package complete with quality scores, repeats, uncertainty, limitations and replay. No wear labels were available. Session lag trends could also reflect drift or loop settling. Keep scan-derived figures private pending public-use permission.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
