"""Robust handling of an unfamiliar folder of recipes, for `organiser_run.py`. Wrapper code only: the frozen files are not touched.

Normal input (files `S<n>.toml`, a log line like the training ones) goes through exactly the path the public replay used, so the
estimates are bit-identical to it. Everything else is handled here and reported in plain words:
  - file names: any `*.toml`; the output key is the file stem (what the organiser's score.py reads: `f.stem`). A name that is not `S<n>` gets a
    safe alias for the simulator (its wrapper accepts only `S<n>`) and a seed of its own;
  - log line: scientific notation and spacing are parsed; a missing or unusable `catalyst_nm` or `feed` makes the agent fall back to the images
    with a broad prior (no 0.85 rule); an impossible feed (the double-walled share would exceed 1) is capped, with a warning;
  - no tube found: the estimate is the prior, with a warning; an estimate that is not finite is an error, never a silent file.
Only line 1 of a recipe is read here, with `readline()`.
"""
import math
import re

import numpy as np

from . import saved
import estimator
import post2 as V

NUM = r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?"
NORMAL_NAME = re.compile(r"S(\d+)")


def read_first_line(path):
    with open(path) as f:
        return f.readline()


def parse_log_line(text):
    """{name: float} from `# reactor: catalyst_nm = 4.5, temperature_C = 736, ...`; accepts 1.5e-1, `a=2.0`, `a: 2`."""
    out = {}
    for k, v in re.findall(rf"([A-Za-z_]\w*)\s*[=:]\s*({NUM})", text.strip().lstrip("#")):
        out[k] = float(v)
    return out


def check_log(log, others):
    """(log or None, mode, warnings). mode 'rule' = the normal estimate; 'broad' = images with a broad prior (no usable catalyst or feed)."""
    warn = []; cat, feed = log.get("catalyst_nm"), log.get("feed")
    ok_cat = cat is not None and math.isfinite(cat) and cat > 0
    ok_feed = feed is not None and math.isfinite(feed) and feed >= 0
    for k, ok, v in (("catalyst_nm", ok_cat, cat), ("feed", ok_feed, feed)):
        if not ok:
            warn.append(f"log line: {k} is {'missing' if v is None else f'unusable ({v})'}: using the images with a broad prior, WITHOUT the reactor-log rule")
    if not (ok_cat and ok_feed):
        return log, "broad", warn
    c = estimator.fit(others); lo, hi = min(r["log"]["catalyst_nm"] for r in others), max(r["log"]["catalyst_nm"] for r in others)
    if not (.5 * lo <= cat <= 2 * hi):
        warn.append(f"log line: catalyst_nm = {cat} is far outside the training range {lo} to {hi}; the 0.85 rule is an extrapolation here")
    cap = .98 / c["dw_feed"]
    if feed > cap:
        warn.append(f"log line: feed = {feed} is impossible for the learned share of double-walled tubes; capped at {cap:.3f}")
        log = dict(log, feed=cap)
    return log, "rule", warn


class BroadPrior(V.Prior2):
    """No log rule: the main diameter may be anywhere within a factor of 12 of the training median (log-normal spread 1.0)."""
    def __init__(self, others, log):
        cat = float(np.median([r["log"]["catalyst_nm"] for r in others])); feed = float(np.median([r["log"]["feed"] for r in others]))
        super().__init__(others, dict(log, catalyst_nm=cat, feed=log["feed"] if log.get("feed") is not None and math.isfinite(log["feed"]) and log["feed"] >= 0 else feed), 1., 1.0, 0.0)


def estimate(rec, others, log, mode, version, tmax):
    """(1000 quantiles, info, warnings). The normal mode is `saved.estimates`, unchanged."""
    warn = []; D = saved.P.rows(saved.measurements(rec, tmax))
    if not D:
        warn.append("no tube was measured in the allowed time: the estimate is the prior alone")
    if mode == "rule":
        q, info = saved.estimates(rec, others, log, tmax, versions=(f"v{version}",)); q = q[f"v{version}"]; exp = info["expected"][f"v{version}"]
    else:
        q, exp = BroadPrior(others, log).estimate(D)
    q = np.asarray(q, float)
    if q.shape != (1000,) or not np.all(np.isfinite(q)) or not np.isfinite(exp):
        raise ValueError(f"estimate is not finite (shape {q.shape}, expected error {exp}); nothing written for this specimen")
    return q, dict(tubes=len(D), expected=float(exp), mode=mode), warn
