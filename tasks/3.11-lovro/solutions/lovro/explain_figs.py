"""Figures for the 3.11 walkthrough page, from data already on disk (no twin needed).

Reads scratch/grid_g2.npz (169 nano-beam diffraction patterns on a 13 x 13 tilt grid around one MgO cube, with the
twin's truth orientation), scratch/c94.png, scratch/c245.png and the HRTEM frame of the scored run, and writes
explain/*.jpg plus explain/figs.json. Run: python explain_figs.py
"""
import json, math, io, base64
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
import nbdlib as N
from ana_grid import mis, target

HERE = Path(__file__).resolve().parent
OUT = HERE / 'explain'; OUT.mkdir(exist_ok=True)
LAMBDA = 1.9687e-3                      # nm, 300 kV


def to_u8(a, lo=1, hi=99.7, log=False):
    a = np.asarray(a, float)
    if log: a = np.log1p(np.clip(a - np.median(a), 0, None))
    l, h = np.percentile(a, lo), np.percentile(a, hi)
    return (np.clip((a - l) / (h - l + 1e-12), 0, 1) * 255).astype(np.uint8)


def draw_pattern(pat, r, crop=760, size=560):
    """diffraction pattern (log scale) with the transmitted beam, the net origin, the lattice nodes and the fitted
    Laue circle drawn on it; crop centred on the transmitted beam"""
    c = r['c']; rd = r['rd']
    y0 = int(np.clip(c[0] - crop / 2, 0, pat.shape[0] - crop)); x0 = int(np.clip(c[1] - crop / 2, 0, pat.shape[1] - crop))
    sub = pat[y0:y0 + crop, x0:x0 + crop]
    im = Image.fromarray(to_u8(sub, 5, 99.95, log=True)).convert('RGB')
    d = ImageDraw.Draw(im)
    def P(x, y):                         # pattern coords (x right, y up, px from the transmitted beam) -> crop px
        return c[1] + x - x0, c[0] - y - y0
    o = r['o']
    for g, I in zip(r['G'], r['I']):
        X, Y = P(o[0] + g[0], o[1] + g[1])
        lit = I > 0.08 * r['I'].max()
        d.ellipse([X - 1.6 * rd, Y - 1.6 * rd, X + 1.6 * rd, Y + 1.6 * rd], outline=(255, 107, 74) if lit else (90, 110, 140), width=3 if lit else 1)
    # fitted Laue circle: passes through the net origin, centre at origin + C_fit
    C = r['Cfit']; R = math.hypot(*C)
    cx, cy = P(o[0] + C[0], o[1] + C[1])
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(79, 209, 232), width=3)
    tx, ty = P(0, 0); ox, oy = P(o[0], o[1])
    d.ellipse([tx - 7, ty - 7, tx + 7, ty + 7], outline=(255, 255, 255), width=3)          # transmitted beam
    d.line([ox - 10, oy, ox + 10, oy], fill=(255, 220, 60), width=3); d.line([ox, oy - 10, ox, oy + 10], fill=(255, 220, 60), width=3)
    return im.resize((size, size), Image.LANCZOS)


def jpg(im, name, q=82):
    im.save(OUT / name, quality=q)
    return name


def main():
    D = np.load(HERE / 'scratch' / 'grid_g2.npz'); R, A, ab = D['R'], D['A'], D['ab']
    tgt, zone = target(R, A, *ab[len(ab) // 2])
    a_vals = np.unique(np.round(ab[:, 0], 3)); b_vals = np.unique(np.round(ab[:, 1], 3))
    b_star = b_vals[np.argmin(abs(b_vals - tgt[1]))]                       # the grid row closest to the zone
    path = [k for k in range(len(ab)) if abs(round(ab[k, 1], 3) - b_star) < 1e-6]
    path.sort(key=lambda k: ab[k, 0])
    frames = []
    for k in path:
        pat = D['pats'][k].astype(float)
        r = N.analyse(pat)
        if r is None: continue
        kpx = 4.748 / np.hypot(*r['B'][:, 0])                                # MgO 200 spacing calibrates the scale
        K = 1 / LAMBDA / kpx
        C, t, res = N.fit_laue(r['G'], r['I'], K=K, kpx=kpx)
        r['Cfit'] = C
        err = C + r['o']                                                      # the signal the loop drives to zero
        name = jpg(draw_pattern(pat, r), 'pat_%03d.jpg' % k)
        frames.append(dict(img=name, alpha=float(ab[k, 0]), beta=float(ab[k, 1]), truth_mrad=round(mis(R, A, *ab[k])[0], 1),
                           est_mrad=round(float(np.hypot(*err) / K * 1e3), 1), discs=int(r['ndisc'])))
        print(k, frames[-1])
    figs = dict(zone=zone, target=[float(x) for x in tgt], frames=frames)
    # images from the pipeline
    for src, name in (('c94.png', 'particle94.jpg'), ('c245.png', 'particle245.jpg')):
        if (HERE / 'scratch' / src).exists():
            jpg(Image.open(HERE / 'scratch' / src).convert('RGB'), name)
    h = HERE / 'scratch' / 'runs' / 'MgO_small_cubes_32' / 'hrtem_660000x.npy'
    if h.exists():
        a = np.load(h); n = a.shape[0]
        jpg(Image.fromarray(to_u8(a[n // 4:3 * n // 4, n // 4:3 * n // 4], 0.5, 99.5)).resize((560, 560), Image.LANCZOS), 'hrtem.jpg')
    json.dump(figs, open(OUT / 'figs.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
