# 3.22 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Mini recorded 9/10 automated successes, including 9/9 revised starts in one UCF scenario

All four deliberate wrong turns reportedly recovered. The fixed 1280 × 800 viewport, persistent indicators and unpinned simulator revision limit transfer. Two exploratory sessions consumed the remaining attempts. On synthetic screens, 18 pairs of identical histories required opposite actions. A rule using only the current trace must miss at least 18 of 378. The small-text reader improved four of 21 scenario types, but false stops increased from 20 to 40 on the development panel. No safety claim. On 480 fresh synthetic offset traces, redraw detection completed 400 correctly with 32 false completions. The guard completed 240 correctly without a false completion. Reject redraw detection under the safety rule. Independent local replay (Synthetic histories only). The guard completed 416 of 704 traces with zero false completions. Delta and one-repeat waiting completed 512 and 576 but made 64 and 96 false completions. Retain the guard for this comparison. Independent synthetic checks. Recovery completed 976 of 1,360 traces against 880 for each control. It still made 192 wrong moves. The scorer ignored 752 open or close actions on negative histories. No operational safety claim. Deferral passed 704 of 1,216 offline histories with zero false completions but missed every paired positive. Contradictory histories force at least 256 errors. The 512-error lower bound requires zero false completions and all 128 flexible corrections. The test permitted permanent abstention after rejection. The visible cue reduced errors from 384 to 256 of 1,728 versus permanent lock. Identical opposing histories account for all remaining errors. Three pixel checks identify every valid recovery. The score ignores 1,760 open or close actions on negative histories. Freshness outside this fixture remains unverified. The semantic rule passed 1,280 of 1,472 traces versus 1,216 for the frozen cue. It recovered all 192 distinguishable cases and missed all 192 ambiguous positives. The scorer ignored 357 unnecessary initial opens. Revalidation passed 848 of 976 histories with zero wrong corrections, false completions or avoidable opens. Identical histories forced 64 errors and deadline conflicts forced 64 more. Two-cycle replay remains untested here. Renewal passed 1,040 of 1,232 with zero wrong corrections or false completions. The minimum rises from 128 to 192 errors when wrong corrections are forbidden. Fixed numerical cues could explain recovery. Reject renewal for freshness. With balanced numerical cues it falsely completed every stale copy (128 of 128) and missed 192 feasible recoveries. It made 448 errors in 1,680 histories.

Last review [04](../../archive/swarm/karla-reports/reviews/04.md) · blocked or inconclusive.

## Sources for this handover

[Baseline](../../tasks/3.22-fabijan/baseline) · [Research](../../tasks/3.22-fabijan/research) · [sem-agents notes](../../shared/sem-agents/BASELINE.md)

- [shared/sem-agents/BASELINE.md](../../shared/sem-agents/BASELINE.md)
- [tasks/3.22-fabijan/baseline/scripts/tem322_probe.py](../../tasks/3.22-fabijan/baseline/scripts/tem322_probe.py)
- [archive/swarm/karla-reports/Selection.md](../../archive/swarm/karla-reports/Selection.md)
- [archive/swarm/karla-reports/reviews/04.md](../../archive/swarm/karla-reports/reviews/04.md)
- [tasks/3.22-fabijan/research/zou47-audit.json](../../tasks/3.22-fabijan/research/zou47-audit.json)
- [tasks/3.22-fabijan/research/zou47-audit-0224.json](../../tasks/3.22-fabijan/research/zou47-audit-0224.json)
- [tasks/3.22-fabijan/research/zou47-audit-0235.json](../../tasks/3.22-fabijan/research/zou47-audit-0235.json)
- [tasks/3.22-fabijan/research/zou47-audit-0244.json](../../tasks/3.22-fabijan/research/zou47-audit-0244.json)
- [tasks/3.22-fabijan/research/zou47-audit-0257.json](../../tasks/3.22-fabijan/research/zou47-audit-0257.json)
- [tasks/3.22-fabijan/research/zou47-audit-0316.json](../../tasks/3.22-fabijan/research/zou47-audit-0316.json)
- [tasks/3.22-fabijan/research/zou47-audit-0333.json](../../tasks/3.22-fabijan/research/zou47-audit-0333.json)
- [tasks/3.22-fabijan/research/zou47-audit-0346.json](../../tasks/3.22-fabijan/research/zou47-audit-0346.json)
- [tasks/3.22-fabijan/research/zou47-audit-0357.json](../../tasks/3.22-fabijan/research/zou47-audit-0357.json)
- [tasks/3.22-fabijan/research/zou47-audit-0407.json](../../tasks/3.22-fabijan/research/zou47-audit-0407.json)

## Independent checks

| Wave | Local outcome | Supporting records |
|---|---|---|
| 04 | [Blocked or inconclusive](../../archive/swarm/karla-reports/reviews/04.md) | [Lessons](../../archive/swarm/karla-reports/lessons/04.md) · [Transfers](../../archive/swarm/karla-reports/transfers/04.md) · [Skills](../../archive/swarm/karla-reports/skills/04.md) |

## Research history

A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.

| Version | Report | Supporting records |
|---|---|---|
| 1 | [Experiment](../../tasks/3.22-fabijan/research/experiments/3.22.md) | [Ideas](../../tasks/3.22-fabijan/research/ideas/3.22.md) · [Methods](../../tasks/3.22-fabijan/research/methods/3.22.md) · [Papers](../../tasks/3.22-fabijan/research/papers/3.22.md) · [Plans](../../tasks/3.22-fabijan/research/plans/3.22.md) |

## Candidate methods, including untested ideas

[m-S3-08 · 29](../../archive/swarm/methods.jsonl#L29) · [m-S3-09 · 30](../../archive/swarm/methods.jsonl#L30) · [m-S3-10 · 31](../../archive/swarm/methods.jsonl#L31) · [m-S3-11 · 32](../../archive/swarm/methods.jsonl#L32) · [m-S4-10 · 70](../../archive/swarm/methods.jsonl#L70)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
