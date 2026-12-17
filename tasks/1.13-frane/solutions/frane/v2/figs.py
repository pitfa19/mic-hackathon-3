"""Figures for 1.13 drawn only from saved files (results/tables.json, saved/sbs_ps_regions.npz).  No curves, no Zenodo data.

    python3 figs.py [outdir]       writes fig_outcomes.png and fig_sbs_ps.png (default folder: figures/)
Used by reproduce.py and by the paper's figures/make.py (which sets the shared paper style first).
"""
import json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
PAL = {"ink": "#1b1f24", "muted": "#6b7785", "grid": "#e3e7ec", "baseline": "#91a4ba", "ours": "#3286f6", "highlight": "#e9a23b",
       "negative": "#d1495b", "good": "#16af79"}
ORDER = [("right", "right, committed", "good"), ("unsure_in_range", "not sure, truth inside range", "baseline"),
         ("unsure_out_of_range", "not sure, truth outside range", "highlight"), ("confident_wrong", "confident and wrong", "negative")]
TYPES = [("similar12", "contrast 12 %"), ("similar30", "contrast 30 %"), ("wear", "tip wear"), ("soft", "soft borders"),
         ("thick_multi", "thickness gradient, 2-3 materials"), ("thick_null", "ONE material, thickness gradient"), ("standard", "standard simulator")]

def load(name):
    return json.loads((HERE / name).read_text())

def groups(T):
    real = {"v1": dict.fromkeys([o[0] for o in ORDER], 0), "v2": dict.fromkeys([o[0] for o in ORDER], 0)}
    for m in T["real10"]["v2"].values():
        real["v1"][m["v1_outcome"]] += 1; real["v2"][m["outcome"]] += 1
    out = [("Real maps with known recipe (10)", real)]
    for key, label in TYPES:
        v = T["newmaps"][key]; out.append((f"{label} ({v['n']})", {"v1": v["v1"], "v2": v["v2"]}))
    a = T["newmaps_all"]; out.append((f"ALL new simulated maps ({a['n']})", {"v1": a["v1"], "v2": a["v2"]}))
    return out

def fig_outcomes(path, size=(7.0, 3.6), fs=7):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    T = load("results/tables.json"); G = groups(T)
    f, ax = plt.subplots(figsize=size)
    y = 0; ticks = []; labels = []
    for gi, (name, d) in enumerate(G):
        for ver, off in (("v1", 0.0), ("v2", 0.42)):
            left = 0; n = sum(d[ver].values())
            for key, _, col in ORDER:
                w = d[ver][key] / n * 100
                if w: ax.barh(y + off, w, left=left, height=0.38, color=PAL[col], edgecolor="white", lw=0.4)
                if w >= 7: ax.text(left + w / 2, y + off, f"{d[ver][key]}", ha="center", va="center", fontsize=fs - 1, color="white" if col in ("good", "negative") else PAL["ink"])
                left += w
            ax.text(101, y + off, "locked" if ver == "v1" else "v2, post-hoc", va="center", fontsize=fs - 1.5, color=PAL["muted"])
        ticks.append(y + 0.21); labels.append(name); y += 1.1
    ax.set_yticks(ticks, labels, fontsize=fs); ax.invert_yaxis(); ax.set_xlim(0, 118); ax.set_xlabel("% of maps")
    ax.grid(False); ax.set_axisbelow(True); ax.tick_params(axis="y", length=0)
    handles = [plt.Rectangle((0, 0), 1, 1, color=PAL[c]) for _, _, c in ORDER]
    ax.legend(handles, [l for _, l, _ in ORDER], ncol=4, frameon=False, fontsize=fs - 0.5, loc="lower center", bbox_to_anchor=(0.45, 1.0), columnspacing=1.2, handlelength=1.2)
    f.savefig(path, bbox_inches="tight", dpi=200); plt.close(f)

def fig_sbs(path, size=(7.0, 2.4), fs=8):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, numpy as np
    z = np.load(HERE / "saved/sbs_ps_regions.npz"); meta = load("saved/sbs_ps.json")
    f, ax = plt.subplots(1, 3, figsize=size, constrained_layout=True)
    panels = [("a  Topography", z["topography"].astype(float), "viridis", {}), ("b  Estimated regions", z["labels"], "tab10", {"vmin": 0, "vmax": 9}),
              ("c  Boundary uncertainty", z["boundary_uncertainty"].astype(float), "magma", {"vmin": 0, "vmax": 1})]
    for a, (t, img, cm, kw) in zip(ax, panels):
        im = a.imshow(img, cmap=cm, interpolation="nearest", **kw); a.set_title(t, loc="left", fontsize=fs, fontweight="bold"); a.set_axis_off()
    f.colorbar(im, ax=ax[2], shrink=0.75, pad=0.02).ax.tick_params(labelsize=fs - 1)
    f.savefig(path, bbox_inches="tight", dpi=200); plt.close(f)

if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "figures"; out.mkdir(exist_ok=True, parents=True)
    fig_outcomes(out / "fig_outcomes.png"); fig_sbs(out / "fig_sbs_ps.png"); print("figures in", out)
