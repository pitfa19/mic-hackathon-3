# 1.20 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Independent synthetic review, 40,417 shared pairs. Mean absolute error was 0.255 pm for U-Net, 0.448 pm for Atomap with the same fit and 2.990 pm for standard Atomap.

U-Net found all 23,699 eligible columns with no extras and beat equally refined Atomap on seven of eight review geometries. On the supplied crystal, the adaptive fit traded higher error on unchanged spacings (1.017 vs 0.699 pm across all pairs) for better recovery of an imposed 5 pm shift (4.847 vs 3.049 pm). The review used a single family of simulated structures.

[Independent synthetic review](../../tasks/1.20-fabijan/solutions/metrology/evidence/audit/summary.csv) · Separate from the archived review counts.

## Sources for this handover

[Baseline](../../tasks/1.20-fabijan/baseline) · [Solutions](../../tasks/1.20-fabijan/solutions) · [Data](../../tasks/1.20-fabijan/data) · [Research](../../tasks/1.20-fabijan/research) · [recon-a notes](../../shared/recon-a/BASELINE.md)

- [tasks/1.20-fabijan/solutions/metrology/README.md](../../tasks/1.20-fabijan/solutions/metrology/README.md)
- [tasks/1.20-fabijan/solutions/metrology/evidence/metrics.csv](../../tasks/1.20-fabijan/solutions/metrology/evidence/metrics.csv)
- [tasks/1.20-fabijan/solutions/metrology/evidence/curves.csv](../../tasks/1.20-fabijan/solutions/metrology/evidence/curves.csv)
- [tasks/1.20-fabijan/solutions/metrology/evidence/audit/summary.csv](../../tasks/1.20-fabijan/solutions/metrology/evidence/audit/summary.csv)
- [tasks/1.20-fabijan/solutions/metrology/evidence/audit/contrasts.csv](../../tasks/1.20-fabijan/solutions/metrology/evidence/audit/contrasts.csv)
- [tasks/1.20-fabijan/solutions/metrology/evidence/response.png](../../tasks/1.20-fabijan/solutions/metrology/evidence/response.png)
- [tasks/1.20-fabijan/solutions/metrology/audit.py](../../tasks/1.20-fabijan/solutions/metrology/audit.py)
- [tasks/1.20-fabijan/solutions/metrology/run.sh](../../tasks/1.20-fabijan/solutions/metrology/run.sh)
- [shared/recon-a/BASELINE.md](../../shared/recon-a/BASELINE.md)
- [shared/recon-a/RESULTS.md](../../shared/recon-a/RESULTS.md)
- [tasks/1.20-fabijan/baseline/scripts/peaks120.py](../../tasks/1.20-fabijan/baseline/scripts/peaks120.py)
- [tasks/1.20-fabijan/solutions/atoms120/unet120.py](../../tasks/1.20-fabijan/solutions/atoms120/unet120.py)
- [tasks/1.20-fabijan/research/mini/1.20/20261216-1427/summary.md](../../tasks/1.20-fabijan/research/mini/1.20/20261216-1427/summary.md)
- [archive/swarm/karla-reports/Selection.md](../../archive/swarm/karla-reports/Selection.md)

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|

[Mini · summary.md](../../tasks/1.20-fabijan/research/mini/1.20/20261216-1427/summary.md)

## Original result rows

[baseline-repro · 4](../../archive/swarm/results.jsonl#L4)

## Candidate methods, including untested ideas

[m-P1L-08 · 168](../../archive/swarm/methods.jsonl#L168) · [m-P1L-09 · 169](../../archive/swarm/methods.jsonl#L169)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
