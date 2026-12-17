# 1.12 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Across 40 silicon scans, the candidate assigned lower quality to every one of 280 blur-then-noise alterations and preserved all 480 prior ordering checks. The fixed scorer incorrectly rewarded 276 alterations. All 35 same-location repeat pairs aligned.

Hillclimb mean pass rate over seven checks rose from 0.857 to 0.960 on validation and 0.799 to 0.915 on the nominal holdout. All 40 scans were seen in design. Four changes followed verifier results on both splits. The detail component correlated with repeat reproducibility at 0.85 to 0.89 across 30 scans. Twelve of 28 holdout repeat-ranking checks failed for both scorers. Stripe sensitivity and physical wear remain unresolved. Prior team limits on starts, compute time, downloads and thresholds applied only to historical experiments.

No independent review in this snapshot.

## Sources for this handover

[Baseline](../../tasks/1.12-fabijan/baseline) · [Solutions](../../tasks/1.12-fabijan/solutions) · [Results](../../tasks/1.12-fabijan/results) · [nanosurf notes](../../shared/nanosurf/BASELINE.md)

- [tasks/1.12-fabijan/RESTART.md](../../tasks/1.12-fabijan/RESTART.md)
- [tasks/1.12-fabijan/results/restart-verification.md](../../tasks/1.12-fabijan/results/restart-verification.md)
- [shared/nanosurf/BASELINE.md](../../shared/nanosurf/BASELINE.md)
- [tasks/1.12-fabijan/baseline/t112_quality.py](../../tasks/1.12-fabijan/baseline/t112_quality.py)
- [archive/swarm/DEFERRED.md](../../archive/swarm/DEFERRED.md)
- [archive/swarm/karla-reports/Selection.md](../../archive/swarm/karla-reports/Selection.md)
- [shared/nanosurf/NEW_DATA_2026-12-17.md](../../shared/nanosurf/NEW_DATA_2026-12-17.md)
- [tasks/1.12-fabijan/solutions/silicon/README.md](../../tasks/1.12-fabijan/solutions/silicon/README.md)
- [tasks/1.12-fabijan/solutions/silicon/review.json](../../tasks/1.12-fabijan/solutions/silicon/review.json)

## Candidate methods, including untested ideas

[m-P1L-03 · 163](../../archive/swarm/methods.jsonl#L163) · [m-P1L-05 · 165](../../archive/swarm/methods.jsonl#L165)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
