# 3.14 · Novelty or imaging artifact

[All tasks](../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L810-L820) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Deferred** · [Lovro](../../team/LOVRO.md) · P2 · high effort · Negative

Distinguish physically meaningful spectral anomalies from acquisition artifacts.

[Baseline](../../tasks/3.14/baseline) · [Results](../../tasks/3.14/results) · [Research](../../tasks/3.14/research) · [active-a notes](../../shared/active-a/BASELINE.md)

**Local evidence** · Simulation on stored spectra: asking more questions gave 0.148 correct decisions per cost unit, below 0.177 for PCA alone.

Two rounds with fresh injected cases missed their main limits. Asking again cost more than it gained. With the questions tried, fixed contamination looks the same as a real local change. Nothing here measures physical discovery.

Last review [14](../../archive/swarm/karla-reports/reviews/14.md) · blocked or inconclusive.

## Scoring

No organizer labels, split or scorer are documented. Report class recall and end-to-end accuracy separately on synthetic injections.

## Data and access

Four mexpsimu presets contain spectra without independent physical novelty labels.

## Reproduction

[Checkout requirements](../../REPRODUCIBILITY.md#task-3-14) · [Submission checklist](../../SUBMISSION.md)

Compare the ten-seed strength sweep in active-a/BASELINE.md with baseline_314.py and the four-preset report. Physical accuracy cannot be reconstructed.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.14 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Write it up as an honest negative result with the table of which question separates which case, or leave it out.

## Delivery requirements

Provide an outlier classifier for the active learning loop and separate measured physical performance from synthetic checks.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
