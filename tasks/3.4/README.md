# 3.4 · RAINBOT color calibration

[All tasks](../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L659-L671) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Deferred** · [Lovro](../../team/LOVRO.md) · P2 · medium effort · Baseline

Correct lighting drift so plate readings match the supplied reference color.

[Baseline](../../tasks/3.4/baseline) · [active-a notes](../../shared/active-a/BASELINE.md)

**Local evidence** · Synthetic color error fell from 5.362 to 0.645. No qualification result.

Reference correction worked on simulated channel gains. The simulated recipe search reached 4.687 in 24 trials. Neither result establishes performance on real plates.

No independent review in this snapshot.

## Scoring

Minimize mean CIEDE2000 color difference over 23 non-reference wells per plate. Qualification uses withheld recordings.

## Data and access

Open since 15 December: 435 real photos, recipes, starter filter and the official scoring code are public, with a portal and a leaderboard. No licence is stated for the photos.

## Reproduction

[Checkout requirements](../../REPRODUCIBILITY.md#task-3-4) · [Submission checklist](../../SUBMISSION.md)

The synthetic example is `python3 rainbot_smoke.py` from active-a. It lacks organizer calibration data.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.4 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Build the filter against the official scorer, with one whole color left out for testing. Frane's agent started on 17 December at 12:10.
2. Register one team account on the portal, add the repository link and upload the filter.
3. Do not map wells to known colors. The rules forbid it and the final test uses new colors on the robot.

## Delivery requirements

Supply the Python filter and calibration report. Live qualification and physical trials are outside scope.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
