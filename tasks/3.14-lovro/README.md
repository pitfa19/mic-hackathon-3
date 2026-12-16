# 3.14 · Novelty or imaging artifact

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L810-L820) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Deferred** · [Lovro](../../team/LOVRO.md) · P2 · high effort · Blocked

Distinguish physically meaningful spectral anomalies from acquisition artifacts.

[Baseline](../../tasks/3.14-lovro/baseline) · [Results](../../tasks/3.14-lovro/results) · [Research](../../tasks/3.14-lovro/research) · [active-a notes](../../shared/active-a/BASELINE.md)

**Local evidence** · Synthetic novelty recall 1.000 at full strength, 0.003 at half strength. Physical labels missing.

The detector loses weak patches before classification. On the real 1.7 µm scan, PCA and Isolation Forest agreed on only 68 of 200 flagged pixels. Repeated outputs establish consistency alone.

Last review [14](../../archive/swarm/karla-reports/reviews/14.md) · blocked or inconclusive.

## Scoring

No organizer labels, split or scorer are documented. Report class recall and end-to-end accuracy separately on synthetic injections.

## Data and access

Four mexpsimu presets contain spectra without independent physical novelty labels.

## Reproduction

Compare the ten-seed strength sweep in active-a/BASELINE.md with baseline_314.py and the four-preset report. Physical accuracy cannot be reconstructed.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.14 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Keep deferred until independently labeled real patches and an evaluation split are available.

## Delivery requirements

Provide an outlier classifier for the active learning loop and separate measured physical performance from synthetic checks.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
