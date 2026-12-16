import pickle, glob, sys, numpy as np
from igor2 import binarywave
from scipy import ndimage

data_dir = sys.argv[1]
w = binarywave.load(f"{data_dir}/scan_main_0000.ibw")["wave"]["wData"]
img = np.moveaxis(np.array(w), -1, 0)[2].T
img = (img - img.min()) / (img.max() - img.min())

# Index every 20x20 window so candidate patches can be located in the image
H, W = img.shape
win = {}
for y in range(H - 19):
    for x in range(W - 19):
        win.setdefault(img[y:y+20, x:x+20].tobytes(), (x, y))

def feats(p):
    gy, gx = np.gradient(p)
    g = np.hypot(gx, gy)
    h, _ = np.histogram(p, bins=16, range=(0, 1)); h = h[h > 0] / p.size
    return dict(mean=p.mean(), std=p.std(), range=np.ptp(p), grad=g.mean(),
                lapvar=ndimage.laplace(p).var(), entropy=-(h*np.log(h)).sum(),
                edge_frac=(g > 0.05).mean(), maxv=p.max(), minv=p.min())

fs = sorted(glob.glob(f"{data_dir}/*.pkl"))
for f in fs:
    t = pickle.load(open(f, "rb"))
    name = f.split("/")[-1].replace("_decision_trace", "").replace(".pkl", "")
    found = 0; rows = {}; dists = []; prev = None
    for k in sorted(t):
        P = np.array(t[k]["patches"]).astype(np.float32); sel = t[k]["selected_candidate"]
        pos = [win.get(p.tobytes()) for p in P]; found += sum(q is not None for q in pos)
        F = [feats(p.astype(float)) for p in P]
        for fn in F[0]:
            v = np.array([x[fn] for x in F])
            r = rows.setdefault(fn, [0, 0, []])
            r[0] += np.argmax(v) == sel; r[1] += np.argmin(v) == sel
            r[2].append((v < v[sel]).mean() + 0.5*(v == v[sel]).mean() - 0.5/20)
        if prev is not None and all(q is not None for q in pos):
            d = np.array([np.hypot(q[0]-prev[0], q[1]-prev[1]) for q in pos])
            dists.append(((d < d[sel]).mean(), np.argmin(d) == sel, np.argmax(d) == sel))
        prev = t[k]["position"]
    print(f"\n{name}: candidates located {found}/2000   (top1 via argmax / argmin, mean percentile of pick; 0.5 = no signal)")
    for fn, (mx, mn, pc) in rows.items():
        print(f"  {fn:9s} max {mx:3d}%  min {mn:3d}%  pct {np.mean(pc):.2f}")
    if dists:
        d = np.array(dists, float)
        print(f"  dist_prev max {100*d[:,2].mean():3.0f}%  min {100*d[:,1].mean():3.0f}%  pct {d[:,0].mean():.2f}")
