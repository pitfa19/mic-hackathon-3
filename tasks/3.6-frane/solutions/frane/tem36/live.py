"""Run the frozen agent on one specimen with the organiser's simulator, then estimate. Needs `temtwin` (the simulator's Python wheel)
and a folder of recipes (only the simulator reads them beyond line 1).

    run_specimen(...)  ->  dict with 1000-quantile estimates for 'log', 'v1' and 'v2', run info, and the run record
"""
import functools
import json
import pathlib
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from . import recipes, saved, scope
import agent
import estimator
import measure_all


def record_from_dir(out, name):
    """Same layout as the saved run records (saved/runs_*.json.gz)."""
    out = pathlib.Path(out); J = json.loads((out / f"{name}.json").read_text()); F = json.loads((out / f"{name}.fits.json").read_text())
    S = [dict(stop=r["stop"], stage=r["stage"], t=r["t"], lines=[dict(xy=l["xy"], length=l["length"]) for l in r["lines"]]) for r in J["log"] if r["kind"] == "survey"]
    C = [dict(stop=r["stop"], line=r["line"], t=r["t"], px=r["px"]) for r in J["log"] if r["kind"] == "close"]
    return dict(seed=J["seed"], tmax=J["tmax"], surveys=S, closeups=C, fits=F)


def image_and_measure(recipe_dir, split, spec, outdir, seed, tmax=60., workers=2, recipe_files=None):
    """Steps 1-2 of the agent (microscope loop, then measuring the close-ups). Returns (name, wall seconds)."""
    scope.use_recipes(recipe_dir, recipe_files)
    name = f"{split}-{spec}"; outdir = pathlib.Path(outdir); w = time.time()
    if not (outdir / f"{name}.json").exists():
        agent.run(name, seed, tmax, outdir)
    if not (outdir / f"{name}.fits.json").exists():
        measure_all.ProcessPoolExecutor = functools.partial(lambda n, _: ProcessPoolExecutor(n), workers)
        measure_all.main(outdir, [name])
    return name, time.time() - w


def estimate_specimen(outdir, split, spec, log, others, tmax=60., versions=("v1", "v2")):
    rec = record_from_dir(outdir, f"{split}-{spec}")
    q, info = saved.estimates(rec, others, log, tmax, versions)
    return q, info, rec


def truth_quantiles(recipe_path, n=1000):
    """Exact quantiles of the recipe's diameter distribution (floor 0.4 nm), only for scoring a TRAINING specimen yourself."""
    import tomllib
    K = [k for c in tomllib.loads(pathlib.Path(recipe_path).read_text())["cnt"] for k in c["kind"]]
    return np.array(estimator.quantiles([(k["weight"], *k["d"]) for k in K], [(i + .5) / n for i in range(n)]))


def w1(a, b):
    return float(np.abs(np.asarray(a) - np.asarray(b)).mean())
