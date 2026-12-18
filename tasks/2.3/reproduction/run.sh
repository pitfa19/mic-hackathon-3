#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
: "${CASCADE_SOURCE:?Set CASCADE_SOURCE to the challenge checkout}"
test "$(git -C "$CASCADE_SOURCE" rev-parse HEAD)" = 8939a6f1ddae4e637b2b1c8d1a9452294f72674d
export CASCADE_HUNTERS_DATA="$PWD/data" PYTHONPATH="$CASCADE_SOURCE/src"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
test -s data/pseudo/dev/answers.csv
mkdir results
for arm in starter fixed full; do
    python3 code/predict.py "$arm" data/pseudo/dev "results/dev_$arm.json"
    if [[ $arm = full ]]; then
        python3 code/pack.py results/dev_full.json results/dev_uncertainty.csv
    fi
    python3 code/verify.py "$arm"
done
