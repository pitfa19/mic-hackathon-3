#!/usr/bin/env python3
"""Segment one force-curve map. Prints the LOCKED answer and, beside it, the post-hoc version 2 answer.

Version 2 only changes a verdict of "1": if the best 2-region candidate is also coherent (pass-ARI >= 0.55, Dice >= 0.70,
neighbour agreement >= 0.60, d >= 1.8, slope and row-drift R^2 < 0.3) it says "not sure, 1-2" instead of "confident 1".
Thresholds were set after seeing one locked map (FV_Fig1_dPS): post-hoc, never a replacement for the locked numbers.
"""
import argparse, json, os, sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
FROZEN = next(d for d in (HERE.parent / 'frozen', HERE.parent) if (d / 'methods.py').exists())   # packaged copy or original folder
sys.path.insert(0, str(FROZEN)); sys.path.insert(0, str(HERE))
import numpy as np
import data_io, methods, rule

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('map', help='known map ID (e.g. SBS-PS) or supported file path')
    p.add_argument('--out', default='regions.npz')
    a = p.parse_args()
    M = data_io.load_any(a.map)
    P = methods.prepare_map(M, smooth=True, slope_correct=False)
    r = methods.run_vpr(P, k_max=6)
    rec = dict(vpr_k=r['k'], vpr_low=r['k_low'], vpr_high=r['k_high'], vpr_status=r['status'],
               cand_summary=r['cand_summary'], slope_r2_max=round(P['diagnostics']['slope_r2_max'], 3), row_r2_max=round(P['diagnostics']['row_r2_max'], 3))
    k, lo, hi, st = rule.apply(rec)
    np.savez_compressed(a.out, labels=r['labels'], boundary_uncertainty=r['uncertainty'])
    print(json.dumps({'map': M['name'],
        'locked_answer': {'mechanical_regions': r['k'], 'range': [r['k_low'], r['k_high']], 'status': r['status'], 'explanation': r['reason']},
        'version2_answer_post_hoc': {'mechanical_regions': k, 'range': [lo, hi], 'status': st, 'rule_fired': rule.fires(rec)},
        'output': a.out, 'caveat': 'Force curves separate mechanical regions, not chemical identity.'}, indent=2))
if __name__ == '__main__':
    main()
