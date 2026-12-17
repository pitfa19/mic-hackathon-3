# 3.5 · Map tip and surface interaction energy

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L673-L686) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Frane](../../team/FRANE.md) · P2 · high effort · Baseline

Separate tip-apex and bulk contributions to a potential energy map from limited simulated measurements.

[Baseline](../../tasks/3.5-frane/baseline) · [Research](../../tasks/3.5-frane/research) · [active-b notes](../../shared/active-b/BASELINE.md)

**Local evidence** · Measured CoPc frequency reconstruction. At 31 heights per pixel, near-surface spacing reduced error from 0.03365 to 0.01284 Hz.

On the same exposed 200 by 200 by 301 grid, placing heights by a power of 1.5 improved shape-preserving interpolation. Relative error in integrated contrast fell from 0.0317 to 0.0152. At exactly 1,240,000 measurements, the mixed-density rank-two model lost at 0.05304 Hz. The noise estimate is not a lower bound for interpolation on this recorded cube. The experiment measures neither scanner time nor separation of the tip apex and bulk contributions. See research/public-1217/evidence.json for the prior comparisons and limitations.

Last review [27](../../archive/swarm/karla-reports/reviews/27.md) · blocked or inconclusive.

## Scoring

Compare energy accuracy, uncertainty and acquisition time. Historical interpolation checks frequency error at omitted points and relative error of derived contrast.

## Data and access

The 286 MB CoPc HDF5 file is on Fabijan’s laptop and passed integrity checks. Filter 32000 is the LZF codec bundled with h5py. One 40×40×64 chunk of each map read cleanly with stock h5py 3.16.0 and no plugin. Karla also verified the 286,240,479-byte file against the pinned SHA256.

## Reproduction

Run python3 research/public-1217/equal.py COPC_HDF5 with Python 3.11 or newer, h5py, NumPy and SciPy. Compare full-grid, common missing and integrated contrast errors.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.5 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Check the frozen nonuniform schedule on separate height slices and quantify motion cost independently.
2. Compare a shape-preserving depth interpolation against trilinear and a displaced control at matched sampling.
3. Claim no apex or bulk separation without independently labelled maps.

## Delivery requirements

An energy reconstruction with separated contributions, confidence estimates and acquisition costs is outstanding.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
