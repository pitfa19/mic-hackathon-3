"""Paired local challenge. No acquisition labels or filenames reach methods."""
import argparse
import json
import time
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter
from nhf import panel
from controls import gradient, difference

DEFECTS = ("noise","line","common_line","glitch","offset","pickup")
STEPS = (1, 3)


def cases(a,b,digest):
    rng = np.random.default_rng(int(digest[:16],16))
    yield "native",0,a,b
    u,v = rng.normal(size=(2,*a.shape))
    rows = rng.normal(size=(len(a),1))
    jumps = (rng.random(a.shape) < 0.003) * rng.choice([-1.,1.],size=a.shape)
    wave = np.sin(np.arange(a.shape[1])*2*np.pi/rng.uniform(6,19)+rng.uniform(0,6.28))
    texture = gaussian_filter(rng.normal(size=a.shape),2)
    texture /= texture.std()
    for level in STEPS:
        h = 0.05*level
        yield "noise",level,a+h*u,b+h*v
        yield "line",level,a,b+h*rows
        yield "common_line",level,a+h*rows,b+h*rows
        yield "glitch",level,a,b+20*h*jumps
        yield "offset",level,a,np.concatenate([b[:,level:],np.repeat(b[:, -1:],level,axis=1)],axis=1)
        yield "pickup",level,a+h*wave,b+h*wave
        yield "texture",level,a+h*texture,b+h*texture
        yield "blur",level,gaussian_filter(a,level),gaussian_filter(b,level)


def orders(predictions):
    q = predictions["native0"]["score"]
    failures = []
    for kind in (*DEFECTS,"texture","blur"):
        prev = q
        for step in STEPS:
            curr = predictions[kind+str(step)]["score"]
            # Ties count as misses except for detail preservation.
            if (curr < prev-1e-10 if kind=="texture" else curr >= prev-1e-10):
                failures.append(kind+str(step))
            prev = curr
    return failures


def evaluate(root,series,method):
    if method in ("gradient","difference"):
        score = globals()[method]
    else:
        from quality import methods
        score = methods[method]
    rows = []
    start = time.monotonic()
    elapsed = 0.
    for i,digest,a,b in panel(root,series):
        predictions = {}
        for kind,step,x,y in cases(a,b,digest):
            x.flags.writeable = y.flags.writeable = False
            t = time.monotonic()
            output = score(x,y)
            elapsed += time.monotonic()-t
            if not np.isfinite(output["score"]):
                raise ValueError("Nonfinite reward")
            predictions[kind+str(step)] = output
        rows.append(dict(index=i,sha256=digest,predictions=predictions,failures=orders(predictions)))
    misses = {k:sum(f.startswith(k) for row in rows for f in row["failures"])
              for k in (*DEFECTS,"texture","blur")}
    return dict(series=series,method=method,rows=rows,misses=misses,
                primary_misses=sum(misses[k] for k in DEFECTS),primary_total=len(rows)*12,
                compute_seconds=elapsed,wall_seconds=time.monotonic()-start)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("root",type=Path)
    cli.add_argument("series",choices=["Albert","Bob","Diana","Clara"])
    cli.add_argument("method")
    cli.add_argument("out",type=Path)
    args = cli.parse_args()
    report = evaluate(args.root,args.series,args.method)
    with args.out.open("x") as f:
        json.dump(report,f,allow_nan=False,indent=2)
    report.pop("rows")
    print(json.dumps(report))
