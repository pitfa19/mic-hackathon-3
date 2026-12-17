# 3.20 · Reliable holographic phase measurements

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L897-L911) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md) · [Worker brief](RESTART.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Preliminary

Estimate phase and gradients from electron holograms and decide when additional observations help.

[Solutions](../../tasks/3.20-fabijan/solutions) · [Research](../../tasks/3.20-fabijan/research) · [dl4em notes](../../shared/dl4em/BASELINE.md)

**Local evidence** · Two independent simulated panels at half acceptance. Reference produced 39 wrong accepts versus 44 for noise and 52 for time, with identical exposure totals.

Mini and Karla replayed experimental magnetite minus stacks of 30 two-second frames. Their 15/15 split shares the same acquisition. On a synthetic panel with matched exposure and half accepted, the reference-aware policy accepted 39 wrong phase results versus 44 for noise, while a gradient comparison worsened by 53.6%. All 22 accepted invisible-bias cases failed. The internal 5% balance rule and 24-start, 90-minute allocation come from earlier experiments.

[Current restart brief](../../tasks/3.20-fabijan/RESTART.md) · Pre-restart review [24](../../archive/swarm/karla-reports/reviews/24.md) · negative.

## Scoring

Compare phase and gradient errors, interval coverage and width, false accepts and accepted fraction at matched resolution. Charge both object and reference frames.

## Data and access

The public DL4EM starter supplies a simulator with known truth, a Fourier baseline and acquisition replay. The main Zenodo release lists Extracted.zip, GaAs.7z and four vacuum dose/mode archives. Optional YIG and magnetite releases include experimental DM4 files. The task-channel participant results are independent context.

## Reproduction

From solutions/reliability run python3 -B check_review.py and python3 -B test_saved.py saved. See replay.ipynb for the example.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.20 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Worker acknowledged on Karla with personal Codex Astra 6.2 High Fast. Return the first review in the approved brief.
2. Inventory the three organizer releases, including reference frames and genuine repeats.
3. Compare phase and gradient reliability with fixed averaging at matched resolution and total exposure.

## Delivery requirements

Deliver a notebook, confidence overlays, decision replays and separate known-truth and experimental evaluations.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
