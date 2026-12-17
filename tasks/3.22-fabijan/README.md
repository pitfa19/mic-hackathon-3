# 3.22 · Browser-based virtual TEM agent

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L939-L943) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P1 · medium effort · Preliminary

Complete a virtual TEM task through visible browser controls and verify progress after each action.

[Baseline](../../tasks/3.22-fabijan/baseline) · [Research](../../tasks/3.22-fabijan/research) · [sem-agents notes](../../shared/sem-agents/BASELINE.md)

**Local evidence** · Mini recorded 9/10 automated successes, including 9/9 revised starts in one UCF scenario

All four deliberate wrong turns reportedly recovered. The fixed 1280 × 800 viewport, persistent indicators and unpinned simulator revision limit transfer. Two exploratory sessions consumed the remaining attempts. On synthetic screens, 18 pairs of identical histories required opposite actions. A rule using only the current trace must miss at least 18 of 378. The small-text reader improved four of 21 scenario types, but false stops increased from 20 to 40 on the development panel. No safety claim. Synthetic passes and false completions on 480 offset traces were 400 and 32 for redraw versus 240 and zero for guard. On 704 traces, guard scored 416 and zero, delta 512 and 64, one-repeat waiting 576 and 96. Recovery passed 976 of 1,360 versus 880 for both controls, with 192 wrong moves and 752 unscored negative actions. Deferral passed 704 of 1,216 with no false completions but missed every paired positive. Contradictions force 256 errors, or 512 with zero false completions and all 128 flexible corrections. Permanent abstention after rejection was allowed. A visible cue reduced errors from 384 to 256 of 1,728, but three pixel comparisons identify all valid recoveries. Semantic passed 1,280 of 1,472 with 357 unscored opens. Without wrong corrections, revalidation passed 848/976 and renewal 1,040/1,232. Balanced cues exposed 448/1,680 renewal errors, including 128 stale copies and 192 feasible misses. Cycle reached the 256-error floor in 1,616 histories with 128 false completions and 256 wrong corrections. Avoiding wrong corrections required 384 errors retrospectively. With zero wrong corrections or false completions, double reached the paired ceiling of 1,296/2,128 using cycle count, missing 320 individually feasible recoveries. Earlier warnings moved 128 errors to balancing negatives, leaving a 384/1,616 floor. Changed warnings freed 128 positives on schedule two alone. Together the schedules force 768/3,232 errors, or 928 without extra controls or wrong corrections. Deadline evidence forced 96 extras to retain 80 positives. Earlier evidence avoided all extras. The 128 contradictory pairs persisted. With timely cues, rearm tied cycle at zero errors and saved 80 opens. Late cues caused 128 wrong moves. Two timely readings eliminated 128 errors per control. With late evidence and historical contradictions, all four rules tied at 1,744/2,000. Drift tolerance reached the synthetic floor of 256 errors in 2,128 histories. Magnitude or parity alone perfectly separated the changed labels. Trend halved errors to the 256 minimum. Layout and displacement alone separated all 512 drift cases without the middle reading. Matched endpoints forced 256 masked errors. Three-reading magnitudes separated all drift labels. The 256 full errors remain unavoidable.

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
