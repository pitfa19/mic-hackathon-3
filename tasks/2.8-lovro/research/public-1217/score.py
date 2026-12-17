"""2.8 scorer: the only code that reads holdout answers. Lattice length abs error (A) over a, b, c; group-bootstrap CI."""

import pickle, json, numpy as np

X = {r["i"]: r["group"] for r in pickle.load(open("inputs.pkl", "rb")) if r["hold"]}
T = pickle.load(open("answers_hold_SCORER_ONLY.pkl", "rb"))
P = json.load(open("predictions.json"))
ids = sorted(T)
Y = np.array([T[i]["lat"][:3] for i in ids])
g = np.array([X[i] for i in ids])
ug = np.unique(g)
assert set(T) == set(X) and len(T) == 620 and len(ug) == 393
assert all(set(pred) == set(map(str, T)) for pred in P.values())
R = {}
E = {}
for k, v in P.items():
    p = np.array([v[str(i)] for i in ids])
    assert p.shape == Y.shape and np.isfinite(p).all()
    e = np.abs(p - Y)
    E[k] = e.mean(1)
    R[k] = dict(
        mae_abc=float(e.mean()),
        mae_a=float(e[:, 0].mean()),
        mae_b=float(e[:, 1].mean()),
        mae_c=float(e[:, 2].mean()),
        frac_rows_mean_err_le_0p1=float((e.mean(1) <= 0.1).mean()),
    )
ctrls = ["C0_median", "C1_composition_gb", "C2_fft_retrieval_k5"]
best = min(ctrls, key=lambda k: R[k]["mae_abc"])
cand = "CAND_comp_plus_imagephysics_gb"
rng = np.random.default_rng(0)
gi = {u: np.flatnonzero(g == u) for u in ug}
bs = []
for _ in range(1000):
    s = np.concatenate([gi[u] for u in rng.choice(ug, ug.size)])
    bs.append(E[best][s].mean() - E[cand][s].mean())
ratio = R[best]["mae_abc"] / R[cand]["mae_abc"]
R["check"] = dict(
    strongest_control=best,
    ratio_control_over_candidate=ratio,
    ten_x=bool(ratio >= 10),
    gain_A=float(R[best]["mae_abc"] - R[cand]["mae_abc"]),
    gain_ci95_group_bootstrap=[
        float(np.percentile(bs, 2.5)),
        float(np.percentile(bs, 97.5)),
    ],
    win=bool(np.percentile(bs, 2.5) > 0),
    beats_removal=bool(
        R[cand]["mae_abc"] < R["REMOVAL_imagephysics_only_gb"]["mae_abc"]
    ),
    rows=len(ids),
    groups=int(ug.size),
)
print(json.dumps(R))
