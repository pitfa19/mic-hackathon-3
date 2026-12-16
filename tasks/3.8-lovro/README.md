# 3.8 · Automate TEM focus and probe correction

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L718-L729) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Lovro](../../team/LOVRO.md) · P0 · high effort · Replayed gain

Align the simulated microscope using only observations within each acquisition budget.

[Baseline](../../tasks/3.8-lovro/baseline) · [Solutions](../../tasks/3.8-lovro/solutions) · [Results](../../tasks/3.8-lovro/results) · [Research](../../tasks/3.8-lovro/research) · [Lovro](../../tasks/3.8-lovro/solutions/lovro) · [temview notes](../../shared/temview/BASELINE.md)

**Local evidence** · Verified on ten practice seeds, TEM 93.6 → 98.1 and combined 46.8 → 49.0. Corrector stayed at zero.

Repeating the focus adjustment improved every practice seed at eight extra calls per seed. The stopping rule saved 15 calls overall but fell to 48.8 combined. The zero corrector score accounts for almost all remaining error.

Last review [10](../../archive/swarm/karla-reports/reviews/10.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

Average TEM and corrector scores on hidden seeds. TEM uses optical phase error with 60 calls. The corrector uses worst phase error within 30 mrad with 150 calls.

## Data and access

The local TEM-view kit and simulator revision 54f8bba supplied practice seeds 1 to 10. Secret evaluation seeds remain unavailable.

## Reproduction

Review 10 lists matched optical errors, calls and timings. The baseline uses the kit’s challenge 02 evaluator. Its first connection modifies the local simulator checkout. Full policy replay needs an isolated copy and authorization.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.8 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Keep the repeated focus adjustment as the reference at a fixed call budget.
2. Test whether allowed probe images distinguish competing aberrations before tuning a controller.
3. Compare both components separately on fresh authorized practice seeds with acquisition and time costs.

## Delivery requirements

Package an autonomous policy for both simulated tasks, including call counts and optical errors. Practice scores carry no official credit.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
