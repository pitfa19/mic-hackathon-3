"""Render one clip per storyboard shot into clips/. Same data as paper/figures/make.py.
    uv run --with matplotlib --with numpy python3 scenes.py            all clips
    uv run --with matplotlib --with numpy python3 scenes.py loss --still   last frame of one clip as PNG"""
import pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "paper/figures"))
import make as D
import matplotlib.pyplot as plt, numpy as np
from matplotlib.colors import LinearSegmentedColormap
S, C, EX = D.S, D.C, D.EX; S.use("video"); X = D.X; FPS = S.VIDEO["fps"]; OUT = HERE / "clips"
Q, STICKY, LOSS = EX["curves"]["less sticky"], EX["curves"]["sticky"], EX["new_material_curve"]
ease = lambda t, a, b: float(np.clip((t - a) / (b - a), 0, 1)) ** 2 * (3 - 2 * float(np.clip((t - a) / (b - a), 0, 1)))
NOTE = "Real curves, SBS-PS example map, nanosurf 2.0.7"


def page(title, sub="", note=NOTE):
    f = plt.figure(); f.text(.07, .905, title, fontsize=46, fontweight="bold", va="center"); s = f.text(.07, .825, sub, fontsize=30, color=C["muted"], va="center")
    f.text(.93, .035, note, fontsize=19, color=C["muted"], ha="right"); return f, s
def curve_axes(f, box=(.11, .17, .82, .58), lim=(-27, 17)):
    a = f.add_axes(box); a.set_xlim(-2, 151); a.set_ylim(*lim); a.set_xlabel("sample number"); a.set_ylabel("force, nN"); a.grid(axis="x", visible=False); a.tick_params(length=0); return a
def partial(line, y, k, x=X): n = max(1, int(round(k * len(x)))); line.set_data(x[:n], np.asarray(y)[:n])


def problem(T):
    f, s = page("One pixel gives one force curve", "The tip comes down, touches, sticks, and lets go. 150 numbers every time."); a = curve_axes(f); l, = a.plot([], [], color=C["ink"], lw=5); dot, = a.plot([], [], "o", ms=18, color=C["ink"])
    y = np.array(STICKY["full"]); tags = [(int(y.argmax()), "peak force", 2.3, (0, 34)), (int(y.argmin()), "adhesion: how hard it sticks", 4.6, (-40, -8))]
    tx = [a.annotate(t, (i, y[i]), xytext=o, textcoords="offset points", ha="center" if k == 0 else "right", va="center", fontsize=30, alpha=0) for k, (i, t, _, o) in enumerate(tags)]
    def up(t):
        k = ease(t, .4, 6); partial(l, y, k); n = max(0, int(round(k * 150)) - 1); dot.set_data([n], [y[n]])
        for z, (_, _, t0, _) in zip(tx, tags): z.set_alpha(ease(t, t0 + .6, t0 + 1.4))
    return f, up, 7


def sparse(T):
    f, s = page("Keep 15 points, join them with straight lines", "100 x 100 pixels already give 1.5 million numbers. Can we keep fewer?"); a = curve_axes(f, lim=(-6, 14)); y = np.array(Q["full"]); p = np.array(Q["even_points"])
    full, = a.plot(X, y, color=C["highlight"], lw=7, alpha=.5); d, = a.plot([], [], "s", ms=17, color=C["baseline"], mec="white", mew=2, zorder=5); l, = a.plot([], [], color=C["muted"], lw=5)
    e = f.text(.91, .68, f"error {Q['error_linear']:.1f} %", fontsize=44, ha="right", color=C["negative"], fontweight="bold", alpha=0)
    def up(t):
        n = int(ease(t, 1, 3.4) * 15 + .5); d.set_data(p[:n], y[p[:n]]); partial(l, Q["linear"], ease(t, 3.8, 6.2) if t > 3.8 else 0); e.set_alpha(ease(t, 6.2, 6.9)); full.set_alpha(.5)
    return f, up, 7


