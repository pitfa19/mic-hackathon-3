# 1.21 · Evidence and code

[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)

Proxy split, Otsu test overlap 0.700. Small U-Net validation overlap 0.812 at epoch 10.

The measurements cover different splits. Training stopped at epoch 11 with no U-Net test score. The four development strategies have no matched comparison. On the 20 public proxy validation images, the Otsu threshold scored 0.633 mean overlap against 0.391 for the synthetic winner. Mean absolute phase fraction error was 5.88 versus 21.17 percentage points. Retain Otsu for this proxy. Synthetic replay reduced overlap loss from 0.263 to 0.103. The earlier public proxy run used a fixed centre of 31.5 pixels on 512-pixel images. That result cannot settle transfer. Keep Otsu pending a corrected comparison. On public training proxy panel C, the centering repair raised overlap from 0.62502 to 0.66775 but increased fraction error by 0.0313 percentage points. Panel B also missed the guard. Prior polarity selection included C. Keep Otsu. Independent synthetic check. Scaling increased pooled overlap loss by 0.01251 against fixed windows. It helped at 128 pixels but hurt at 256. Synthetic proxy only. Independent synthetic check. Background scaling reduced pooled loss by 6.91% but lost both 128-pixel comparisons. This is a generated proxy. Independent synthetic check. Illumination selection matched enlarged background windows on 23 of 24 synthetic sources. The remaining source added 54 errors at width 128 and 441 at width 256. Independent synthetic check. Local fitting reduced phase fraction error from 9.7573 to 1.2455 percentage points versus Otsu. It corrected 6,592 previously agreed pixels and broke 8,473. The larger scales lacked reliable gains. Row correction preserved 64-wide maps but failed to beat joint fitting at both larger widths. Failed transfer 3064 yielded a verified saved result without rerunning. Clipping correction kept all 64-wide decisions but worsened both overlap loss and fraction error against row correction at larger widths.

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

## Candidate methods, including untested ideas

[m-S6-05 · 45](../../archive/swarm/methods.jsonl#L45) · [m-S2-09 · 82](../../archive/swarm/methods.jsonl#L82) · [m-S2-19 · 92](../../archive/swarm/methods.jsonl#L92) · [m-S2-20 · 93](../../archive/swarm/methods.jsonl#L93) · [m-S2-21 · 94](../../archive/swarm/methods.jsonl#L94) · [m-P9L-21 · 127](../../archive/swarm/methods.jsonl#L127) · [m-P9L-22 · 128](../../archive/swarm/methods.jsonl#L128) · [m-P9L-29 · 135](../../archive/swarm/methods.jsonl#L135) · [m-P9L-30 · 136](../../archive/swarm/methods.jsonl#L136) · [m-P9L-31 · 137](../../archive/swarm/methods.jsonl#L137)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
