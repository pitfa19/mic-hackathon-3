# 3.22 · Browser-based virtual TEM agent

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L939-L943) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P1 · medium effort · Preliminary

Complete a virtual TEM task through visible browser controls and verify progress after each action.

[Baseline](../../tasks/3.22-fabijan/baseline) · [Research](../../tasks/3.22-fabijan/research) · [sem-agents notes](../../shared/sem-agents/BASELINE.md)

**Local evidence** · Mini recorded 9/10 automated successes, including 9/9 revised starts in one UCF scenario

All four deliberate wrong turns reportedly recovered. The fixed 1280 × 800 viewport, persistent indicators and unpinned simulator revision limit transfer. Two exploratory sessions consumed the remaining attempts. On synthetic screens, 18 pairs of identical histories required opposite actions. A rule using only the current trace must miss at least 18 of 378. The small-text reader improved four of 21 scenario types, but false stops increased from 20 to 40 on the development panel. No safety claim. On 480 fresh synthetic offset traces, redraw detection completed 400 correctly with 32 false completions. The guard completed 240 correctly without a false completion. Reject redraw detection under the safety rule. Synthetic replays. The guard passed 416 of 704 with zero false completions. Delta and one-repeat waiting passed 512 and 576 with 64 and 96 false completions. Recovery passed 976 of 1,360 versus 880 for both controls, with 192 wrong moves and 752 unscored negative actions. Deferral passed 704 of 1,216 with no false completions but missed every paired positive. Contradictions force 256 errors, or 512 with zero false completions and all 128 flexible corrections. Permanent abstention after rejection was allowed. A visible cue reduced errors from 384 to 256 of 1,728, but three pixel comparisons identify all valid recoveries. Semantic passed 1,280 of 1,472 with 357 unscored opens. Revalidation passed 848 of 976 without wrong corrections. Renewal passed 1,040 of 1,232 with no wrong corrections on fixed cues. Balanced cues exposed renewal. Its 448 errors in 1,680 histories included all 128 stale copies and 192 feasible misses. Cycle reached the 256-error floor in 1,616 histories with 128 false completions and 256 wrong corrections. Avoiding wrong corrections required 384 errors retrospectively. Across paired reassignments, double passed 1,296 of 2,128 on each schedule without wrong corrections or false completions. This joint ceiling leaves 320 individually feasible recoveries per schedule. Cycle count reveals the distinguishable cases. Earlier warnings freed 128 positives locally but transferred every error to balancing negatives. Each schedule requires at least 384 errors in 1,616 histories, even with no wrong corrections. Changed warnings released 128 positive cases on the second schedule alone. Both schedules together force 768 errors in 3,232 histories. Prohibiting all extra opens and closes as well as wrong corrections forces at least 928 errors. On each synthetic schedule, deadline evidence allowed zero scored errors but forced 96 extra actions. Banning them cost 80 distinct positives. Earlier evidence avoided all extras. The unchanged 128 contradictory pairs remained unresolved.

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
