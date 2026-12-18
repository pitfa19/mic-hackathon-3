# 2.3 · Infer graphene parameters

The starter, fixed and fitted matchers recovered 43, 56 and 60 exact triples on 60 previously examined development spectra. Their weighted scores were 100, 120 and 120 out of 120. Accuracy on the 240 blind cases remains unknown.

## Check the saved result

From the repository root with Python 3.10 or later, run

```sh
python3 -B tools/reproduce.py 2.3 --details
```

## Run with inputs

Follow the [isolated setup](../../../REPRODUCIBILITY.md#isolated-setup) for this task first. Run the following in the copied reproduction folder.

Use Python 3.12, NumPy 2.5.5 and SciPy 1.18.1. Set CASCADE_SOURCE to the [organizer code](https://github.com/omniscale-ai/cascade-hunters/tree/8939a6f1ddae4e637b2b1c8d1a9452294f72674d) at the pinned revision. Place the [dataset snapshot](https://huggingface.co/datasets/omniscale-ai/cascade-hunters/tree/1f0c22f34ede1c57dea3ca6ab28fa1e456cfeefc) under `data/`. Check that the IPT templates and `data/pseudo/dev/answers.csv` are there.

```sh
export CASCADE_SOURCE=/absolute/path/to/cascade-hunters
bash run.sh
```

The script verifies the Git revision, runs each matcher and reads the replacement development key for scoring. Inspect `results/dev_starter.csv`, `results/dev_fixed.csv`, `results/dev_full.csv` and the separate fitted uncertainty table. The weighted test tolerates small angle and permittivity errors. Exact recovery requires all three errors below 0.000001.

## Verification scope

All three development prediction tables matched the originals byte for byte. No blind labels or blind predictions are distributed.
