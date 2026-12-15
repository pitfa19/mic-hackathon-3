"""Run both untouched baseline scripts and the organiser's bond scorer."""
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile
import time

import numpy as np

HERE = Path(__file__).resolve().parent
PUBLIC = HERE / 'phage_data/Phage_tracking_kinetics_hackaton/public'
VIRUS = HERE / 'virus_data/SARS2_surface_dynamics_hackathon'
CMD = 'gyms-data/.venv/bin/python3 -I gyms-data/t211_baselines.py'


def log(task, method, metric, baseline, value, elapsed, **extra):
    row = dict(task=task, method_id=method, metric=metric, baseline=baseline,
               new=value, delta=value-baseline, cmd=CMD, seed=None,
               runtime_s=round(elapsed, 3), agent='P8c', machine='laptop', **extra)
    print(json.dumps(row), flush=True)
    if '--log' in sys.argv:
        with (HERE.parent / 'swarm/results.jsonl').open('a') as f:
            f.write(json.dumps(row) + '\n')


def script(name, *args):
    return subprocess.check_output(
        [sys.executable, '-I', HERE / 'scripts_local' / name, *args], text=True)


if __name__ == '__main__':
    with tempfile.TemporaryDirectory(prefix='t211_') as out:
        start = time.monotonic()
        summary = script('phage_baseline.py', PUBLIC, out)
        print(summary[summary.index('EXAMPLES_BONDS'):summary.index('EXAMPLES_KINETICS')])
        scorer = runpy.run_path(str(PUBLIC / 'score.py'))['score_bonds']
        for tag in ('mode', 'rollD'):
            scores = scorer(PUBLIC / 'examples_bonds/tracks', Path(out) / ('bonds_sub_' + tag))
            assert scores.answered.equals(scores.positions)
            exact, mae = (float(np.average(scores[c], weights=scores.positions))
                          for c in ('share_exact', 'mean_abs_err'))
            # Preserve the measured comparator, even when it differs slightly from the rounded brief.
            if tag == 'mode':
                reference = exact
            log('2.11', 'baseline-' + tag, 'examples_share_exact', reference, exact,
                time.monotonic()-start, mae=mae)

    start = time.monotonic()
    report = script('sars_baseline.py', VIRUS)
    print(report.split('State occupancy')[0])
    rows = [line.split() for line in report.splitlines()
            if re.match(r'^\s*Calu3_D1_W1_\S+\s+(immobile|free)\s+', line, re.I)]
    assert len(rows) == 2, rows
    for _, state, steps, _, slope, ratio in rows:
        key = state.lower()
        log('1.26', 'baseline-msd', 'W1_' + key + '_D_slope_um2_s',
            {'immobile': 0.003, 'free': 1.199}[key], float(slope), time.monotonic()-start,
            steps=int(steps), ratio=float(ratio))
