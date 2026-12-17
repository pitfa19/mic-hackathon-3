# 3.22 · Browser-based virtual TEM agent

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L939-L943) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P1 · medium effort · Preliminary

Complete a virtual TEM task through visible browser controls and verify progress after each action.

[Baseline](../../tasks/3.22-fabijan/baseline) · [Research](../../tasks/3.22-fabijan/research) · [sem-agents notes](../../shared/sem-agents/BASELINE.md)

**Local evidence** · Mini recorded 9/10 automated successes, including 9/9 revised starts in one UCF scenario

All four deliberate wrong turns reportedly recovered. The fixed 1280 × 800 viewport, persistent indicators and unpinned simulator revision limit transfer. Two exploratory sessions consumed the remaining attempts. On synthetic screens, 18 pairs of identical histories required opposite actions. A rule using only the current trace must miss at least 18 of 378. The small-text reader improved four of 21 scenario types, but false stops increased from 20 to 40 on the development panel. No safety claim. On 480 fresh synthetic offset traces, redraw detection completed 400 correctly with 32 false completions. The guard completed 240 correctly without a false completion. Reject redraw detection under the safety rule. Synthetic replays. The guard passed 416 of 704 with zero false completions. Delta and one-repeat waiting passed 512 and 576 with 64 and 96 false completions. Recovery passed 976 of 1,360 versus 880 for both controls, with 192 wrong moves and 752 unscored negative actions. Deferral passed 704 of 1,216 with no false completions but missed every paired positive. Contradictions force 256 errors, or 512 with zero false completions and all 128 flexible corrections. Permanent abstention after rejection was allowed. The visible cue reduced errors from 384 to 256 of 1,728 versus permanent lock. Identical opposing histories account for all remaining errors. Three pixel checks identify every valid recovery. The score ignores 1,760 open or close actions on negative histories. Freshness outside this fixture remains unverified. The semantic rule passed 1,280 of 1,472 traces versus 1,216 for the frozen cue. It recovered all 192 distinguishable cases and missed all 192 ambiguous positives. The scorer ignored 357 unnecessary initial opens. Revalidation passed 848 of 976 histories with zero wrong corrections, false completions or avoidable opens. Identical histories forced 64 errors and deadline conflicts forced 64 more. Two-cycle replay remains untested here. Renewal passed 1,040 of 1,232 with zero wrong corrections or false completions. The minimum rises from 128 to 192 errors when wrong corrections are forbidden. Fixed numerical cues could explain recovery. Reject renewal for freshness. With balanced numerical cues it falsely completed every stale copy (128 of 128) and missed 192 feasible recoveries. It made 448 errors in 1,680 histories. Independent synthetic replay. Cycle reached the 256-error floor in 1,616 histories with 128 false completions and 256 wrong corrections. Zero wrong corrections requires 384 errors on this panel. That bound is attainable retrospectively. Performance under reassignment is unknown.

Last review [04](../../archive/swarm/karla-reports/reviews/04.md) · blocked or inconclusive.

## Scoring

The brief requests a working demonstration. The local check requires both visible goals and final confirmation. Count setup failures in the automated total.

## Data and access

The UCF virtual TEM scenario was available in the browser. The mini retains the original recordings locally. Karla had no offline copy.

## Reproduction

Read the 3.22 row of Selection.md. Main contains a browser probe, while the actual mini agent and pixel traces are unavailable here. All 12 attempts were used.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.22 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Stop until a separate allowance exists for independent replay of the retained evidence.

## Delivery requirements

Prepare a runnable agent and a permitted short demonstration of goal checks and recovery. Remove any reliance on hidden page data.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
