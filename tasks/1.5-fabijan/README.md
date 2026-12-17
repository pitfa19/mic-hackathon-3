# 1.5 · Predict nanoscale light emission

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L83-L96) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md) · [Worker brief](RESTART.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Preliminary

Register organizer optical and AFM measurements and predict photoluminescence brightness on the AFM grid. Analyze the six measured optical decays as secondary evidence.

[Baseline](../../tasks/1.5-fabijan/baseline) · [Solutions](../../tasks/1.5-fabijan/solutions) · [Data](../../tasks/1.5-fabijan/data) · [Research](../../tasks/1.5-fabijan/research) · [registration notes](../../shared/registration/BASELINE.md)

**Local evidence** · On one organizer field the pooled held-out brightness RMSE was 99.79 optical counts for fixed height, 76.38 for registered height alone and 70.85 for the channel-selected procedure. On 264 additional pixels outside the crop, height alone scored 78.1 counts versus 121.2 for a constant.

Optical data constrain periods above about 2 µm. Finer predictions depend on blur attribution. The six measured decays span 12.5 to 15.0 ns on the file time axis and show no resolved peak-versus-valley difference. The two coordinate sets differ by 1.5 to 2.1 µm. Uncertainty intervals estimated on training data were too narrow. The single exposed field limits transfer claims. Earlier timing gates and synthetic targets were historical.

[Current restart brief](../../tasks/1.5-fabijan/RESTART.md) · Pre-restart review [26](../../archive/swarm/karla-reports/reviews/26.md) · negative.

## Scoring

Use root mean squared error on measured optical pixels after spatial separation. Register on training regions only. There is no independent nanoscale truth or official scalar score.

## Data and access

Karla holds all 15 organizer files from UW Zenodo 24968106. Use the UW helpers and account for each input. RESTART.md identifies the 13 smaller files, the cached processed frequency traces and the raw HDF5.

## Reproduction

Use run_all.sh and replay.sh in the Karla pl-brightness project. The worker reproduced all 63 compared arrays and the scores exactly for the stages replayed. The uncertainty, decay, figure and export stages require end-to-end verification. Follow RESULTS.md and README.md for stage commands.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.5 /absolute/new/folder`. External inputs are separate.

## Next decision

1. Independent review dispatched on Karla to reproduce the frozen maps, scores, uncertainty and decays from the 15 organizer files and record any discrepancies.

## Delivery requirements

Deliver registered data, the predicted brightness map, uncertainty and support, held-out optical errors, six decay curves and runnable replay instructions.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