def learn(T):
    f, s = page("Step 1: learn from full curves", "The computer sorts them into 8 groups and learns how the points move together."); a = curve_axes(f); Y = np.array(EX["sample_curves"]); sticky = Y.min(1) < -8
    L = [a.plot([], [], color=C["baseline"], lw=2.2, alpha=.75)[0] for _ in Y]; g = [f.text(.62, .71, "less sticky material", fontsize=30, color=C["ours"], alpha=0), f.text(.50, .24, "sticky material", fontsize=30, color=C["good"], alpha=0)]
    def up(t):
        for k, l in enumerate(L): partial(l, Y[k], ease(t, .2 + .13 * k, 1.2 + .13 * k)); l.set_color(C["baseline"] if t < 7 else C["good"] if sticky[k] else C["ours"])
        for z in g: z.set_alpha(ease(t, 7, 7.8))
    return f, up, 8


def choose(T):
    f, s = page("Step 2: choose 15 moments to measure", "The same moments for every curve. Many of them sit where the tip lets go."); a = curve_axes(f, lim=(-6, 14)); y = np.array(Q["full"]); p = np.array(Q["ours_points"])
    a.plot(X, y, color=C["highlight"], lw=7, alpha=.35); V = [a.axvline(i, color=C["ours"], lw=3, alpha=0) for i in p]; d, = a.plot([], [], "o", ms=18, color=C["ours"], mec="white", mew=2, zorder=5)
    k74 = p.tolist().index(74); z = a.annotate("sample 74", (74, y[74]), xytext=(30, 22), textcoords="offset points", fontsize=28, alpha=0)
    def up(t):
        n = int(ease(t, .8, 5.5) * 15 + .5); d.set_data(p[:n], y[p[:n]])
        for i, v in enumerate(V): v.set_alpha(.35 if i < n else 0)
        z.set_alpha(ease(t, 5.8, 6.6))
    return f, up, 7


def rebuild(T):
    f, s = page("Step 3: rebuild the other 135 points", "Only the 15 blue points are measured. The blue line is computed."); a = curve_axes(f, lim=(-6, 14)); y = np.array(Q["full"]); p = np.array(Q["ours_points"])
    a.plot(X, y, color=C["highlight"], lw=10, alpha=.5, label="measured, 150 points"); l, = a.plot([], [], color=C["ours"], lw=4, label="rebuilt from 15 points"); a.plot(p, y[p], "o", ms=17, color=C["ours"], mec="white", mew=2, zorder=5); a.legend(frameon=False, loc="upper left", fontsize=26)
    e = f.text(.91, .68, f"error {Q['error_ours']:.1f} %", fontsize=44, ha="right", fontweight="bold", alpha=0)
    def up(t): partial(l, Q["ours"], ease(t, 1, 7)); e.set_alpha(ease(t, 7.2, 8))
    return f, up, 8.2


def maps(T):
    M = {k: np.array(v) for k, v in EX["adhesion_map_nN"].items()}; f, s = page("Does the adhesion map survive?", "Left: the map from full curves. Right: how far off each pixel is.", NOTE + ", development rows")
    seq = LinearSegmentedColormap.from_list("b", ["#f3f7fd", C["ours"], "#0b2f66"]); err = LinearSegmentedColormap.from_list("r", ["#ffffff", C["negative"], "#5a0f1b"]); A = []
    for k, (t, z, cm, v) in enumerate((("full curves", M["full"], seq, 20), ("error, straight lines", np.abs(M["linear"] - M["full"]), err, 5), ("error, ours", np.abs(M["ours"] - M["full"]), err, 5))):
        a = f.add_axes((.06 + .305 * k, .235, .285, .5)); im = a.imshow(z, cmap=cm, vmin=0, vmax=v, aspect="equal"); a.set_xticks([]); a.set_yticks([]); a.grid(False); ti = a.set_title(t, fontsize=30, pad=14)
        for q in a.spines.values(): q.set_visible(False)
        if k != 1:
            c = f.colorbar(im, cax=f.add_axes((.06 + .305 * k, .19, .285, .018)), orientation="horizontal"); c.outline.set_visible(False); c.ax.tick_params(labelsize=20, length=0); c.set_label("adhesion, nN" if k == 0 else "error, nN", fontsize=22)
        A.append((a, f.axes[-1] if k != 1 else None, im))
    def up(t):
        for k, (a, cb, im) in enumerate(A):
            v = ease(t, .2 + 2 * k, 1.2 + 2 * k); im.set_alpha(v); a.title.set_alpha(v)
    return f, up, 5.6


