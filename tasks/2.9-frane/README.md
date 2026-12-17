# 2.9 · Laser pulse heating in TEM

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L555-L564) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Frane](../../team/FRANE.md) · P1 · medium effort · Preliminary

Estimate how much shortening a laser pulse changes heating of tungsten selenide on two substrates.

[Baseline](../../tasks/2.9-frane/baseline) · [Solutions](../../tasks/2.9-frane/solutions) · [Research](../../tasks/2.9-frane/research) · [Frane](../../tasks/2.9-frane/solutions/frane) · [physics-b notes](../../shared/physics-b/BASELINE.md)

**Local evidence** · Frane’s model predicts MoSe₂ medians of 605 K at 10 ms and 536 K at 300 µs, both at 9.2 mW.

The fitted model predicts a paired median reduction of 62 K. Temperature ranges overlap and the continuous-wave reference was used for fitting. The initial steady-state estimates alone cannot distinguish pulse widths. The numerical comparison reversed across synthetic panels. The logarithmic interface rule had lower relative error on three mild replay contrasts, 0.000127 versus 0.000597 for the split rule. The split rule won on the earlier panel. No general winner emerged. The numerical steady centre error averaged 7.846e-9 against 2.5764e-4 for the split control. Both use the same underlying heat-flow equation. No transient or physical accuracy follows from this comparison. Independent synthetic check. The source method improved mean transient error over split by factors of 1.225 at 0.3 ms and 4.039 at 10 ms. At 0.3 ms the MoSe2 mean worsened by 23.64%. Independent synthetic check. Mean relative centre temperature rise error fell from 0.00030041 to 6.34e-8 at 300 microseconds and from 0.00013747 to 3.31e-8 at 10 milliseconds against the source control. At contrast 49 the 10 millisecond gain on one material was only 1.66 times. Steady error rose from 9.87e-9 to 2.91e-8. Both calculations assume the same ideal equation and artificial heat capacity. Physical accuracy remains unknown. Synthetic transient error improved by factors of 72.24 at 300 microseconds and 228.4 at 10 milliseconds after an empirical reference sensitivity check. Both steady means improved on replay. Matched steady error was 1.97 times the source control on panel A. Only the transient result held across panels. Independent synthetic replay. Reference sensitivity reduced the 10 ms improvement from 15.820× to 7.461× and the 0.3 ms ratio from 1.022× to 0.969×. Steady error rose at the point readout and fell at the matched readout. Synthetic replay. The 0.3 ms gain exceeded 31×. Reference movement at 10 ms was 59.25 times the original loss gap. With one steady prediction per case, scaling both error limits together requires at least 17.59% more allowance on either mesh. At 0.3 ms the conservative gain was 32.32×. At 10 ms reference movement reached 5.05 times the gap. Steady limits remained incompatible on both grids.

Last review [30](../../archive/swarm/karla-reports/reviews/30.md) · blocked or inconclusive.

## Scoring

At 9.2 mW compare 10 ms pulses on both substrates and 300 µs on MoSe₂. Report temperature ranges, zero-power and continuous-wave checks. No independent transient temperature measurement exists.

## Data and access

Frane’s curves and annotations are tracked. The separate recovery verified two published movie references but lacked a verified starter archive and authoritative frame-to-power mapping.

## Reproduction

Read agents-f1/heat29/results.json and regions.json first. With the verified starter unpacked as starter in a fresh copy of heat29, run python3 heat.py --starter starter --out out --power 9.2 --widths 10 0.3.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 2.9 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Verify the exposure table and power assigned to frame 78 in both movies.
2. Check zero power and compare the uncalibrated model with the fitted continuous-wave reference.
3. Compare paired pulse durations under the same uncertain inputs and quantify sensitivity to beam dimensions.

## Delivery requirements

Package the adjustable model, cooling curves, uncertainty ranges and two annotated regions. State the recommendation and the measurement that could overturn it.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
