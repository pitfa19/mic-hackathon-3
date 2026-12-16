"""Motion-only benchmark. One prediction per segment, supplied boundaries on real tracks."""
import argparse
import json
from pathlib import Path
import time

import numpy as np
import pandas as pd
from scipy.spatial.distance import cdist, pdist
from scipy.signal import lfilter
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'gyms-data/virus_data/SARS2_surface_dynamics_hackathon'
STATES = ['immobile', 'confined', 'free', 'directed']
SEED = 126
CMD = 'gyms-data/.venv/bin/python3 -I gyms-data/t126_motion.py'


def features(xy, frame, dt):
    # Work in micrometres and seconds. Use actual elapsed time at each lag.
    dx = np.diff(xy, axis=0)
    lengths = np.linalg.norm(dx, axis=1)
    unit = dx / np.maximum(lengths[:, None], 1e-12)
    def scaled_msd(k):
        delta = xy[k:]-xy[:-k]
        return np.mean(np.sum(delta**2, axis=1)/(frame[k:]-frame[:-k])) * k

    msd = np.array([scaled_msd(k) for k in (1, 4, 2, 8, 16)]) + 1e-15
    radius = np.sqrt(np.mean(np.sum((xy-xy.mean(axis=0))**2, axis=1)))
    # Proportion of sampled position pairs within 1, 2 or 4 RMS steps.
    distances = pdist(xy[np.linspace(0, len(xy)-1, min(64, len(xy)), dtype=int)])
    spread = [(distances <= k*np.sqrt(msd[0])).mean() for k in (1, 2, 4)]
    return [np.log(msd[0]/(4*dt)), *np.log(msd[1:]/msd[0]),
            np.linalg.norm(xy[-1]-xy[0])/(lengths.sum()+1e-12),
            np.mean(np.sum(unit[1:]*unit[:-1], axis=1)),
            np.linalg.norm(unit.mean(axis=0)), radius/np.sqrt(msd[0]*len(xy)), *spread]


def simulate(schedule, count, seed):
    rng = np.random.default_rng(seed)
    X, y = [], []
    for state in range(4):
        for _ in range(count):
            n, dt = schedule[rng.integers(len(schedule))]
            n = int(n)
            # Class distributions deliberately overlap. Noise varies for every segment.
            D = [0.003, 0.6, 1.2, 1.4][state] * rng.lognormal(0, 0.75)
            step = rng.normal(size=(n, 2)) * np.sqrt(2*D*dt)
            if state == 1:  # confined, discrete Ornstein-Uhlenbeck
                xy = lfilter([1], [1, -rng.uniform(0.55, 0.95)], step, axis=0)
            else:
                if state == 3:
                    theta = rng.uniform(0, 2*np.pi)
                    step += rng.uniform(0.25, 0.9)*np.sqrt(4*D*dt)*np.array([np.cos(theta), np.sin(theta)])
                xy = step.cumsum(axis=0)
            xy += rng.normal(size=xy.shape)*rng.uniform(0.008, 0.035)
            X.append(features(xy, np.arange(n), dt))
            y.append(state)
    return np.array(X), np.array(y)


def raw_segments(rows):
    X, y, groups = [], [], []
    for well in ('Calu3_D1_W1', 'Calu3_D1_W7'):
        files = sorted((DATA/'wells').glob(well + '_*/spots/*.parquet'))
        assert files, f'No raw coordinates for {well}'
        selected = rows[rows.well_id.eq(well)]
        tracks = {key: block for key, block in selected.groupby('track_id')}
        seen = set()
        for f in files:
            spots = pd.read_parquet(f, columns=['track_id', 'frame', 'x', 'y'])
            for key, block in spots.sort_values(['track_id', 'frame']).groupby('track_id'):
                if key not in tracks:
                    continue
                assert key not in seen
                seen.add(key)
                xy = block[['x', 'y']].to_numpy()
                frame = block.frame.to_numpy()
                assert np.all(np.diff(frame) > 0) and np.isfinite(xy).all()
                for s in tracks[key].itertuples():
                    a, b = int(s.start_idx)-1, int(s.end_idx)
                    assert 0 <= a < b <= len(xy) and b-a == s.n_points
                    X.append(features(xy[a:b], frame[a:b], s.frame_interval_s))
                    y.append(STATES.index(s.class_final))
                    groups.append(well)
        assert seen == set(tracks)
        print(well, 'tracks', len(seen), 'segments', len(selected), flush=True)
    return np.array(X), np.array(y), np.array(groups)


def predict(X, y, test):
    # Low-dimensional control uses the same lag-1 / lag-4 information as BASELINE.md.
    scale = X[:, :2].std(axis=0)
    centres = np.array([X[y == k, :2].mean(axis=0) for k in range(4)])
    control = cdist(test[:, :2]/scale, centres/scale).argmin(axis=1)
    rf = RandomForestClassifier(n_estimators=128, min_samples_leaf=3, class_weight='balanced',
                                n_jobs=2, random_state=SEED)
    return control, rf.fit(X, y).predict(test)


def report(metric, y, predictions, start, log):
    for method, p in zip(['msd-centroid', 'm-P8c-04'], predictions):
        f1 = f1_score(y, p, labels=range(4), average=None, zero_division=0)
        if method == 'msd-centroid':
            baseline = float(f1.mean())
        row = dict(task='1.26', method_id=method, metric=metric, baseline=baseline,
                   new=float(f1.mean()), delta=float(f1.mean()-baseline), cmd=CMD,
                   seed=SEED, runtime_s=round(time.monotonic()-start, 3), agent='P8c',
                   machine='laptop', per_class_f1=dict(zip(STATES, f1.tolist())),
                   support=np.bincount(y).tolist(), segments=len(y))
        print(json.dumps(row), flush=True)
        if log:
            with (ROOT / 'swarm/results.jsonl').open('a') as f:
                f.write(json.dumps(row)+'\n')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--log', action='store_true')
    args = parser.parse_args()
    start = time.monotonic()
    fields = ['track_id', 'well_id', 'analysis', 'qc_pass', 'class_final', 'start_idx',
              'end_idx', 'n_points', 'frame_interval_s']
    s = pd.read_parquet(DATA/'tables/segments_all.parquet', columns=fields)
    s = s[s.qc_pass & s.analysis.eq('All') & s.class_final.isin(STATES)]
    # Keep both raw-coordinate wells out of simulation calibration.
    pool = s[~s.well_id.isin(['Calu3_D1_W1', 'Calu3_D1_W7'])]
    schedule = pool[['n_points', 'frame_interval_s']].to_numpy(dtype=float)
    print('schedule', len(schedule), 'segments, medians', np.median(schedule, axis=0))
    train, labels = simulate(schedule, 1500, SEED)
    test, truth = simulate(schedule, 500, SEED+1)
    report('synthetic_segment_macro_F1', truth, predict(train, labels, test), start, args.log)
    X, y, groups = raw_segments(s)
    report('synthetic_to_real_proxy_macro_F1', y, predict(train, labels, X), start, args.log)
    start = time.monotonic()
    out = np.empty((2, len(y)), dtype=int)
    for well in np.unique(groups):
        held = groups == well
        out[:, held] = predict(X[~held], y[~held], X[held])
    report('held_well_proxy_macro_F1', y, out, start, args.log)


if __name__ == '__main__':
    main()
