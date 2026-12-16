"""Cross-fit the rolling control and three offline classifiers on examples_bonds."""
import argparse
import json
from pathlib import Path
import runpy
import tempfile
import time

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / 'gyms-data/phage_data/Phage_tracking_kinetics_hackaton/public'
TRACKS = PUBLIC / 'examples_bonds/tracks'
SCORE = runpy.run_path(str(PUBLIC / 'score.py'))['score_bonds']
SEED = 211
N = 6


def read(path):
    d = pd.read_parquet(path).sort_values(['track_id', 'frame']).reset_index(drop=True)
    assert not d.duplicated(['track_id', 'frame']).any()
    g = d.groupby('track_id')
    d['gap'] = g.frame.diff().fillna(0).astype(int)
    d['r2'] = g.x_um.diff()**2 + g.y_um.diff()**2
    d['E'] = (d.r2 / (4*d.gap)).fillna(0.)
    d['i'] = g.cumcount()
    d['j'] = g.cumcount(ascending=False)
    return d


def fit(train):
    # All public bond examples have one second per frame. Use only unit gaps
    # to learn the transition matrix and the six same-state step means.
    counts = np.full((N, N), 0.1)
    sums, totals = np.zeros(N), np.zeros(N)
    for d in train:
        y = d.bonds.to_numpy()-1
        idx = np.flatnonzero(d.gap.to_numpy() == 1)
        np.add.at(counts, (y[idx-1], y[idx]), 1)
        same = idx[y[idx-1] == y[idx]]
        sums += np.bincount(y[same], d.E.to_numpy()[same], minlength=N)
        totals += np.bincount(y[same], minlength=N)
    return sums/totals, counts/counts.sum(axis=1, keepdims=True)


def rolling(train, d):
    levels, _ = fit(train)
    means = d.groupby('track_id').r2.transform(
        lambda x: x.rolling(15, center=True, min_periods=3).mean())/4
    return 1 + np.abs(np.log(means.fillna(levels[0]).to_numpy()[:, None]+1e-9)
                      - np.log(levels+1e-9)).argmin(axis=1)


def pack(d):
    # Row t contains the t-th observation of each surviving track, longest first.
    lengths = d.groupby('track_id').size().to_numpy()
    order = np.argsort(-lengths)
    starts = np.r_[0, lengths.cumsum()[:-1]][order]
    sizes = np.bincount(lengths)[::-1].cumsum()[::-1][1:]
    idx = np.concatenate([starts[:n] + t for t, n in enumerate(sizes)])
    return idx, np.r_[0, sizes.cumsum()], np.repeat(np.argsort(order), lengths)


def posterior(d, layout, levels, transition, paired):
    idx, offsets, track = layout
    gaps = d.gap.to_numpy()[idx]
    energy = d.E.to_numpy()[idx]
    powers = np.stack([np.linalg.matrix_power(transition, int(g))
                       for g in range(gaps.max()+1)])
    means = (levels[:, None]+levels[None, :])/2 if paired else levels[None, :]
    # A two-dimensional Gaussian step gives exponential squared displacement.
    edge = np.exp(-energy[:, None, None]/means)/means * powers[gaps]
    a = np.empty((len(idx), N))
    n = offsets[1]
    a[:n] = np.eye(N)[0]
    evidence = np.zeros(n)
    for t in range(1, len(offsets)-1):
        p, i, j = offsets[t-1:t+2]
        u = np.einsum('bi,bij->bj', a[p:p+j-i], edge[i:j])
        norm = u.sum(axis=1)
        a[i:j] = u/norm[:, None]
        evidence[:j-i] += np.log(norm)
    # Movie-end tracks are censored. Do not give them a terminal state prior.
    b = np.ones((n, N))
    if paired:
        finished = d.j.eq(0) & d.frame.lt(3599)
        b[track[finished], 1:] = 0.02
    for t in range(len(offsets)-2, -1, -1):
        i, j = offsets[t:t+2]
        a[i:j] *= b[:j-i]
        a[i:j] /= a[i:j].sum(axis=1, keepdims=True)
        if t:
            u = np.einsum('bij,bj->bi', edge[i:j], b[:j-i])
            b[:j-i] = u/u.sum(axis=1, keepdims=True)
    result = np.empty_like(a)
    result[idx] = a
    return result, evidence


