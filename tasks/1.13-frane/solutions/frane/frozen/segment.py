#!/usr/bin/env python3
"""Segment one AFM force curve map and estimate mechanically distinct regions."""
import argparse, json
import numpy as np
import data_io, methods

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('map',help='known map ID (e.g. SBS-PS, PF_S0) or supported file path')
    p.add_argument('--out',default='regions.npz',help='output NPZ path')
    a=p.parse_args()
    M=data_io.load_any(a.map)
    P=methods.prepare_map(M,smooth=True,slope_correct=False)
    r=methods.run_vpr(P)
    np.savez_compressed(a.out,labels=r['labels'],boundary_uncertainty=r['uncertainty'])
    print(json.dumps({'map':M['name'],'mechanical_regions':r['k'],'range':[r['k_low'],r['k_high']],
      'status':r['status'],'explanation':r['reason'],'output':a.out,
      'caveat':'Force curves separate mechanical regions, not chemical identity.'},indent=2))
if __name__=='__main__': main()
