# 3.5 · Map tip and surface interaction energy

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L673-L686) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Frane](../../team/FRANE.md) · P2 · high effort · Baseline

Separate tip-apex and bulk contributions to a potential energy map from limited simulated measurements.

[Baseline](../../tasks/3.5-frane/baseline) · [Research](../../tasks/3.5-frane/research) · [active-b notes](../../shared/active-b/BASELINE.md)

**Local evidence** · Historical crop, 0.172 Hz frequency error but 0.922 relative potential contrast error.

Interpolation used 13,671 of 102,541 points. The large energy contrast error limits interpretation. A later metadata audit identified a bundled decoder but stopped before any numerical replay. Adaptive contrast improved in all four measured quadrants. Held-column similarity reached 0.413 against a required 0.5. The failed transport was separately charged before a successful retry. Independent local replay (synthetic diagnostic). Observed contrast error fell from 0.417 to 0.350 while clean-field accuracy worsened under both offsets. Independent synthetic check. Offset correction lost to pooled smoothing on all six fields at both nonzero offsets. Independent synthetic check. At 0.09 drift, subtraction lowered mean loss from 4.431 to 2.195 versus adaptive smoothing. At 0.03 drift it raised loss from 1.041 to 1.482. The direction held in all six fields at each level. Independent synthetic check. At 0.03 drift, attenuation reduced clean loss to 0.9585 versus 0.9966 for adaptive and 1.3953 for full subtraction across six fields. At 0.09 drift it tied full subtraction on every field. The earlier advantage there came from one field. Observed output stayed fixed. Independent synthetic replay. At low drift, mean clean loss fell from 0.935136 to 0.909261 against adaptive interpolation, but three of six fields regressed. High drift showed no reliable advantage over full subtraction. Synthetic replay. The high-drift gain survived deletion checks. Regression at low drift blocks adoption. Review 119 found three high-drift field regressions versus held. Removing either of two fields reversed the mean comparison.

Last review [27](../../archive/swarm/karla-reports/reviews/27.md) · blocked or inconclusive.

## Scoring

Compare energy accuracy, uncertainty and acquisition time. Historical interpolation checks frequency error at omitted points and relative error of derived contrast.

## Data and access

The 286 MB CoPc HDF5 file is on Fabijan’s laptop and passed integrity checks. Filter 32000 is the LZF codec bundled with h5py. One 40×40×64 chunk of each map read cleanly with stock h5py 3.16.0 and no plugin. Karla also verified the 286,240,479-byte file against the pinned SHA256.

## Reproduction

Review 27 describes the historical crop. From active-b, opening the file with h5py and reading one chunk of Current and FrequencyShift confirms the reader. The historical numbers have no replay yet.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.5 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Replay the historical 0.171701 Hz frequency error and 0.921972 contrast error with the mapping.py split.
2. Compare a shape-preserving depth interpolation against trilinear and a displaced control at matched sampling.
3. Claim no apex or bulk separation without independently labelled maps.

## Delivery requirements

An energy reconstruction with separated contributions, confidence estimates and acquisition costs is outstanding.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
