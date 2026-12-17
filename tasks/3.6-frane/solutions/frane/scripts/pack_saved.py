"""How the small saved files in saved/ were made from the raw run folders. Needs the original working folder of the runs
(not in the repository: about 2.5 GB of simulator images), so it is documentation and is not part of reproduce.py.

    python3 scripts/pack_saved.py MINI36_DIR            # writes saved/ next to this script's parent

Only numbers are kept: run logs without the line-strength arrays, the fits, the estimates and the scorer's outputs.
No image and no recipe file is copied, except for the one development example (`example_S12.npz`, a survey crop and one close-up).
"""
import gzip, json, pathlib, shutil, sys
import numpy as np

SRC = pathlib.Path(sys.argv[1]).resolve()
OUT = pathlib.Path(__file__).resolve().parent.parent / "saved"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(SRC))
R = lambda x: round(float(x), 2)


def gz(path, obj):
    with gzip.open(OUT / path, "wt") as f:
        json.dump(obj, f, separators=(",", ":"))


def run_record(split, d, spec):
    J = json.loads((d / f"{split}-{spec}.json").read_text()); F = json.loads((d / f"{split}-{spec}.fits.json").read_text())
    S = [dict(stop=r["stop"], stage=[R(r["stage"][0]), R(r["stage"][1])], t=R(r["t"]), lines=[dict(xy=l["xy"], length=l["length"]) for l in r["lines"]]) for r in J["log"] if r["kind"] == "survey"]
    C = [dict(stop=r["stop"], line=r["line"], t=R(r["t"]), px=r["px"]) for r in J["log"] if r["kind"] == "close"]
    return dict(seed=J["seed"], tmax=J["tmax"], surveys=S, closeups=C, fits=F)


def pack_runs():
    sets = {"final": ("train", SRC / "out/final", [f"S{i}" for i in range(1, 34)]),
            "dev2": ("train", SRC / "out/dev2", ["S3", "S9", "S12", "S15", "S22", "S31"]),
            "eval": ("eval", SRC / "v2/out/eval", [f"S{i}" for i in range(1, 26)]),
            "rep3000": ("train", SRC / "v2/out/rep3000", ["S1", "S13", "S17", "S20", "S21", "S24", "S27", "S30", "S5", "S8"]),
            "rep4000": ("train", SRC / "v2/out/rep4000", ["S1", "S13", "S17", "S20", "S21", "S24", "S27", "S30", "S5", "S8"])}
    for k, (split, d, names) in sets.items():
        gz(f"runs_{k}.json.gz", {n: run_record(split, d, n) for n in names})


def pack_recipes():
    """Habits for the estimate: the log line and the sampling parameters of the 33 training recipes (derived numbers, not the files)."""
    import posterior as P, tomllib, estimator
    R_ = P.load(); out = []
    for r in R_:
        c = tomllib.loads((estimator.TRAIN / f"{r['name']}.toml").read_text())["cnt"]
        out.append(dict(name=r["name"], log=r["log"], groups=[list(g) for g in r["groups"]], walls=r["walls"], bundle=[list(b) for b in r["bundle"]], length=c[0]["length"]))
    (OUT / "train_recipes.json").write_text(json.dumps(out, indent=0))


def pack_results():
    gz("step6.json.gz", json.loads((SRC / "out/step6.json").read_text()))
    gz("step6_dev2.json.gz", json.loads((SRC / "out/dev2_step6.json").read_text()))
    gz("stress_dev.json.gz", json.loads((SRC / "v2/out/stress_dev.json").read_text()))
    gz("stress_test.json.gz", json.loads((SRC / "v2/out/stress_test.json").read_text()))
    gz("score3_all33.json.gz", json.loads((SRC / "out/score3_all33.json").read_text()))
    # public replay: the organiser's score.py output, once per estimate file, and the three estimate files
    sc = {}
    for k in ("log", "v1", "v2"):
        sc[k] = {l.split()[0]: float(l.split()[1]) for l in (SRC / f"v2/out/eval/score_{k}.txt").read_text().split("\n") if l.startswith("S")}
    sc["info"] = json.loads((SRC / "v2/out/eval/info.json").read_text())
    (OUT / "replay_scores.json").write_text(json.dumps(sc, indent=0))
    E = {k: np.load(SRC / f"v2/out/eval/est_{k}.npz") for k in ("log", "v1", "v2")}
    np.savez_compressed(OUT / "replay_estimates.npz", **{f"{k}_{n}": E[k][n] for k in E for n in E[k].files})
    # run-to-run spread
    sp = {}
    for tag, d in (("original", "spread_final"), ("seed3000", "spread_rep3000"), ("seed4000", "spread_rep4000")):
        s = {k: {l.split()[0]: float(l.split()[1]) for l in (SRC / f"v2/out/{d}/score_{k}.txt").read_text().split("\n") if l.startswith("S")} for k in ("log", "v1", "v2")}
        s["info"] = json.loads((SRC / f"v2/out/{d}/info.json").read_text()); sp[tag] = s
    (OUT / "spread_scores.json").write_text(json.dumps(sp, indent=0))
    # small text results of side experiments
    notes = {"ablate_bundles": (SRC / "out/ablate.txt").read_text(), "explore_bias": (SRC / "out/explore_bias.txt").read_text(), "focus_sensitivity": (SRC / "out/sensitivity.txt").read_text(),
             "empty_control": {s: json.loads((SRC / f"out/empty/empty_{s}.json").read_text()) for s in ("S1", "S17", "S27")}}
    (OUT / "side_results.json").write_text(json.dumps(notes, indent=1))


def pack_example():
    """One development specimen (S12): the survey of stop `stop`, its lines, one close-up and the close-up's line. Development specimen, not one of the 27 tests."""
    d = SRC / "out/dev"; J = json.loads((d / "train-S12.json").read_text()); F = json.loads((d / "train-S12.fits.json").read_text()); I = np.load(d / "train-S12.npz")["ims"]
    S = {r["stop"]: r for r in J["log"] if r["kind"] == "survey"}; C = [r for r in J["log"] if r["kind"] == "close"]
    best = None
    for c in C:
        f = F[C.index(c)]
        if f["kind"] != "lone" or f["z"] < 20 or c["stop"] > 18: continue
        n = len(S[c["stop"]]["lines"])
        if 4 <= n <= 6 and (best is None or f["z"] > best[0]): best = (f["z"], c, f)
    z, c, f = best; k = c["stop"]; G = np.load(d / f"train-S12_survey{k:02d}.npy").astype(np.float32)
    lo, hi = np.quantile(G, [.01, .995])
    surv = np.clip((G - lo) / (hi - lo), 0, 1); surv = (surv * 255).astype(np.uint8)
    L = [np.array(l["xy"], np.float32) for l in S[k]["lines"]]
    np.savez_compressed(OUT / "example_S12.npz", survey=surv, survey_px_nm=np.float32(2.0), close=I[c["im"]], close_px_nm=np.float32(c["px"]), close_theta=np.float32(c["th"]), close_at=np.array(c["at"], np.float32),
                        lines_xy=np.concatenate(L), lines_off=np.cumsum([0] + [len(x) for x in L]), fit=json.dumps(f), stop=k, close_line=c["line"], stage=np.array(S[k]["stage"], np.float32))
    print("example stop", k, "lines", len(L), "close line", c["line"], "fit", {q: f[q] for q in ("d", "walls", "z", "chi", "kind")})


if __name__ == "__main__":
    pack_recipes(); pack_runs(); pack_results(); pack_example()
    for p in sorted(OUT.glob("*")): print(f"{p.stat().st_size / 1e3:8.0f} kB  {p.name}")
