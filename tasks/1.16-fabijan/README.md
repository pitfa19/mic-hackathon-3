# 1.16 · SPARE low-exposure SEM recovery

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L262-L276) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P2 · unknown effort · Preliminary

Reconstruct a patterned film from fewer microscope frames and outline its defects.

[Baseline](../../tasks/1.16-fabijan/baseline) · [Data](../../tasks/1.16-fabijan/data) · [data-access-a notes](../../shared/data-access-a/BASELINE.md)

**Local evidence** · Official portal, Pattern 1: 95.41 of 100 with one 500 V frame (submission 25, 17 December).

The stripes repeat along the lines and every 8 pixels, so one noisy frame holds enough copies to average. At home the similarity against the mean of five cleaner frames was 0.985 and the defect was found in all eleven frames. Pattern 2 has much stronger noise, drift and several defects.

No independent review in this snapshot.

## Scoring

The hidden evaluation requires minimum similarity, then rewards reconstruction quality, low beam current and fewer frames. Defect shapes are checked separately.

## Data and access

The portal gives 11 frames for Pattern 1 and 17 frames for Pattern 2. They stay outside the repo because no license is stated.

## Reproduction

Run `python3 spare_pattern1_v1.py --inputs inputs.json --output prediction.zip` on the Pattern 1 frames from the portal. It needs only NumPy. The older synthetic example is spare16.py.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.16 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Build Pattern 2 from as few frames as possible. Frane's agent started on 17 December at 12:40.
2. Use the last Pattern 1 try of the day only for a version that is better on all six 500 V frames.
3. Only Frane uploads. Never store anything learned from undeclared frames in the program.

## Delivery requirements

The official entry needs the portal submission number and the matching code commit.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
