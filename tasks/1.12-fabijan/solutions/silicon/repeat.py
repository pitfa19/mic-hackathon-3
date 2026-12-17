"""Independent check of whether adjacent frames share a field. No quality input."""
import sys
import time
import json
from pathlib import Path
import numpy as np
from scipy.signal import fftconvolve
from scipy.ndimage import gaussian_filter
from nhf import panel


def prepare(a,b):
    # Average passes, remove row offsets and suppress broad drift.
    z = (a+b)/2
    z -= np.mean(z,axis=1,keepdims=True)
    return gaussian_filter(z,1.)-gaussian_filter(z,6.)


def compare(prev,cur):
    # Bound displacement to 50 pixels. Fit by normalized correlation above
    # row 220. The bottom patch starts at row 300 in the reference.
    chip = prev[50:170,50:450].copy()
    chip -= chip.mean()
    search = cur[:220]
    def corr(x,f):
        return fftconvolve(x,f[::-1,::-1],mode='valid')
    ones = np.ones_like(chip)
    energy = corr(search**2,ones) - corr(search,ones)**2/chip.size
    fit = corr(search,chip)/np.sqrt(np.maximum(energy,1e-20)*np.sum(chip**2))
    y,x = map(int,np.unravel_index(fit.argmax(),fit.shape))
    ref = prev[300:450,50:450]
    test = cur[y+250:y+400,x:x+400]
    return dict(dy=y-50,dx=x-50,train=float(fit[y,x]),
                test=float(np.corrcoef(ref.ravel(),test.ravel())[0,1]))


def main(root,series,path):
    start = time.monotonic()
    rows = []
    last = -1
    for i,digest,a,b in panel(root,series):
        current = prepare(a,b)
        if i==last+1:
            rows.append(dict(indices=[last,i],**compare(prev,current)))
        last,prev = i,current
    report = dict(series=series,method="repeat",rows=rows,wall_seconds=time.monotonic()-start)
    with Path(path).open("x") as f:
        json.dump(report,f,allow_nan=False,indent=2)
    print(json.dumps(report))


if __name__=="__main__":
    main(*sys.argv[1:])
