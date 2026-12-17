# 1.5 · Predict nanoscale light emission

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L83-L96) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Negative

Register organizer optical and AFM measurements and predict photoluminescence brightness on the AFM grid. Analyze the six measured optical decays as secondary evidence.

[Baseline](../../tasks/1.5-fabijan/baseline) · [Solutions](../../tasks/1.5-fabijan/solutions) · [Data](../../tasks/1.5-fabijan/data) · [Research](../../tasks/1.5-fabijan/research) · [registration notes](../../shared/registration/BASELINE.md)

**Local evidence** · Historical row-block replay on 880 optical pixels of one field: surface shape gave 70.57 counts RMS error, amplitude 70.51, timing 79.67 and shuffled timing 71.13.

Electrical timing gains depended on the spatial split. The Zenodo and helper coordinates for the six spots differ by three to four optical rows. The display fit put 100 optical centers outside the AFM footprint. Earlier error targets and timing gates are historical. The fine brightness map requires optical-scale validation and sensitivity analysis.

[Current restart brief](../../tasks/1.5-fabijan/RESTART.md) · Pre-restart review [26](../../archive/swarm/karla-reports/reviews/26.md) · negative.

## Scoring

Use root mean squared error on measured optical pixels after spatial separation. Register on training regions only. There is no independent nanoscale truth or official scalar score.

## Data and access

Karla holds all 15 organizer files from UW Zenodo 24968106. Use the UW helpers and account for each input. RESTART.md identifies the 13 smaller files, the cached processed frequency traces and the raw HDF5.

## Reproduction

For the historical comparison, inspect metrics in review-1.5/audit.json in the mini execution-20261217T1059Z run. Under the approved brief, fit alignment using training regions, blur and sample the predicted map on the native optical grid and score held-out horizontal and vertical regions.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.5 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Register brightness with AFM height, mark overlap and extrapolated edges, and overlay both six-spot coordinate sets.
2. Compare the height baseline with additional AFM channels on matched optical holdouts. Show projected brightness, residuals, uncertainty and all six measured decays.
3. Replay the registered measurements, predicted map, held-out errors and six-curve analysis from organizer inputs. A height-only result qualifies.

## Delivery requirements

Deliver registered data, the predicted brightness map, uncertainty and support, held-out optical errors, six decay curves and runnable replay instructions.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
