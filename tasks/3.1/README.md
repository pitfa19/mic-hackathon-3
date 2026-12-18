# 3.1 · Tune AC-mode AFM imaging

[All tasks](../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L595-L616) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Deferred** · [Lovro](../../team/LOVRO.md) · P2 · high effort · Baseline

Automate image quality, force, speed, feedback and tip estimation on a simulated scanning probe.

[Baseline](../../tasks/3.1/baseline) · [active-b notes](../../shared/active-b/BASELINE.md)

**Local evidence** · Synthetic tracking error fell from 0.1545 to 0.0344 on 16 lines. No hosted result.

The tuned controller reached 1.01963 against a force proxy cap of 1.02. The units are arbitrary and the example omits the full simulator dynamics.

No independent review in this snapshot.

## Scoring

The hosted simulator randomizes the sample. The local example measures tracking error under a simulated force cap for one of five objectives.

## Data and access

Frane was accepted to the organizer forum on 17 December. The simulator login follows as a private message. Until then only the local synthetic example is available.

## Reproduction

[Checkout requirements](../../REPRODUCIBILITY.md#task-3-1) · [Submission checklist](../../SUBMISSION.md)

The recorded local check is `python3 scripts/afm_smoke.py` from active-b. It uses synthetic lines and cannot score the hosted tasks.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.1 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Frane waits for the simulator login. Logins are personal and never go into the repo.
2. Lovro: register on the forum too, see the shared note on opened tasks.
3. Read the simulator guide and its programming page before the first run.

## Delivery requirements

A simulation controller and evidence for the five randomized challenges remain outstanding.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
