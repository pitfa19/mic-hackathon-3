# 1.2 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

25% missing rows, 41.31 → 41.71 dB on 24 SICM frames. Texture fidelity fell.

Horizontal smoothing improved PSNR on all 24 frames but worsened spectrum error on every frame at both dropout rates. Eighteen frames share one series. The separate 39.70 dB baseline used another draw.

Last review [01](../../swarm/karla-reports/reviews/01.md) · local gain. Credit applies only to the replayed comparison.

## Sources for this handover

[recon-a code](../../recon-a) · [Baseline](../../recon-a/BASELINE.md)

- [recon-a/BASELINE.md](../../recon-a/BASELINE.md)
- [recon-a/RESULTS.md](../../recon-a/RESULTS.md)
- [recon-a/run12/split12.json](../../recon-a/run12/split12.json)
- [recon-a/scripts/inpaint12.py](../../recon-a/scripts/inpaint12.py)
- [swarm/karla-reports/reviews/01.md](../../swarm/karla-reports/reviews/01.md)
- [swarm/karla-reports/experiments/1.2-r3.md](../../swarm/karla-reports/experiments/1.2-r3.md)
- [recon-a/fill12/run12.py](../../recon-a/fill12/run12.py)
- [recon-a/run12/m_linear25/run.json](../../recon-a/run12/m_linear25/run.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 01 | [Local gain](../../swarm/karla-reports/reviews/01.md) | [Lessons](../../swarm/karla-reports/lessons/01.md) · [Transfers](../../swarm/karla-reports/transfers/01.md) · [Skills](../../swarm/karla-reports/skills/01.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 4 | No report | [Ideas](../../swarm/karla-reports/ideas/1.2-r4.md) · [Papers](../../swarm/karla-reports/papers/1.2-r4.md) · [Plans](../../swarm/karla-reports/plans/1.2-r4.md) |
| 3 | [Experiment](../../swarm/karla-reports/experiments/1.2-r3.md) | [Ideas](../../swarm/karla-reports/ideas/1.2-r3.md) · [Methods](../../swarm/karla-reports/methods/1.2-r3.md) · [Papers](../../swarm/karla-reports/papers/1.2-r3.md) · [Plans](../../swarm/karla-reports/plans/1.2-r3.md) |
| 2 | [Experiment](../../swarm/karla-reports/experiments/1.2-r2.md) | [Ideas](../../swarm/karla-reports/ideas/1.2-r2.md) · [Methods](../../swarm/karla-reports/methods/1.2-r2.md) · [Papers](../../swarm/karla-reports/papers/1.2-r2.md) · [Plans](../../swarm/karla-reports/plans/1.2-r2.md) |
| 1 | [Experiment](../../swarm/karla-reports/experiments/1.2.md) | [Ideas](../../swarm/karla-reports/ideas/1.2.md) · [Methods](../../swarm/karla-reports/methods/1.2.md) · [Papers](../../swarm/karla-reports/papers/1.2.md) · [Plans](../../swarm/karla-reports/plans/1.2.md) |

[Recovery · 1.2-2.md](../../swarm/karla-reports/recovery/1.2-2.md)

## Original result rows

[baseline-repro-linear · 1](../../swarm/results.jsonl#L1) · [m-S1-03 · 2](../../swarm/results.jsonl#L2) · [m-S1-03+m-S1-02 · 3](../../swarm/results.jsonl#L3)

## Candidate methods, including untested ideas

[m-S1-01 · 1](../../swarm/methods.jsonl#L1) · [m-S1-02 · 2](../../swarm/methods.jsonl#L2) · [m-S1-03 · 3](../../swarm/methods.jsonl#L3) · [m-S1-04 · 4](../../swarm/methods.jsonl#L4) · [m-S1-05 · 5](../../swarm/methods.jsonl#L5) · [m-S1-06 · 6](../../swarm/methods.jsonl#L6) · [m-S1-07 · 7](../../swarm/methods.jsonl#L7) · [m-S1-08 · 8](../../swarm/methods.jsonl#L8) · [m-S1-13 · 13](../../swarm/methods.jsonl#L13) · [m-S1-14 · 14](../../swarm/methods.jsonl#L14) · [m-S1-17 · 17](../../swarm/methods.jsonl#L17) · [m-S1-18 · 18](../../swarm/methods.jsonl#L18) · [m-S1-19 · 19](../../swarm/methods.jsonl#L19) · [m-S1-20 · 20](../../swarm/methods.jsonl#L20) · [m-S1-21 · 21](../../swarm/methods.jsonl#L21) · [m-P1L-01 · 161](../../swarm/methods.jsonl#L161) · [m-P1L-02 · 162](../../swarm/methods.jsonl#L162) · [m-P1L-03 · 163](../../swarm/methods.jsonl#L163) · [m-P1L-04 · 164](../../swarm/methods.jsonl#L164) · [m-P1L-05 · 165](../../swarm/methods.jsonl#L165) · [m-P1L-08 · 168](../../swarm/methods.jsonl#L168)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
