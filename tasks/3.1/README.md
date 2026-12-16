# 3.1 · Tune AC-mode AFM imaging

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L595-L616) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Deferred** · Unassigned · P2 · high effort · Blocked

Automate image quality, force, speed, feedback and tip estimation on a simulated scanning probe.

**Local evidence** · Synthetic tracking error fell from 0.1545 to 0.0344 on 16 lines. No hosted result.

The tuned controller reached 1.01963 against a force proxy cap of 1.02. The units are arbitrary and the example omits the full simulator dynamics.

No independent review in this snapshot.

## Scoring

The hosted simulator randomizes the sample. The local example measures tracking error under a simulated force cap for one of five objectives.

## Data and access

Deferred. The hosted AFM simulator requires authorized access. Only the local synthetic example is available.

## Reproduction

The recorded local check is `python3 scripts/afm_smoke.py` from active-b. It uses synthetic lines and cannot score the hosted tasks.

[active-b code](../../active-b) · [Baseline](../../active-b/BASELINE.md)

## Next decision

1. Keep deferred until permitted practice access or an authorized offline simulator is available.

## Delivery requirements

A simulation controller and evidence for the five randomized challenges remain outstanding.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
