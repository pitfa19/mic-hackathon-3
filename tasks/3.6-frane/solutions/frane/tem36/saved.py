"""Saved small files (saved/): run records, results, estimates. No simulator needed."""
import gzip
import json

import numpy as np

from . import DATA
import post2 as V
import posterior as P0

P = V.P          # the same posterior on a 1000-point output grid (version 1 primary, version 2 post hoc)


def load_json(name):
    p = DATA / name
    with (gzip.open(p, "rt") if p.suffix == ".gz" else open(p)) as f:
        return json.loads(f.read())


def run_records(tag):
    """{spec: record} for one run set: final (33 training specimens, 125 s), dev2, eval (25), rep3000, rep4000."""
    return load_json(f"runs_{tag}.json.gz")


def measurements(rec, tmax=60):
    """Accepted, de-duplicated close-ups taken within tmax seconds of microscope time (frozen `dedupe`)."""
    L = {s["stop"]: s["lines"] for s in rec["surveys"]}
    F = P.dedupe([f for f in rec["fits"] if f["kind"] != "reject"], L)
    return [f for f in F if f["t"] <= tmax]


def estimates(rec, others, log, tmax=60, versions=("v1", "v2")):
    """{'v1': q1000, 'v2': q1000, 'log': q1000}, expected errors. Uses the log line, the measurements and the habits `others` only."""
    D = P.rows(measurements(rec, tmax)); out, exp = {}, {}
    p1 = V.Prior1(others, log); out["log"] = p1.rule(log)
    if "v1" in versions:
        out["v1"], exp["v1"] = p1.estimate(D)
    if "v2" in versions:
        p2 = V.Prior2(others, log); out["v2"], exp["v2"] = p2.estimate(D)
    return out, dict(tubes=len(D), expected=exp)
