# Robustness table: plan (written 17 Dec 2026, before any of these runs)

This table is made **after the final result** (the one validation run is over, nothing here touches it).
It uses only public training scans and NEW simulated scans. The detector, the weights and both thresholds stay frozen
(hashes in `FREEZE.json`). Nothing below can change the headline, and no cell may be dropped after it was seen.

## Why
The independent review found that "median delay 3 lines" is the signature of an abrupt seam, and that one glitch line
triggers false alarms. It asked for full samples (the review used 30 to 80 scans per test) and a plain statement.

## What is run
Alarm = the frozen line network alone (`p_deg`), both thresholds: official 0.5036087936832458 and strict 0.4376822103164105.
Scans come from the organisers' simulator run by us, with the same noise, tilt, drift and line offsets as their scans.
Seeds 970000 and up (the earlier work used seeds below 960000 and, for training, 1,000,000 and up).
Surfaces rotate through the 6 analytic kinds and pitches 1 and 5 nm per pixel.

| Cell | Scans | What changes |
|---|---:|---|
| A0 abrupt onset | 160 damaged (40 per type) | the simulator as it is: the tip changes in one line |
| A10, A50 | the same 160 | the change is spread over 10 or 50 lines (blend of the clean and damaged image; gradual blunting is already gradual and stays as it is) |
| B flat surface | 120 damaged (30 per type) and 120 clean | flat surface, same damage |
| C0 clean | 120 | nothing (control) |
| C1 one glitch line | the same 120 | 2 nm step on 300 pixels of one line, both channels |
| C1b dose | the same 120, three more cells | the same glitch at 0.5, 1 and 5 nm |
| C2 slow drift | the same 120, two cells | height ramp 0.02 nm per line; sideways drift 0.15 pixel per line |
| D rough texture | 120 clean | our rough procedural textures (DNA-like coils, mixed, terraces, sparse islands). The training used the same family, so this is not an out-of-family test |
| E public training clean | 30 | no change, and the 2 nm glitch (small sample, labelled as such) |

Cells A0, A10, A50 use the same scans so the changes are paired. Cell sizes are at least 100 except E and the class split.

## Reported
Damaged cells: caught / too early / missed, mean and median delay (missed and early scans pay the rest of the scan,
the organisers' rule), for all 160 and for the abrupt types only (fracture, double tip, debris: 120).
Clean cells: scans with an alarm, with exact 95 % intervals. Mean delay has a bootstrap interval over scans.

## What counts as a finding (fixed now)
- "Delay of 3 needs an abrupt onset": the median delay of the 120 abrupt-type scans at A10 is above 10 lines.
- "One glitch line triggers false alarms": alarms in C1 are above 10 % of 120 clean scans at the official threshold.
- Slow drift or rough texture "hold" if alarms stay at or below 10 % (twice the target) at the official threshold.
Whatever comes out is reported, including the unflattering rows. No detector change follows from this table.

## Checks before the numbers count
- The fast path (the network run on whole scans) equals the streaming detector on 3 scans per cell family.
- The fast scan generator equals the organisers' `simulate_scan` on 4 scans.

---
# Notes added after the runs (the plan above is unchanged)

- **Checks.** The plan said "3 scans per cell family". The check ran 6 scans, one of each family (damaged, clean, glitch, rough, flat, plus a second damaged one): generator equal to the organisers' `simulate_scan` (difference 0 on 4 scans), whole-scan network equal to the streaming form (largest difference 2.6e-7). `results/robustness_checks.json`.
- **One deviation.** The 30 public training clean scans (cells E) were first scored in the whole-scan form and gave 2 of 30 alarms at the official threshold, but the final run saved 1 of 30. The official threshold lies one float above the second-highest clean peak there, so a 1e-7 difference between the two forms flipped one scan. The cells E were rerun through the streaming network (the form the harness uses): 1 of 30 at the official and 2 of 30 at the strict threshold, equal to the saved results. All other 1,710 records were identical in both runs.
- **Findings, against the rules fixed above.** Median delay of the 120 abrupt-type scans at the 10-line onset: 18.5 (above 10): confirmed. Alarms after one 2 nm glitch line: 64 of 120 = 53 % (above 10 %): confirmed. Slow height drift 2 of 120, slow sideways drift 2 of 120, rough textures 3 of 120 (all at most 10 %): hold at the official threshold; at the strict threshold rough textures reach 6 of 120 (5.0 %), still within 10 %.
- No detector, weight or threshold was changed.
