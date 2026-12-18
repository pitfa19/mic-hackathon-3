# 3.2 · Find defects in a simulated SEM

[All tasks](../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L618-L636) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Slack parked** · [Lovro](../../team/LOVRO.md) · P2 · high effort · Blocked

Use a single agent to find or measure nine kinds of defects from an unknown starting position.

[Baseline](../../tasks/3.2/baseline) · [Research](../../tasks/3.2/research) · [sem-agents notes](../../shared/sem-agents/BASELINE.md)

**Local evidence** · No practice or scored result yet. Access works since 17 Dec, 10:50.

The public client only communicates with the hosted simulator. An earlier access check returned HTTP 401; with a key registered on 17 Dec it returns 200. A standalone demonstration cannot establish task performance.

No independent review in this snapshot.

## Scoring

The starter allows 150 actions and 600 simulated seconds per task. Accuracy, time, dose and contact alarms affect the score. One scored answer per operator per task.

## Data and access

The starter covers four specimens. Our team is registered; joining is described in shared/sem-agents/ACCESS.md.

## Reproduction

[Checkout requirements](../../REPRODUCIBILITY.md#task-3-2) · [Submission checklist](../../SUBMISSION.md)

The baseline and dossier list the nine practice tasks. The repository has no offline equivalent for reproducing a practice episode.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.2 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Fabijan and Lovro: join team anpit and get your own keys, see shared/sem-agents/ACCESS.md.
2. Frane's agents build the program and practise (started 17 Dec, 10:50). Code follows on branch frane.
3. No scored run without the key owner's yes.

## Delivery requirements

One agent must handle all nine requests. No scoring attempt is approved.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
