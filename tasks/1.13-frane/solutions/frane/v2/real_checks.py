"""Real-map checks for 1.13 v2 (frozen code, no tuning, no locked map).

    nice -n 15 ../.venv/bin/python real_checks.py

1. SBS-PS (MIT licence, inside the nanosurf package): region map + boundary uncertainty  -> saved/sbs_ps_regions.npz, saved/sbs_ps.json (the picture is drawn by figs.py)
2. Cross-scan agreement on the DEVELOPMENT pair FV_FigS5_m01 / FV_FigS5_p01 (same area, two scans): numbers only, no picture, no pixels
   -> saved/cross_scan.json.   The data are Zenodo 15326266 (CC BY-NC-ND 4.0); nothing but the numbers is kept.
"""
import os, sys, json, pathlib
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
HERE = pathlib.Path(__file__).resolve().parent
FROZEN = next(d for d in (HERE.parent / 'frozen', HERE.parent) if (d / 'methods.py').exists())   # packaged copy or original folder
sys.path.insert(0, str(FROZEN)); sys.path.insert(0, str(HERE))
import numpy as np
from sklearn.metrics import adjusted_rand_score
import data_io, methods

def segment(mid):
    M = data_io.load_any(mid)
    P = methods.prepare_map(M, smooth=True, slope_correct=False)
    return M, P, methods.run_vpr(P, k_max=6)

def sbs():
    M, P, r = segment('SBS-PS')
    lab, unc = r['labels'], r['uncertainty']
    area = [float((lab == i).mean()) for i in sorted(set(lab.ravel().tolist())) if i >= 0]
    out = dict(map='SBS-PS', grid=list(lab.shape), k=r['k'], low=r['k_low'], high=r['k_high'], status=r['status'],
               pass_ari=None if np.isnan(r['ver_pass_ari']) else round(float(r['ver_pass_ari']), 3), area_fractions=[round(a, 3) for a in area],
               uncertain_fraction_gt_0p5=round(float((unc > 0.5).mean()), 3), mean_uncertainty=round(float(unc.mean()), 3),
               note='Region labels are mechanical regions, not chemical identity. No ground-truth label map exists for this file.')
    (HERE / 'saved').mkdir(exist_ok=True)
    topo = M.get('topo_a')
    np.savez_compressed(HERE / 'saved' / 'sbs_ps_regions.npz', labels=lab.astype(np.int8), boundary_uncertainty=unc.astype(np.float16),
                        topography=np.asarray(topo, dtype=np.float16))   # SBS-PS is MIT licensed (nanosurf package)
    (HERE / 'figures').mkdir(exist_ok=True)
    (HERE / 'saved' / 'sbs_ps.json').write_text(json.dumps(out, indent=1)); print(out)

def cross():
    a = segment('FV_FigS5_m01'); b = segment('FV_FigS5_p01')
    la, lb = a[2]['labels'], b[2]['labels']
    out = dict(pair='FV_FigS5_m01 / FV_FigS5_p01', note='development pair, same area, two scans; numbers only',
               k=[a[2]['k'], b[2]['k']], shapes=[list(la.shape), list(lb.shape)])
    if la.shape == lb.shape:
        va = np.asarray(a[1]['full_valid']) & np.asarray(b[1]['full_valid'])
        out['cross_scan_ari'] = round(float(adjusted_rand_score(la[va], lb[va])), 3)
        out['valid_fraction'] = round(float(va.mean()), 3)
        # same comparison after allowing a 1-pixel shift between scans (alignment is not guaranteed)
        best = None
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                A = np.roll(la, (dy, dx), (0, 1)); V = np.roll(va, (dy, dx), (0, 1)) & va
                v = float(adjusted_rand_score(A[V], lb[V]))
                if best is None or v > best[0]: best = (v, dy, dx)
        out['best_shift_ari'] = round(best[0], 3); out['best_shift'] = [best[1], best[2]]
    (HERE / 'saved' / 'cross_scan.json').write_text(json.dumps(out, indent=1)); print(out)

if __name__ == '__main__':
    sbs(); cross()
