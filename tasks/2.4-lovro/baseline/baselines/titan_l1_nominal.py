"""2.4 baseline: submit the public nominal design with the prior sigma as uncertainty (no inference).
Talks to the local oracle server (python -m mlm3.column_oracle.server --level L1 --seed 3) and times acquisitions."""
import json, sys, time
from mlm3.column_oracle.client import ColumnClient
from mlm3.column_oracle.score import prior_sigma

col = ColumnClient()
print("info:", col.info())
nom, hidden = col.nominal(), col.hidden_parameters()
col.reset(); col.set_lens("c3_lens", 0.5)
for label, change in (("new setting", True), ("same setting", False), ("new setting", True)):
    if change:
        col.set_lens("intermediate_lens", 0.95 if label else 1.0)
    t0 = time.time(); shot = col.acquire(binning=8)
    print("acquire (%s): %.2f s, image %s, beam %.3g A" % (label, time.time() - t0, shot["image"].shape, shot["beam_current_A"]))
    col.set_lens("projector_lens_2", 1.03)
est = {el: {k: [nom[el].get(k, 1.0 if k == "gain" else 0.0), prior_sigma(k, nom[el])] for k in keys}
       for el, keys in hidden.items()}
sub = {"team": "baseline-nominal", "level": "L1", "seed": 3, "acquisitions": col.info().get("used", 3),
       "estimates": est, "identifiability": {}}
json.dump(sub, open(sys.argv[1], "w"), indent=1)
print("wrote", sys.argv[1], "with", sum(len(v) for v in est.values()), "parameters")
