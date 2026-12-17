"""Measures every close-up the agent took. Images and the agent's own log only, never the truth.   python measure_all.py RUNDIR NAME..."""
import json, math, pathlib, sys, time
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import bundlefit, tubefit

CFG = dict(z_min=6.9, length=30., search=16., dth=.25, sd_max=.5, ratio=1.06, bundle_dmin=.8, chi_max=8.)   # frozen with out/frozen36.sha256


def one(a):
    im, px, th = a
    r = tubefit.measure(im.astype(np.float32) / 16, px, -400., 5.2e-5, CFG["length"], CFG["search"], th, CFG["dth"])
    q = dict(d=r["d"], sd=(r["hi"] - r["lo"]) / 2, walls=r["walls"], z=r["z"], chi=r["chi"], amp=r["amp"], theta=r["theta"], offset=r["offset"], n=1, kind="lone")
    if r["z"] < CFG["z_min"]: q["kind"] = "reject"
    elif r["chi"] > (1.15 if r["d"] < 7 else 4.):
        b = bundlefit.fit_bundle(r["u"], r["prof"], r["noise"], -400., px)
        q["bundle"] = {k: b[k] for k in ("d", "mean", "sd", "pitch", "walls", "n", "chi", "amp")}
        if r["chi"] > CFG["ratio"] * b["chi"] and b["d"] >= CFG["bundle_dmin"]:
            q.update(kind="bundle", lone_d=r["d"], d=b["mean"], sd=b["sd"], walls=b["walls"], n=b["n"])
    if q["sd"] > CFG["sd_max"] or (q["kind"] == "lone" and q["chi"] > CFG["chi_max"]): q["kind"] = "reject"
    return q


def main(root, names):
    root = pathlib.Path(root)
    with ProcessPoolExecutor(4) as ex:
        for nm in names:
            w = time.time(); J = json.loads((root / f"{nm}.json").read_text()); I = np.load(root / f"{nm}.npz")["ims"]
            C = [r for r in J["log"] if r["kind"] == "close"]
            F = list(ex.map(one, [(I[r["im"]], r["px"], r["th"]) for r in C], chunksize=4))
            (root / f"{nm}.fits.json").write_text(json.dumps([dict(stop=r["stop"], line=r["line"], at=r["at"], t=r["t"], **f) for r, f in zip(C, F)]))
            print(nm, len(F), {k: sum(f["kind"] == k for f in F) for k in ("lone", "bundle", "reject")}, f"{time.time() - w:.0f} s", flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
