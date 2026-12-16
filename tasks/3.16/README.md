# 3.16 · Locate the AFM tip

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L836-L848) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Deferred** · Unassigned · P2 · high effort · Blocked

Relocate an optically identified feature with minimal tip travel and sample contact.

**Local evidence** · Synthetic grid search averaged 0.409 model units over 100 trials with 36 contacts each.

The shrinking grid finds an isolated simulated bump. Repeated contacts count toward cost and the synthetic coordinates have no demonstrated physical calibration.

No independent review in this snapshot.

## Scoring

Report localization error against distance traveled and contact count. Nanometer precision is a target requiring physical validation.

## Data and access

Real optical references paired with AFM measurements, contact logs and travel records are missing.

## Reproduction

Check the simulated bump and contact accounting in t315_317_smoke.py against the 100-trial summary in nanosurf/BASELINE.md.

[nanosurf code](../../nanosurf) · [Baseline](../../nanosurf/BASELINE.md)

## Next decision

1. Keep deferred until permitted paired optical and AFM records include reference locations, contacts and travel.

## Delivery requirements

Document tip estimates and the physical accuracy versus contact and travel trade-off.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
