"""Which silicon scans show the same place? Phase correlation of levelled topography.
Usage: python check_places.py FOLDER_WITH_NHF_FILES   (needs h5py, numpy, scipy)"""
import h5py, glob, os, itertools, sys
import numpy as np
from scipy.ndimage import gaussian_filter
D = os.path.join(sys.argv[1], '')
fs = sorted(glob.glob(D + '*.nhf'), key=lambda f: (os.path.basename(f).split('_')[0], int(f.split('_')[-1][:-4])))

def load(p):
    meta, top = {}, None
    with h5py.File(p, 'r') as f:
        for gn in f:
            g = f[gn]
            if 'created' not in g.attrs:
                continue
            for k in g.attrs:
                if k in ('item_name', 'scanner_offset_x', 'scanner_offset_y', 'scanner_offset', 'created'):
                    meta[k] = g.attrs[k]
            def v(n, o):
                nonlocal top
                if top is None and isinstance(o, h5py.Dataset) and o.attrs.get('signal_name') == 'Topography' and o.size == 250000:
                    top = np.asarray(o[:], float).reshape(500, 500)
            g.visititems(v)
    return meta, top

T, M = {}, {}
for p in fs:
    b = os.path.basename(p)[:-4]
    m, t = load(p)
    t = t * 1e9 if np.nanstd(t) < 1e-3 else t
    y, x = np.mgrid[:500, :500] / 500 - .5
    A = np.c_[np.ones(250000), x.ravel(), y.ravel(), x.ravel()**2, y.ravel()**2, (x*y).ravel()]
    t = t - (A @ np.linalg.lstsq(A, t.ravel(), rcond=None)[0]).reshape(500, 500)
    t = t - np.median(t, 1, keepdims=True)
    T[b], M[b] = t, m
    print(b, {k: str(v) for k, v in m.items()}, 'rms', round(float(t.std()), 4))

def prep(t):
    t = gaussian_filter(t, 2) - gaussian_filter(t, 15)
    t = np.clip(t, -4 * t.std(), 4 * t.std())
    return (t - t.mean()) * np.hanning(500)[:, None] * np.hanning(500)

P = {k: np.fft.fft2(prep(v)) for k, v in T.items()}
for who in ('Albert', 'Bob', 'Clara', 'Diana'):
    ks = [k for k in T if k.startswith(who)]
    print(who)
    for a, b in itertools.combinations(ks, 2):
        c = np.fft.ifft2(P[a].conj() * P[b]).real / np.sqrt((abs(P[a])**2).mean() * (abs(P[b])**2).mean()) / 1
        i = np.unravel_index(c.argmax(), c.shape)
        pk = c.max()
        s = [(q + 250) % 500 - 250 for q in i]
        z = (pk - c.mean()) / c.std()
        if z > 7:
            print('  ', a, b, 'shift px', s, 'peak', round(float(pk), 3), 'z', round(float(z), 1))
