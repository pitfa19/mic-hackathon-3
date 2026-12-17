# 1.21 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Public steel proxy, 144 training and 20 validation images. Mean overlap rose from 0.680 for smoothed Otsu to 0.760 for gradient boosting.

The classifier improved overlap on all 20 images. Mean absolute phase fraction error fell from 6.68 to 4.83 percentage points. The control selected blur and polarity on training images. The model sampled 3,000 labelled pixels per training image. Both used the same masks and ignored damage and unlabelled pixels. Plain Otsu reproduced 0.633. Earlier U-Net validation reached 0.812 under a separate protocol, so this does not establish a new overall best. See research/public-1217/evidence.json for the prior comparisons and limitations.

No independent review in this snapshot.

## Sources for this handover

[Baseline](../../tasks/1.21-fabijan/baseline) · [Research](../../tasks/1.21-fabijan/research) · [llm-ml notes](../../shared/llm-ml/BASELINE.md)

- [shared/llm-ml/BASELINE.md](../../shared/llm-ml/BASELINE.md)
- [tasks/1.21-fabijan/baseline/t121_b0.py](../../tasks/1.21-fabijan/baseline/t121_b0.py)
- [tasks/1.21-fabijan/baseline/t121/1.21_README.md](../../tasks/1.21-fabijan/baseline/t121/1.21_README.md)
- [tasks/1.21-fabijan/baseline/t121/zip_listing.json](../../tasks/1.21-fabijan/baseline/t121/zip_listing.json)
- [archive/swarm/DEFERRED.md](../../archive/swarm/DEFERRED.md)
- [tasks/1.21-fabijan/baseline/t121/proxy-split.json](../../tasks/1.21-fabijan/baseline/t121/proxy-split.json)
- [tools/public_inputs.json](../../tools/public_inputs.json)
- [tools/verify_input.py](../../tools/verify_input.py)
- [tasks/1.21-fabijan/research/zou47-replay.json](../../tasks/1.21-fabijan/research/zou47-replay.json)
- [tasks/1.21-fabijan/research/zou47-audit-0158.json](../../tasks/1.21-fabijan/research/zou47-audit-0158.json)
- [tasks/1.21-fabijan/research/zou47-audit-0224.json](../../tasks/1.21-fabijan/research/zou47-audit-0224.json)
- [tasks/1.21-fabijan/research/zou47-audit-0244.json](../../tasks/1.21-fabijan/research/zou47-audit-0244.json)
- [tasks/1.21-fabijan/research/zou47-audit-0304.json](../../tasks/1.21-fabijan/research/zou47-audit-0304.json)
- [tasks/1.21-fabijan/research/zou47-audit-0333.json](../../tasks/1.21-fabijan/research/zou47-audit-0333.json)
- [tasks/1.21-fabijan/research/zou47-audit-0413.json](../../tasks/1.21-fabijan/research/zou47-audit-0413.json)
- [tasks/1.21-fabijan/research/zou47-audit-0517.json](../../tasks/1.21-fabijan/research/zou47-audit-0517.json)
- [tasks/1.21-fabijan/research/zou47-audit-0620.json](../../tasks/1.21-fabijan/research/zou47-audit-0620.json)
- [tasks/1.21-fabijan/research/public-1217/evidence.json](../../tasks/1.21-fabijan/research/public-1217/evidence.json)
- [tasks/1.21-fabijan/research/public-1217/seg.py](../../tasks/1.21-fabijan/research/public-1217/seg.py)

## Candidate methods, including untested ideas

[m-S6-05 · 45](../../archive/swarm/methods.jsonl#L45) · [m-S2-09 · 82](../../archive/swarm/methods.jsonl#L82) · [m-S2-19 · 92](../../archive/swarm/methods.jsonl#L92) · [m-S2-20 · 93](../../archive/swarm/methods.jsonl#L93) · [m-S2-21 · 94](../../archive/swarm/methods.jsonl#L94) · [m-P9L-21 · 127](../../archive/swarm/methods.jsonl#L127) · [m-P9L-22 · 128](../../archive/swarm/methods.jsonl#L128) · [m-P9L-29 · 135](../../archive/swarm/methods.jsonl#L135) · [m-P9L-30 · 136](../../archive/swarm/methods.jsonl#L136) · [m-P9L-31 · 137](../../archive/swarm/methods.jsonl#L137)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
