"""Electron dose: read what the simulator itself records while the frozen agent's own loop runs on ONE specimen, and fit the dose model.

    python scripts/dose_check.py --data /path/to/tem_cnt_data --spec S12 --out saved/dose_calibration.json

The loop below is the frozen `agent.run` loop, copied step for step, with one addition: after every image it keeps the simulator's
own dose readout (`obs.current`, `obs.dose_rate`, `obs.dose_here`, `obs.dose_max`, in electrons per square metre). It takes no truth.
It is a check of the dose model in `tem36/dose.py`, not a second experiment: no error is computed.
"""
import argparse
import json
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from tem36 import scope  # noqa: E402
import agent  # noqa: E402
import linefind  # noqa: E402
from safe_scope import SafeScope  # noqa: E402


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--data", required=True); ap.add_argument("--spec", default="S12"); ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--tmax", type=float, default=60.); ap.add_argument("--out", default="saved/dose_calibration.json"); a = ap.parse_args()
    k = int(a.spec[1:]); seed = a.seed or 2000 + k; scope.use_recipes(pathlib.Path(a.data) / "train")
    rows, rng = [], np.random.default_rng(1)
    keys = ("obs.current", "obs.dose_rate", "obs.dose_here", "obs.dose_max", "obs.dx")
    with SafeScope(f"train-{a.spec}", seed=seed) as s:
        s.set({"c2": 21.0, "view.fft": 0, "exposure": agent.SURVEY["exposure"]}); t0 = s.t
        for st, (x, y) in enumerate(agent.stops()):
            if s.t - t0 >= a.tmax: break
            s.set({"beam.blank": 1, "image.shift_x": 0, "image.shift_y": 0}); s.move_to(x * 1e-9, y * 1e-9); s.set("beam.blank", 0)
            px = None; G = None
            for j in (0, 1):
                for i in (0, 1):
                    s.set({"mag": agent.SURVEY["mag"], "obj.focus": agent.SURVEY["focus"], "image.shift_x": (i - .5) * 1024e-9, "image.shift_y": (j - .5) * 1024e-9})
                    f = s.acquire(agent.SURVEY["exposure"]); n = f.data.shape[0]; G = np.zeros((2 * n, 2 * n), np.float32) if G is None else G
                    G[j * n:j * n + n, i * n:i * n + n] = f.data / np.median(f.data); px = f.dx * 1e9
                    rows.append(dict(stop=st, kind="survey_tile", exposure=f.exposure, t=s.t - t0, **{q: float(f.console[q]) for q in keys}))
            L, rim, Z = linefind.find(G, px, agent.SURVEY["focus"] * 1e9)
            for i in rng.permutation(len(L)):
                if s.t - t0 >= a.tmax: break
                o = [l["xy"] for j, l in enumerate(L) if j != i]
                q = agent.target(L[i], np.concatenate(o) if o else np.zeros((0, 2)))
                if q is None: continue
                p, th, bad = q
                s.set({"mag": agent.CLOSE["mag"], "obj.focus": agent.CLOSE["focus"], "image.shift_x": float(np.clip(p[0], -1000, 1000)) * 1e-9, "image.shift_y": float(np.clip(p[1], -1000, 1000)) * 1e-9})
                f = s.acquire(agent.CLOSE["exposure"])
                rows.append(dict(stop=st, kind="close", exposure=f.exposure, t=s.t - t0, **{q: float(f.console[q]) for q in keys}))
    E = 1.602176634e-19; cur = np.array([r["obs.current"] for r in rows]); rate = np.array([r["obs.dose_rate"] for r in rows])
    # model: dose at the beam centre = rate x beam-on seconds since the stop began (beam blanked while the stage moves)
    pred = []; on = {}
    for r in rows:
        on[r["stop"]] = on.get(r["stop"], 0.) + r["exposure"]; pred.append(rate[0] * on[r["stop"]])
    obs = np.array([r["obs.dose_max"] for r in rows]); err = np.abs(np.array(pred) / obs - 1)
    last = {}
    for r in rows: last[r["stop"]] = r["obs.dose_max"]          # dose_max is local to the current spot: it restarts at every new stage position
    res = dict(specimen=a.spec, seed=seed, tmax=a.tmax, current_A=float(cur.mean()), current_constant=bool(np.ptp(cur) < 1e-3 * cur.mean()),
               dose_rate_e_per_m2_s=float(rate.mean()), dose_rate_e_per_A2_s=float(rate.mean() / 1e20), rate_constant=bool(np.ptp(rate) < 1e-3 * rate.mean()),
               spot_area_um2=float(cur.mean() / E / rate.mean() * 1e12), images=len(rows), stops=len(last),
               max_rel_error_model_vs_dose_max_all_images=float(err.max()), model="dose at the beam centre = rate x seconds of beam-on at that stage position (beam blanked while the stage moves)",
               per_stop_end_dose_max_e_per_A2=[float(v / 1e20) for v in last.values()])
    pathlib.Path(a.out).write_text(json.dumps(dict(summary=res, rows=rows), indent=0)); print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
