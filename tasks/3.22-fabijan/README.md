# 3.22 · Browser-based virtual TEM agent

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L939-L943) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md) · [Worker brief](RESTART.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P1 · medium effort · Preliminary

Complete a virtual TEM task through visible browser controls and verify progress after each action.

[Baseline](../../tasks/3.22-fabijan/baseline) · [Solutions](../../tasks/3.22-fabijan/solutions) · [Research](../../tasks/3.22-fabijan/research) · [sem-agents notes](../../shared/sem-agents/BASELINE.md)

**Local evidence** · Offline TEM replay. Nine of ten recorded attempts passed. The patched reader passed 23/29 exposed screen tests with zero false completions.

The M5 was used for browser probes and the mini kept recordings. Karla previously had no recording cache. Nine of ten recorded attempts passed. A patched reader passed 23/29 exposed screen tests with zero false completions on that panel. Separate synthetic stress cases still produced false successes. The offline-only rule and 16-start, 45-minute allocation belonged to the old run.

[Current restart brief](../../tasks/3.22-fabijan/RESTART.md) · Pre-restart review [04](../../archive/swarm/karla-reports/reviews/04.md) · blocked or inconclusive.

## Scoring

Verify the live scenario through visible controls, the goal panel and a separate readout. Preserve setup failures and report fixture results separately.

## Data and access

The public UCF TEM twin and its normal operator controls are the input. The organizer directs participants to Chase Brown in Slack. The task-specific scenario question had no verified answer. The organizer requests a runnable agent and a short demonstration with visible goal verification.

## Reproduction

See solutions/offline/README.md for the local recording replay. Compare independent and post-fix totals in review.json.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.22 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Worker acknowledged on Karla with personal Codex Astra 6.2 High Fast. Return the first review in the approved brief.
2. Read the visible goal of the live UCF gold scenario on Karla.
3. Demonstrate closed-loop control and recovery after a reversible wrong turn from a fresh reset.

## Delivery requirements

Deliver a runnable agent, recorded demonstration and trace with visible goal verification.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
