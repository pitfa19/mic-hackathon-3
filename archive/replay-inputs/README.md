# Replay inputs

[Reproducibility](../../REPRODUCIBILITY.md) · [Manifest](../../tools/replays.json)

Exact original exports (`sources/<task>/`) and saved models (`models/<task>/`) for Fabijan's recorded comparisons. Every file matches the SHA-256 in `tools/replays.json`. They were recovered from the run folders on the hackathon servers on 18 December 2026, before those folders were deleted.

```sh
python3 -B tools/reproduce.py --all --sources archive/replay-inputs/sources --models archive/replay-inputs/models
```

The model check only compares hashes and never loads the files. Copy a task's models into its isolated reproduction folder before inference.
