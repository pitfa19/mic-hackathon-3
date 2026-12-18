# 1.12 · Check AFM sensitivity

Across 40 source scans and seven perturbations each, the old score preferred the damaged copy 276 times. The revised score did so zero times.

## Check the saved result

From the repository root with Python 3.10 or later, run

```sh
python3 -B tools/reproduce.py 1.12 --details
```

## Run with inputs

Follow the [isolated setup](../../../REPRODUCIBILITY.md#isolated-setup) for this task first. Run the following in the copied reproduction folder.

Use Python 3.12 with NumPy 2.5.5, SciPy 1.18.1 and h5py 3.16.0. Keep the neighboring `solutions/silicon/quality.py` from this checkout. Supply the original two directories containing 40 NHF files. The scan byte hashes determine the perturbations.

```sh
python3 -I restart/check_noise.py /absolute/path/to/first /absolute/path/to/second
```

## Verification scope

All 280 source comparisons matched the archived counts. Choosing physical microscope settings is a separate question.
