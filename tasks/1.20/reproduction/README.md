# 1.20 · Check atomic spacing error

On the 121,358 pairs shared across estimators, changing the starting positions before the same pooled fit reduced average spacing error by 25.1%.

## Check the saved result

From the repository root with Python 3.10 or later, run

```sh
python3 -B tools/reproduce.py 1.20 --details
```

## Run with inputs

Follow the [isolated setup](../../../REPRODUCIBILITY.md#isolated-setup) for this task first. Run the following in the copied reproduction folder.

The [metrology package](../solutions/metrology/README.md#replay) contains the environment lists, full run script and separate Atomap control. Use Python 3.12 on Apple Silicon. Activate the main environment and point `ATOMPY` at the second environment. These checks exercise distance measurement, physical refinement and the Atomap coordinate origin without organizer data.

```sh
export ATOMPY=/absolute/path/to/atomap/bin/python3
python3 -B ../solutions/metrology/test_metrology.py
python3 -B ../solutions/metrology/test_physics.py
"$ATOMPY" -B ../solutions/metrology/atomap_control/test_origin.py
```

For the full run, supply a training directory with `recipe.json`, `meta.csv`, `labels.csv` and `images/`. Run from this same directory.

```sh
D=/absolute/path/to/training R=/absolute/new/output bash ../solutions/metrology/run.sh
```

## Verification scope

This release verified the reduction from the saved common-pair means, 1.3413 and 1.0047 pm. All nine measurement and refinement tests passed, and the separate Atomap check passed at all three offsets. The full training and image generation were not repeated. The supplied simulation covers one beta lattice.