def hmm(train, d):
    return posterior(d, pack(d), *fit(train), False)[0].argmax(axis=1)+1


def mixture(train, d):
    # Finite mixture over two training movies and three levels of persistence.
    # Per-track mixture weights use only the observed steps, before terminal prior.
    layout = pack(d)
    states, log_p = [], []
    for movie in train:
        levels, trans = fit([movie])
        for speed in (0.5, 1., 2.):
            alt = (np.eye(N)+trans)/2 if speed == 0.5 else np.linalg.matrix_power(trans, int(speed))
            probs, likelihood = posterior(d, layout, levels, alt, True)
            states.append(probs)
            log_p.append(likelihood)
    weights = np.exp(log_p-np.max(log_p, axis=0))
    total = sum(p*w[layout[2], None] for p, w in zip(states, weights))
    return total.argmax(axis=1)+1


def multiscale(d):
    # Box means and absolute Haar differences on the step-energy signal.
    i, j = d.i.to_numpy(), d.j.to_numpy()
    pos = np.arange(len(d))
    prefix = np.r_[0., d.E.to_numpy().cumsum()]
    features = [np.minimum(i, 64), np.minimum(j, 64), d.E.to_numpy()]
    for w in (2, 4, 8, 16, 32, 64):
        l, r = np.minimum(i, w), np.minimum(j, w)
        left = prefix[pos+1]-prefix[pos+1-l]
        right = prefix[pos+1+r]-prefix[pos+1]
        features.extend([(left+right)/np.maximum(l+r, 1),
                         np.abs(left/np.maximum(l, 1)-right/np.maximum(r, 1))])
    return np.column_stack(features).astype('float32')


def forest(train, d):
    model = RandomForestClassifier(n_estimators=64, min_samples_leaf=55, max_depth=16,
                                   random_state=SEED, n_jobs=2)
    model.fit(np.vstack([multiscale(t)[::5] for t in train]),
              np.concatenate([t.bonds.to_numpy()[::5] for t in train]))
    return model.predict(multiscale(d))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--log', action='store_true')
    args = parser.parse_args()
    meta = pd.read_csv(TRACKS.parent / 'movies.csv').merge(pd.read_csv(PUBLIC / 'conditions.csv'),
                                                           on='condition_id', suffixes=('', '_c'))
    assert meta.dt_s.eq(1).all() and meta.max_multivalency.eq(N).all() and meta.n_frames.eq(3600).all()
    movies = {p.stem: read(p) for p in sorted(TRACKS.glob('*.parquet'))}
    for method, predict in [('rollD-LOMO', rolling), ('m-P8c-01', hmm),
                            ('m-P8c-02', mixture), ('m-P8c-03', forest)]:
        start = time.monotonic()
        print(method, flush=True)
        with tempfile.TemporaryDirectory(prefix='t211_') as output:
            for mid, movie in movies.items():
                train = [m for name, m in movies.items() if name != mid]
                pred = predict(train, movie.drop(columns='bonds'))
                assert len(pred) == len(movie) and np.all((pred >= 1) & (pred <= N))
                movie[['track_id', 'frame']].assign(bonds=pred).to_parquet(
                    Path(output) / (mid + '.parquet'), index=False)
            table = SCORE(TRACKS, Path(output))
        assert table.positions.equals(table.answered)
        exact, mae = (float(np.average(table[c], weights=table.positions))
                      for c in ('share_exact', 'mean_abs_err'))
        if predict is rolling:
            control = exact
        row = dict(task='2.11', method_id=method, metric='examples_LOMO_share_exact',
                   baseline=control, new=exact, delta=exact-control, mae=mae,
                   cmd='gyms-data/.venv/bin/python3 -I gyms-data/t211_compare.py',
                   seed=SEED if predict is forest else None, runtime_s=round(time.monotonic()-start, 3),
                   agent='P8c', machine='laptop', by_movie=dict(zip(table.movie_id, table.share_exact)))
        print(json.dumps(row), flush=True)
        if args.log:
            with (ROOT / 'swarm/results.jsonl').open('a') as f:
                f.write(json.dumps(row)+'\n')


if __name__ == '__main__':
    main()
