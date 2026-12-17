# 1.20 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

On ten simulated geometries, mean spacing error was 0.373 pm clean and 0.559 pm noisy, versus 0.571 and 0.750 pm for Atomap with the same fit.

Averaging across repeated rows helps estimate periodic spacings. In a separate test, it retained only 0.400 pm of an isolated 7 pm shift. The local fit before averaging recovered 6.941 pm. The independent synthetic review gave 0.255 pm vs 0.448 pm over 40,417 shared pairs. No experimental or α-phase validation. On 40 new synthetic geometries, cross-prediction lowered average error from 0.4760 to 0.4291 pm but raised multi-site motion error from 0.7693 to 1.8037 pm. All three candidates failed both local motion checks. Independent local replay (synthetic diagnostic). Motion correction reduced error by 23.64% against A0. The earlier multi-site failure still prevents promotion. Independent synthetic check. Sharing motion reduced error on active clusters from 0.771 to 0.499 pm. The overall reduction remained uncertain and the static, isolated and smooth subsets worsened. Independent synthetic check. Conditional fitting reduced overall error from 0.33706 to 0.33361 pm against probability. The stricter clustered comparison passed replay after failing both earlier panels. Independent synthetic replay. Omitting three sites from the background fit worsened active error on 28 of 48 clustered geometries versus conditional fitting. The average change against Birch was inconclusive. No sites were missed. Synthetic replay increased clustered error from 0.72260 to 0.73894 pm against conditional fitting. The paired 95% increase interval was 0.00630 to 0.02769 pm. Curvature cut clustered error from 0.651523 to 0.651094 pm versus conditional. The adjusted upper difference of +0.004306 pm leaves improvement uncertain.

[Independent synthetic review](../../tasks/1.20-fabijan/solutions/metrology/evidence/audit/summary.csv) · Separate from the archived review counts.

## Sources for this handover

[Baseline](../../tasks/1.20-fabijan/baseline) · [Solutions](../../tasks/1.20-fabijan/solutions) · [Data](../../tasks/1.20-fabijan/data) · [Research](../../tasks/1.20-fabijan/research) · [recon-a notes](../../shared/recon-a/BASELINE.md)

- [tasks/1.20-fabijan/solutions/metrology/evidence/stress_metrics.csv](../../tasks/1.20-fabijan/solutions/metrology/evidence/stress_metrics.csv)
- [tasks/1.20-fabijan/solutions/metrology/evidence/stress_local.csv](../../tasks/1.20-fabijan/solutions/metrology/evidence/stress_local.csv)
- [tasks/1.20-fabijan/solutions/metrology/evidence/stress_contrasts.csv](../../tasks/1.20-fabijan/solutions/metrology/evidence/stress_contrasts.csv)
- [tasks/1.20-fabijan/solutions/metrology/evidence/stress_curves.csv](../../tasks/1.20-fabijan/solutions/metrology/evidence/stress_curves.csv)
- [tasks/1.20-fabijan/solutions/metrology/evidence/replay_diff.txt](../../tasks/1.20-fabijan/solutions/metrology/evidence/replay_diff.txt)
- [tasks/1.20-fabijan/solutions/metrology/evidence/replay_m4.sha256](../../tasks/1.20-fabijan/solutions/metrology/evidence/replay_m4.sha256)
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
- [tasks/1.20-fabijan/research/zou47-confirmation.json](../../tasks/1.20-fabijan/research/zou47-confirmation.json)
- [tasks/1.20-fabijan/research/zou47-audit-0235.json](../../tasks/1.20-fabijan/research/zou47-audit-0235.json)
- [tasks/1.20-fabijan/research/zou47-audit-0257.json](../../tasks/1.20-fabijan/research/zou47-audit-0257.json)
- [tasks/1.20-fabijan/research/zou47-audit-0333.json](../../tasks/1.20-fabijan/research/zou47-audit-0333.json)
- [tasks/1.20-fabijan/research/zou47-audit-0417.json](../../tasks/1.20-fabijan/research/zou47-audit-0417.json)
- [tasks/1.20-fabijan/research/zou47-audit-0508.json](../../tasks/1.20-fabijan/research/zou47-audit-0508.json)
- [tasks/1.20-fabijan/research/zou47-audit-0624.json](../../tasks/1.20-fabijan/research/zou47-audit-0624.json)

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