def result(T):
    q = D.FINAL["Forward|15"]; f, s = page("The final test: 2,500 curves, scored once", "Median error with 15 of 150 points, in % of each curve's range", "Rows 75-99 of the same map, our own scorer"); a = f.add_axes((.25, .14, .6, .6)); B = []
    rows = [("whole curve", "rmse", 2.4), ("adhesion", "adhesion", 1.2), ("peak force", "peak", 0)]
    for n, k, y in rows:
        for j, (m, c) in enumerate((("linear", "baseline"), ("ours", "ours"))):
            v = q[m][k][0]; b = a.barh(y - .38 * j, 0, .34, color=C[c]); big = k == "rmse" and m == "ours"; t = a.text(0, y - .38 * j, "", va="center", fontsize=52 if big else 30, fontweight="bold" if big else "normal", color=C["highlight"] if big else C["ink"]); B.append((b[0], t, v, {"rmse": .5, "adhesion": 4, "peak": 6.5}[k]))
    a.set_yticks([y - .19 for *_, y in rows], [n for n, *_ in rows], fontsize=34, color=C["ink"]); a.set_xlim(0, 8.4); a.set_ylim(-.75, 2.75); a.grid(False); a.set_xticks([]); a.tick_params(length=0); a.spines["bottom"].set_visible(False)
    h = [plt.Rectangle((0, 0), 1, 1, color=C[c]) for c in ("baseline", "ours")]; a.legend(h, ["straight lines", "ours"], frameon=False, fontsize=28, loc="center right", bbox_to_anchor=(1.05, .42)); tie = a.text(.75, -.19, "a tie", fontsize=34, fontweight="bold", va="center", alpha=0)
    def up(t):
        for b, x, v, t0 in B: k = ease(t, t0, t0 + 1.6); b.set_width(v * k); x.set_x(v * k + .08); x.set_text(f"{v * k:.2f} %" if k > 0 else "")
        tie.set_x(1.35); tie.set_alpha(ease(t, 8.2, 8.9))
    return f, up, 9


def loss(T):
    n = D.new_material(); lin = D.NEW["cluster 0->1"]["linear"]["rmse"]; f, s = page("Where it loses: a material it has never seen", "Learned on the less sticky material, used on the sticky one", "Development rows, a simpler learned version, 15 even points"); a = curve_axes(f, (.09, .17, .5, .57), (-27, 30)); y = np.array(LOSS["full"])
    a.plot(X, y, color=C["highlight"], lw=10, alpha=.5, label="measured"); s1, = a.plot([], [], color=C["muted"], lw=4, ls="--", label="straight lines"); s2, = a.plot([], [], color=C["negative"], lw=5, label="learned, wrong material"); a.legend(frameon=False, fontsize=24, loc="upper left", borderpad=0)
    b = f.add_axes((.68, .24, .25, .5)); v = [lin, n[0], n[2]]; bars = b.bar(range(3), [0] * 3, .62, color=[C["baseline"], C["negative"], C["ours"]]); b.set_xticks(range(3), ["straight\nlines", "learned,\nno new\ncurves", "with 50\nnew\ncurves"], fontsize=23, color=C["ink"]); b.set_ylim(0, 12.5); b.set_yticks([]); b.grid(False); b.tick_params(length=0); b.spines["left"].set_visible(False); b.set_title("median error, % of range", fontsize=25)
    tx = [b.text(i, 0, "", ha="center", fontsize=34, fontweight="bold") for i in range(3)]; T0 = (4.6, 5.2, 8)
    def up(t):
        partial(s1, LOSS["linear"], ease(t, .5, 2) if t > .5 else 0); partial(s2, LOSS["simple"], ease(t, 2.2, 4.4) if t > 2.2 else 0)
        for k in range(3): h = v[k] * ease(t, T0[k], T0[k] + 1.2); bars[k].set_height(h); tx[k].set_y(h + .25); tx[k].set_text(f"{h:.2f}" if h > 0 else "")
    return f, up, 9.4


