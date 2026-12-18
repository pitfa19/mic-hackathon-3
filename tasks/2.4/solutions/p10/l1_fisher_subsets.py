"""2.4 planning: Cramer-Rao bounds of L1 for subsets of image observables (public nominal model only)."""
import time, numpy as np
from mlm3.column_oracle.identifiability import fisher, default_design, NOISE, NominalModel
BIG = 1e6
subsets = {
  "mag+rot": ["mag_rel", "rotation_rad"],
  "mag+rot+beam_cam": ["mag_rel", "rotation_rad", "beam_cam_m"],
  "mag+rot+beam_cam+spot": ["mag_rel", "rotation_rad", "beam_cam_m", "spot_rel"],
  "all": list(NOISE),
}
m = NominalModel("L1")
for name, keep in subsets.items():
    nz = {k: (v if k in keep else (v * BIG)) for k, v in NOISE.items()}
    if "defocus_m" not in keep: nz["defocus_rel"] = BIG
    t0 = time.time(); r = fisher("L1", default_design("L1"), noise=nz, model=m, verbose=False)
    print("== %s (%.0f s): mean ratio %.3f" % (name, time.time() - t0, np.mean([x["ratio"] for x in r["rows"]])))
    for x in r["rows"]: print("   %-40s crb/prior %.3f %s" % (x["parameter"], x["ratio"], x["verdict"]))
