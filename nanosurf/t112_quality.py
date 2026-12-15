"""Trace/retrace reproducibility of local height changes."""
import numpy as np
from nsdata import load

a, b = [load(s)["topo_m"] * 1e9 for s in ("Forward", "Backward")]
rng = np.random.default_rng(42)
pixel = rng.normal(size=a.shape)
line = rng.normal(size=(len(a), 1))
print("polymer", a.shape, "trace/retrace height correlation", f"{np.corrcoef(a.ravel(),b.ravel())[0,1]:.6f}")
for noise, stripe in [(0,0), (1,0), (5,0), (5,5)]:
    test = b + noise*pixel + stripe*line
    score = np.mean([np.corrcoef(np.diff(a,axis=i).ravel(), np.diff(test,axis=i).ravel())[0,1]
                     for i in (0,1)])
    print(f"added pixel/row sigma nm {noise}/{stripe}  gradient agreement {score:.6f}")
