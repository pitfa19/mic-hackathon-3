import sys, h5py, numpy as np
f = h5py.File(sys.argv[1], 'r')
print('root attrs:', {k: (v if np.size(v) < 6 else f'<{np.shape(v)}>') for k, v in list(f.attrs.items())[:40]})
def walk(g, d=0, maxd=4):
    for k, v in g.items():
        if isinstance(v, h5py.Dataset):
            a = dict(v.attrs)
            print('  ' * d + f'[D] {k} shape={v.shape} dtype={v.dtype} attrs=' + str({x: (str(y)[:60]) for x, y in list(a.items())[:12]}))
        else:
            a = dict(v.attrs)
            print('  ' * d + f'[G] {k} attrs=' + str({x: (str(y)[:70]) for x, y in list(a.items())[:25]}))
            if d < maxd: walk(v, d + 1, maxd)
walk(f)
