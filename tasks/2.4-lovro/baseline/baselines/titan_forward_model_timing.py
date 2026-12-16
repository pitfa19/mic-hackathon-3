"""2.4 feasibility probe: is the organisers' NominalModel usable as a fit-able forward model? Times it only."""
import time, numpy as np
from mlm3.column_oracle.identifiability import NominalModel, default_design
t0 = time.time(); m = NominalModel("L1"); print("NominalModel init %.2f s; %d hidden params" % (time.time() - t0, len(m.base)))
print("default design settings:", len(default_design("L1")))
t0 = time.time(); y, s = m.observables(); print("observables() %.3f s, %d values" % (time.time() - t0, len(y)))
k = ("intermediate_lens", "gain")
t0 = time.time(); m.set_params({k: 1.02}); y2, _ = m.observables(); print("set_params+observables %.3f s; changed %d/%d observables" % (time.time() - t0, int(np.sum(np.abs(y2 - y) > 1e-12)), len(y)))
m.set_lens("c3_lens", 0.5)
t0 = time.time(); a = m.acquire(binning=8); print("model acquire() at modified params %.2f s, image %s" % (time.time() - t0, a["image"].shape))