def second(T):
    M = D.SECOND["maps"]; f, s = page("A second dataset: 12 maps of another polymer", "With 50 full curves from the new map, it wins on 12 of 12", "Data: Haartsen et al., 4TU.ResearchData, CC BY-NC-SA 4.0. Simpler version, 26 of 255 points"); a = f.add_axes((.31, .17, .6, .55)); R = []
    for k, (m, n) in enumerate(D.MAPS):
        yy = -k - (.6 if k > 8 else 0); l, o = (M[f"{m}|26"][x]["rmse"] for x in ("linear", "learned_50")); c, = a.plot([l, l], [yy, yy], color=C["grid"], lw=6, zorder=1); a.plot(l, yy, "s", ms=15, color=C["baseline"], label="straight lines" if k == 0 else None); p, = a.plot(l, yy, "o", ms=17, color=C["ours"], label="learned, 50 new curves" if k == 0 else None); R.append((c, p, l, o))
    a.axhline(-8.8, color=C["muted"], lw=2, ls=(0, (5, 4))); a.text(8.8, -9.0, "final maps, scored once", fontsize=21, ha="right", va="top", color=C["muted"]); a.set_yticks([-k - (.6 if k > 8 else 0) for k in range(12)], [n for _, n in D.MAPS], fontsize=21, color=C["ink"]); a.set_xscale("log"); a.set_xlim(.1, 10); a.set_xticks([.1, 1, 10], ["0.1", "1", "10"]); a.set_xlabel("curve error, nN"); a.tick_params(which="both", length=0); a.grid(axis="y", visible=False)
    a.legend(frameon=False, fontsize=25, ncol=2, loc="lower center", bbox_to_anchor=(.5, .98), borderpad=0)
    def up(t):
        for k, (c, p, l, o) in enumerate(R): v = float(np.exp(np.log(l) + (np.log(o) - np.log(l)) * ease(t, .8 + .25 * k, 2.2 + .25 * k))); p.set_xdata([v]); c.set_xdata([v, l])
    return f, up, 5.6


def limits(T):
    f, s = page("What it does not do", "Third dataset: passed with 13 and 26 points, failed its main claim at 5 to 25 %", "Sources: solutions/frane/README.md. Third dataset: Wagner et al., Zenodo, CC BY-NC-ND 4.0, simpler version"); L = ["It saves data. It does not make the scan faster.", "It needs full curves from the same material first.", "15 points are too few for stiffness.", "Not yet tested on the instrument itself."]
    t_ = [(f.text(.1, .7 - .14 * k, "–", fontsize=38, color=C["negative"], alpha=0, va="center"), f.text(.13, .7 - .14 * k, x, fontsize=38, alpha=0, va="center")) for k, x in enumerate(L)]
    def up(t):
        for k, p in enumerate(t_):
            for z in p: z.set_alpha(ease(t, .3 + 1.4 * k, 1 + 1.4 * k))
    return f, up, 5.6


SHOTS = [("problem", problem, 10), ("sparse", sparse, 9), ("learn", learn, 12), ("choose", choose, 10), ("rebuild", rebuild, 11), ("maps", maps, 10), ("result", result, 14), ("loss", loss, 13), ("second", second, 10), ("limits", limits, 9)]


def render(name, make, T, still):
    f, up, still_from = make(T); f.canvas.draw()
    if still: up(T); f.savefig(OUT / f"{name}.png"); plt.close(f); return
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{S.VIDEO['width']}x{S.VIDEO['height']}", "-r", str(FPS), "-i", "-", "-threads", "3", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", str(OUT / f"{name}.mp4")], stdin=subprocess.PIPE); buf = None
    for k in range(int(T * FPS)):
        t = k / FPS
        if buf is None or t <= still_from + 3.5: up(t); f.canvas.draw(); buf = f.canvas.buffer_rgba().tobytes()     # after that nothing moves
        p.stdin.write(buf)
    p.stdin.close(); assert p.wait() == 0; plt.close(f); print(name, T, "s", flush=True)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True); pick = [a for a in sys.argv[1:] if not a.startswith("-")]
    for n, m, T in SHOTS:
        if not pick or n in pick: render(n, m, T, "--still" in sys.argv)
