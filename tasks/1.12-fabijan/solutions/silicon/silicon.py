"""CLI for a single scan or frozen full-series replay."""
import argparse
import json
from pathlib import Path
import math


def compare(x,y):
    if isinstance(x,dict):
        assert x.keys()==y.keys()
        for key in x.keys()-{"wall_seconds","compute_seconds"}:
            compare(x[key],y[key])
    elif isinstance(x,list):
        assert len(x)==len(y)
        for a,b in zip(x,y):
            compare(a,b)
    elif isinstance(x,float):
        assert math.isclose(x,y,abs_tol=1e-8,rel_tol=1e-7), (x,y)
    else:
        assert x==y, (x,y)


def replay(args):
    from evaluate import evaluate
    from repeat import main as repeats
    from contextlib import redirect_stdout
    from io import StringIO
    saved = Path(__file__).resolve().parent/"results"
    args.out.mkdir(parents=True,exist_ok=False)
    for method in ("gradient","difference","guarded","repeat"):
        name = f"{args.series}-{method}.json"
        path = args.out/name
        if method=="repeat":
            with redirect_stdout(StringIO()):
                repeats(args.root,args.series,path)
            result = json.loads(path.read_text())
        else:
            result = evaluate(args.root,args.series,method)
            path.write_text(json.dumps(result,allow_nan=False,indent=2))
        if args.series!="Clara":
            frozen, = saved.glob("*-"+name)
            compare(json.loads(frozen.read_text()),result)
        print(name, "matched" if args.series!="Clara" else "new",
              result.get("misses",{}),flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cli = parser.add_subparsers(dest="action",required=True)
    scan = cli.add_parser("scan")
    scan.add_argument("file",type=Path)
    batch = cli.add_parser("replay")
    batch.add_argument("root",type=Path)
    batch.add_argument("series",choices=["Albert","Bob","Diana","Clara"])
    batch.add_argument("out",type=Path)
    args = parser.parse_args()
    if args.action=="scan":
        from nhf import load
        from quality import guarded
        digest,a,b = load(args.file)
        print(json.dumps(dict(sha256=digest,**guarded(a,b)),allow_nan=False,indent=2))
    else:
        replay(args)


if __name__=="__main__":
    main()
