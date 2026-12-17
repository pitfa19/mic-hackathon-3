# 3.22 · Browser-based virtual TEM agent

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L939-L943) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P1 · medium effort · Preliminary

Complete a virtual TEM task through visible browser controls and verify progress after each action.

[Baseline](../../tasks/3.22-fabijan/baseline) · [Solutions](../../tasks/3.22-fabijan/solutions) · [Research](../../tasks/3.22-fabijan/research) · [sem-agents notes](../../shared/sem-agents/BASELINE.md)

**Local evidence** · Offline TEM replay. Nine of ten recorded attempts passed. The patched reader passed 23/29 exposed screen tests with zero false completions.

The original guard passed 17/29 independent screen tests with four false completions. It truncated four-digit times and missed a changed time unit and a stale banner. The patch retained all four recorded recoveries. Six stress cases and the recorded setup failure remain.

Last review [04](../../archive/swarm/karla-reports/reviews/04.md) · blocked or inconclusive.

## Scoring

The brief requests a working demonstration. The local check requires both visible goals and final confirmation. Count setup failures in the automated total.

## Data and access

The UCF virtual TEM scenario was available in the browser. The mini retains the original recordings locally. Karla had no offline copy.

## Reproduction

See solutions/offline/README.md for the local recording replay. Compare independent and post-fix totals in review.json.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.22 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Test new layouts and clock formats independently before relying on the patched reader.

## Delivery requirements

Prepare a runnable agent and a permitted short demonstration of goal checks and recovery. Remove any reliance on hidden page data.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
