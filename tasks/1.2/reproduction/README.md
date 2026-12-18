# 1.2 · Recover missing scan lines

On two held-out sequences adaptive selection beat the strongest of four fixed schedules in 55/56 comparisons at matched row budgets. This includes fusion. Linear, structured and U-Net alone won 41/42. Carrying previous values forward won 6/14. These counts measure image quality at equal row cost.

## Check the saved result

From the repository root with Python 3.10 or later, run

```sh
python3 -B tools/reproduce.py 1.2 --details
```

## Run with inputs

Follow the [isolated setup](../../../REPRODUCIBILITY.md#isolated-setup) for this task first. Run the following in the copied reproduction folder.

Use Python 3.11.16 with NumPy 1.26.4, SciPy 1.11.4, scikit-image 0.22.0, pandas 2.1.4, tifffile 2024.2.12, Pillow 10.4.0, Matplotlib 3.8.4 and PyTorch 2.1.2+cu118. Get `Images.zip` from [Zenodo 24306933](https://zenodo.org/records/24306933). Extract the 590 images directly under `data/archive/Images/`. Supply the organizer files `scar.py` and `evaluate.py` in `kit/starter_kit/`.

```sh
echo 'cc497b621a5a376f8034efb9854403f6  Images.zip' | md5sum -c -
python3 src/inventory.py Images.zip data/archive/Images results/inventory
python3 -c 'from fillgaps.data import build_frames; build_frames()'
echo '2698bfc8abbe7e3569e04f2d4d49734bd4e01558e51c1400834115dc00fffad4  results/inventory/frames.csv' | sha256sum -c -
mkdir hillclimb
```

For the recorded run, supply the original trusted `models/unet.pt` and `models/calibration.json`, then run `cp original.json hillclimb/HOLDOUT_UNLOCKED`. The held-out evaluator checks hashes for the complete method, split and starter files. A mismatch means the run differs from the original.

For a new training run instead, keep the original fingerprint intact and create a fresh one after training on GPU and fitting calibration.

```sh
python3 scripts/train_unet.py --fill structured --steps 30000 --out models/unet.pt
python3 scripts/fit_calibration.py --methods linear bridge2d structured unet --replay
python3 scripts/freeze.py
```

Run the five calibration checks first. They test measured pixels, access to future data, row counts, interpolation and organizer masks. Then choose the short replay at 25% of rows or the full run across all budgets and static masks. On Linux, increase `--workers` to parallelize the run if memory permits.

```sh
python3 -B tests/test_invariants.py
python3 scripts/reproduce.py --split heldout --out short --workers 1 --only replay --recons linear --policies adaptive uniform --fractions 0.25
python3 scripts/reproduce.py --split heldout --out full --workers 1
```

Use `full/replay_heldout.csv` for scheduling results. Within each sequence, budget, reconstructor and policy, average finite PSNR values, then compare the adaptive mean to the largest fixed mean. The static scores live in a different table.

### Check the full outputs

With the original weights, calibration and software, check both exported tables against the archived SHA-256 digests on Linux.

```sh
echo '5cbe37fa52d6a245f602c79948c59a93ba0c24d628ec30a6a1318f617706e408  full/static_heldout.csv' | sha256sum -c -
echo '23ee447c96fb6470bc64e30d04ce6317337f8ca0fbcfde4a2cfb24bafac60e96  full/replay_heldout.csv' | sha256sum -c -
```

Different hardware or libraries can change floating-point results. If you have the original run directory, use `python3 scripts/compare_runs.py full /path/to/heldout_a` to compare each row and report the largest numerical difference.

## Verification scope

The original fingerprint passed. All 206 linear frame records in the short check matched the saved replay. The full sweep and training were not rerun.
