"""The 33 training recipes as the habits the estimate learns from: log line, group parameters, walls, bundle parameters.

Two sources, same result: the organiser's folder of `.toml` files (`train_dir`), or `saved/train_recipes.json`, a small table of
those numbers that ships with this package (so the estimate runs without the organiser's data). Only numbers are used; the
microscope images come from the simulator, which reads the recipes itself.
"""
import json
import pathlib
import tomllib

from . import DATA
import estimator
import posterior as P


def load_training(train_dir=None):
    """List of dicts name, log, groups, walls, bundle, T (200 truth quantiles), as `posterior.load()` returns them."""
    if train_dir is None:
        R = json.loads((DATA / "train_recipes.json").read_text())
        for r in R:
            r["groups"] = [tuple(g) for g in r["groups"]]; r["walls"] = [list(w) for w in r["walls"]]; r["T"] = P.quant(r["groups"])
        return R
    d = pathlib.Path(train_dir)
    R = []
    for p in sorted(d.glob("*.toml"), key=lambda p: int(p.stem[1:])):
        c = tomllib.loads(p.read_text()); K = [k for q in c["cnt"] for k in q["kind"]]
        r = dict(name=p.stem, log=estimator.read_log(p), groups=[(k["weight"], *k["d"]) for k in K], walls=[k["walls"] for k in K], bundle=[k["bundle"] for k in K],
                 length=c["cnt"][0]["length"]); r["T"] = P.quant(r["groups"]); R.append(r)
    return R


def first_line(path):
    """Parsed first line (reactor log) of a recipe and nothing else."""
    return estimator.read_log(path)
