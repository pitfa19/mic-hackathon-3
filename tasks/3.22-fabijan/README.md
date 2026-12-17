# 3.22 · Browser-based virtual TEM agent

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L939-L943) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md) · [Worker brief](RESTART.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P1 · medium effort · Preliminary

Complete a virtual TEM task through visible browser controls and verify progress after each action.

[Baseline](../../tasks/3.22-fabijan/baseline) · [Solutions](../../tasks/3.22-fabijan/solutions) · [Research](../../tasks/3.22-fabijan/research) · [sem-agents notes](../../shared/sem-agents/BASELINE.md)

**Local evidence** · From a matched −20 nm start on the UCF virtual gold scenario, the feedback agent recovered from a wrong turn and reached −60.0 nm with both goals checked. The fixed baseline ended at +230 nm with zero of two goals.

One of four feedback attempts completed the full sequence. Ten simulator starts comprised four exploratory, two baseline and four feedback runs. The gold scenario had prior exposure. Both boxes stayed checked at −30 nm despite the −60 ± 20 nm focus requirement. Independent replay rejected the stale frame and verified restored focus in the screenshot and recording. Historical evidence: The M5 was used for browser probes and the mini kept recordings. Karla previously had no recording cache. Nine of ten recorded attempts passed. A patched reader passed 23/29 exposed screen tests with zero false completions on that panel. Separate synthetic stress cases still produced false successes. The offline-only rule and 16-start, 45-minute allocation belonged to the old run.

[Current restart brief](../../tasks/3.22-fabijan/RESTART.md) · Pre-restart review [04](../../archive/swarm/karla-reports/reviews/04.md) · blocked or inconclusive.

## Scoring

Verify the live scenario through visible controls, the goal panel and a separate readout. Preserve setup failures and report fixture results separately.

## Data and access

The public UCF TEM twin and its normal operator controls are the input. The organizer directs participants to Chase Brown in Slack. The task-specific scenario question had no verified answer. The organizer requests a runnable agent and a short demonstration with visible goal verification.

## Reproduction

In the Karla virtual-tem-operation project open runs/karla-20261217/REPORT.md for replay.sh and launch.sh commands. gold-demo.mp4 is the continuous 47-second demonstration. attempts.tsv lists assisted, failed and interrupted attempts.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.22 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Follow-up acknowledged on Karla CPU with personal Codex Astra 6.2 High Fast. Repeat virtual TEM recovery from paired fresh starts and verify the physical endpoint. Return the first review to Fabijan.

## Delivery requirements

Deliver a runnable agent, recorded demonstration and trace with visible goal verification.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
