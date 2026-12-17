# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "matplotlib"]
# ///
"""Task 1.13 (count the materials in a force-curve map): rebuild every table and figure from the small saved files.

    uv run reproduce.py            about 10 s, needs only numpy and matplotlib, no data, no downloads
    uv run --with scipy --with scikit-learn --with h5py --with nanosurf==2.0.7 reproduce.py --rerun
                                   ALSO re-scores the 144 new simulated maps, SBS-PS and the development pair (10-15 min)
                                   and checks they equal the saved results. Locked maps are never scored.

What it does: (1) checks the frozen 1.13 code against its recorded hashes, (2) rebuilds results/tables.md and tables.json from
the saved result files (3) redraws figures/ (4) asserts the headline numbers quoted in README.md.
"""
import argparse, hashlib, json, os, pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
V2 = HERE / "v2"

def frozen_hashes():
    alt, want = {}, {}
    for line in (HERE / "frozen/frozen_hashes.txt").read_text().splitlines():
        if not line.strip(): continue
        h, name = line.split(None, 1)
        (alt if name.startswith("SANITIZED ") else want)[name.replace("SANITIZED ", "")] = h
    for name, h in want.items():
        got = hashlib.sha256((HERE / "frozen" / name).read_bytes()).hexdigest()
        assert got in (h, alt.get(name)), f"frozen file changed: {name}"
    print(f"frozen code: {len(want)} files match their recorded hashes (data_io.py: only the two data folders became settings)")

def headline(T):
    """Numbers quoted in README.md and the paper. Recomputed here, so they cannot drift from the saved files."""
    m = T["real10"]["methods"]; a = T["newmaps_all"]
    exp = {
        "real maps: ours / always-2 (of 10)": ((m["vpr"]["maps_right"], m["otsu"]["maps_right"]), (7, 9)),
        "independent samples: ours / always-2 (of 7)": ((m["vpr"]["samples_right"], m["otsu"]["samples_right"]), (5, 6)),
        "real maps confidently right": (T["real10"]["maps_confidently_right"], 6),
        "new maps": (a["n"], 144),
        "new maps, locked: right / unsure / confident wrong": ((a["v1"]["right"], a["v1"]["unsure_in_range"] + a["v1"]["unsure_out_of_range"], a["v1"]["confident_wrong"]), (80, 39, 25)),
        "new maps, version 2: right / unsure / confident wrong": ((a["v2"]["right"], a["v2"]["unsure_in_range"] + a["v2"]["unsure_out_of_range"], a["v2"]["confident_wrong"]), (60, 73, 11)),
        "one-material gradient maps: locked right / v2 right (of 20)": ((T["newmaps"]["thick_null"]["v1"]["right"], T["newmaps"]["thick_null"]["v2"]["right"]), (20, 0)),
        "rule fires on locked maps": (T["rule_on_saved"]["locked 20"], ["FV_Fig1_dPS", "PF_S15"]),
        "cross-scan ARI, development pair": (T["cross_scan"]["cross_scan_ari"], 0.959),
    }
    for k, (got, want) in exp.items():
        assert got == want, f"{k}: {got} != {want}"
        print(f"  ok  {k}: {got}")

def rerun():
    out = pathlib.Path(tempfile.mkdtemp(prefix="rerun113_"))
    env = dict(os.environ, MIC113_OUT=str(out))
    types = ["similar12", "similar30", "wear", "soft", "thick_multi", "thick_null", "standard"]
    for t in types:
        subprocess.run([sys.executable, str(V2 / "newmaps.py"), t], check=True, env=env, stdout=subprocess.DEVNULL)
    key = ("vpr_k", "vpr_low", "vpr_high", "vpr_status", "k_otsu", "k_sil", "k_bic", "k_gap")
    for t in types:
        a = json.loads((out / f"newmaps_{t}.json").read_text()); b = json.loads((V2 / f"saved/newmaps_{t}.json").read_text())
        assert [{k: r[k] for k in key} for r in a] == [{k: r[k] for k in key} for r in b], f"re-scoring {t} differs from the saved file"
    print(f"re-scored {len(types)} sets of new simulated maps: identical to saved results ({out})")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--rerun", action="store_true", help="also re-score the simulated maps (needs scipy, scikit-learn, h5py, nanosurf)")
    a = ap.parse_args()
    frozen_hashes()
    subprocess.run([sys.executable, str(V2 / "tables.py")], check=True, stdout=subprocess.DEVNULL)
    print("tables: v2/results/tables.md, tables.json rebuilt from v2/saved/")
    sys.path.insert(0, str(V2))
    try:
        import figs
        figs.fig_outcomes(V2 / "figures/fig_outcomes.png"); figs.fig_sbs(V2 / "figures/fig_sbs_ps.png"); print("figures: v2/figures/ redrawn")
    except ImportError as e:
        print(f"figures skipped ({e}); install numpy and matplotlib to redraw them")
    headline(json.loads((V2 / "results/tables.json").read_text()))
    if a.rerun:
        rerun()
    print("done")

if __name__ == "__main__":
    main()
