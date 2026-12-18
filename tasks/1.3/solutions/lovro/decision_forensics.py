# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---

# %% [markdown]
# # Decision-Making Forensics: what does the agent value?
#
# Each trace is 100 decisions. At each one the agent sees 20 candidate 20×20 AFM patches and picks one.
# We model this as a **conditional logit (discrete-choice) model**, the standard model of choice among alternatives:
#
# $$R(c) = \sum_k w_k\, \tilde f_k(c), \qquad P(\text{pick } c \mid \text{candidate set}) = \frac{e^{R(c)}}{\sum_{c'} e^{R(c')}}$$
#
# * $\tilde f_k(c)$ is an interpretable feature of candidate $c$ (brightness, contrast, edges, distance to earlier picks, …),
#   **z-scored within the candidate set**, so it measures how the candidate compares to the alternatives on offer.
# * $w_k$ is the learned weight. The sign shows what the agent seeks or avoids, and the size shows how strongly
#   (log-odds per within-set standard deviation). The overall weight scale acts as an inverse temperature:
#   large weights mean a near-deterministic chooser, small weights a noisy one.
# * The predicted pick is $\arg\max_c R(c)$; the model also gives a full probability for every candidate.
#
# Features use only what is available before the decision: the 20 candidate patches, where they sit in the AFM image
# (recovered by exact matching), and the agent's **earlier** picks. The current step's `selected_patch`/`position` is
# never used as an input.
#
# **Setup.** `pip install numpy scipy pandas matplotlib igor2 scikit-image`. Data: the challenge's Google Drive folder
# (`gdown --folder "https://drive.google.com/drive/folders/16W7cHBUQkrmhtqxD47n8h-u4enUifmn6"`), placed in `data_download/`,
# `data/` or `/content/data/`. The whole notebook runs in under a minute on a laptop.

# %%
import pickle
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from igor2 import binarywave
from scipy import ndimage, optimize, stats
from skimage.morphology import skeletonize

np.random.seed(42)
pd.set_option("display.precision", 3)
plt.rcParams.update({"figure.dpi": 110, "axes.spines.top": False, "axes.spines.right": False})

DATA_DIR = next(p for p in [Path("data_download"), Path("data"), Path("/content/data")] if p.exists())
print("Data directory:", DATA_DIR.resolve())

# %% [markdown]
# ## 1. Load the AFM image and the decision traces

# %%
wave = binarywave.load(DATA_DIR / "scan_main_0000.ibw")["wave"]["wData"]
img_data = np.moveaxis(np.array(wave), -1, 0)
img = img_data[2].T  # Amplitude2, the channel the candidate patches were cut from
img = (img - img.min()) / (img.max() - img.min())

TRACE_FILES = {f"gpt_{i}": f"gpt_decision_trace_{i}.pkl" for i in range(3)}
TRACE_FILES |= {f"sim_{i}": f"simulated_decision_trace_{i}.pkl" for i in range(7)}
traces = {name: pickle.load(open(DATA_DIR / f, "rb")) for name, f in TRACE_FILES.items()}
GPT = [n for n in traces if n.startswith("gpt")]
SIM = [n for n in traces if n.startswith("sim")]
N_CAND = 20

print({n: len(t) for n, t in traces.items()})

# %% [markdown]
# ### Locate every candidate in the AFM image
#
# Candidates are exact 20×20 crops of the normalised image, so a hash of each window gives its position.
# Positions make spatial features possible (distance to earlier picks, unexplored territory).

# %%
H, W = img.shape
window_xy = {}
for y in range(H - 19):
    for x in range(W - 19):
        window_xy.setdefault(img[y:y + 20, x:x + 20].astype(np.float32).tobytes(), (x, y))


def locate(patch):
    """Centre (x, y) of a candidate patch in the AFM image."""
    x, y = window_xy[np.asarray(patch, dtype=np.float32).tobytes()]
    return x + 10, y + 10


# Sanity check: the recorded `position` of a pick is the centre of the selected patch
n_match = sum(locate(s["selected_patch"]) == tuple(s["position"]) for t in traces.values() for s in t.values())
print(f"recorded position == located centre for {n_match}/{sum(len(t) for t in traces.values())} picks")

# %% [markdown]
# ### Data facts that shape the analysis
#
# * 9 of the 10 traces are shown **identical candidate sets** at every step (only `gpt_2` has its own), so the agents
#   can be compared directly on the same decisions.
# * `score` is always 1.0 in the simulated traces and missing in the GPT traces, so it carries no information.

# %%
same_sets = {n: np.mean([np.array_equal(traces[n][s]["patches"], traces["gpt_0"][s]["patches"]) for s in range(100)])
             for n in traces}
choices = pd.DataFrame({n: [traces[n][s]["selected_candidate"] for s in range(100)] for n in traces})
print("fraction of steps with the same candidates as gpt_0:", same_sets)

agreement = pd.DataFrame({a: {b: (choices[a] == choices[b]).mean() for b in traces} for a in traces})
agreement

# %% [markdown]
# ## 2. Interpretable candidate features
#
# | group | feature | meaning |
# |---|---|---|
# | intensity | `mean`, `min`, `max` | brightness of the patch (amplitude signal) |
# | contrast | `std` | intensity spread inside the patch |
# | edges | `grad`, `edge_frac` | mean gradient magnitude, fraction of pixels on a sharp edge |
# | roughness | `lap_var`, `hf_power` | Laplacian variance, share of high-spatial-frequency power |
# | texture | `entropy` | grey-level histogram entropy |
# | morphology | `interface` | how evenly the patch straddles bright and dark phases (1 = half and half, 0 = one phase) |
# | morphology | `boundary` | fraction of pixels on a bright/dark phase boundary |
# | morphology | `wall_length`, `wall_junctions` | length of the thin dark lines (domain walls) in the patch, and the number of points where three or more walls meet |
# | context | `ctx_mean`, `ctx_boundary` | brightness and boundary density of the 60×60 neighbourhood around the patch |
# | context | `height`, `phase`, `phase_grad` | Height and Phase2 channels at the patch location (other DART channels) |
# | history | `dist_prev` | distance from the previous pick |
# | history | `novelty` | distance to the nearest earlier pick (unexplored territory) |
# | history | `familiarity` | how much the patch looks like an earlier pick (minus the distance to the nearest one in image-feature space) |
# | layout | `dist_center` | distance from the image centre |
# | presentation | `slot` | the candidate's index 0–19 in the list (order bias) |

# %%
PHASE_THRESHOLD = np.median(img)
fy, fx = np.meshgrid(np.fft.fftfreq(20), np.fft.fftfreq(20), indexing="ij")
HIGH_FREQ = np.hypot(fx, fy) > 0.25


def phase_boundary(a):
    m = (a > PHASE_THRESHOLD).astype(int)
    return (np.abs(np.diff(m, axis=0, prepend=m[:1])) + np.abs(np.diff(m, axis=1, prepend=m[:, :1]))) > 0


def patch_features(p):
    p = np.asarray(p, dtype=float)
    gy, gx = np.gradient(p)
    g = np.hypot(gx, gy)
    hist, _ = np.histogram(p, bins=16, range=(0, 1))
    hist = hist[hist > 0] / p.size
    power = np.abs(np.fft.fft2(p - p.mean())) ** 2
    bright = (p > PHASE_THRESHOLD).mean()
    return {
        "mean": p.mean(), "min": p.min(), "max": p.max(), "std": p.std(),
        "grad": g.mean(), "edge_frac": (g > 0.05).mean(),
        "lap_var": ndimage.laplace(p).var(), "hf_power": power[HIGH_FREQ].sum() / (power.sum() + 1e-12),
        "entropy": -(hist * np.log(hist)).sum(), "interface": 4 * bright * (1 - bright),
        "boundary": phase_boundary(p).mean(),
    }


def channel(i):
    c = img_data[i].T
    return (c - c.min()) / (c.max() - c.min())


IMG_BOUNDARY = phase_boundary(img)
HEIGHT, PHASE = channel(0), channel(4)
PHASE_GRAD = np.hypot(*np.gradient(PHASE))


def crop(a, cx, cy, half):
    x0, y0 = int(cx) - half, int(cy) - half
    return a[max(0, y0):y0 + 2 * half, max(0, x0):x0 + 2 * half]


def context_features(cx, cy):
    return [crop(img, cx, cy, 30).mean(), crop(IMG_BOUNDARY, cx, cy, 30).mean(),
            crop(HEIGHT, cx, cy, 10).mean(), crop(PHASE, cx, cy, 10).mean(), crop(PHASE_GRAD, cx, cy, 10).mean()]


# Domain walls: thin dark lines, found with a black top-hat filter and reduced to a one-pixel skeleton.
# Junctions are skeleton pixels with three or more skeleton neighbours (where walls branch or meet).
tophat = ndimage.black_tophat(img, size=7)
WALLS = skeletonize(tophat > np.percentile(tophat, 90))
WALL_JUNCTIONS = WALLS & (ndimage.convolve(WALLS.astype(int), np.ones((3, 3)), mode="constant") - WALLS >= 3)


def wall_features(cx, cy):
    return [crop(WALLS, cx, cy, 10).mean(), crop(WALL_JUNCTIONS, cx, cy, 10).sum()]


IMAGE_FEATURES = list(patch_features(np.zeros((20, 20)))) + ["wall_length", "wall_junctions"]
CONTEXT_FEATURES = ["ctx_mean", "ctx_boundary", "height", "phase", "phase_grad"]
HISTORY_FEATURES = ["dist_prev", "novelty", "familiarity"]
FEATURES = IMAGE_FEATURES + CONTEXT_FEATURES + HISTORY_FEATURES + ["dist_center", "slot"]
N_IMG = len(IMAGE_FEATURES)

base = {}
for name, t in traces.items():
    steps = sorted(t)
    xy = np.array([[locate(p) for p in t[s]["patches"]] for s in steps], dtype=float)
    base[name] = {
        "img_raw": np.array([[[*patch_features(p).values(), *wall_features(*c)] for p, c in zip(t[s]["patches"], xy[i])]
                             for i, s in enumerate(steps)]),
        "ctx_raw": np.array([[context_features(*c) for c in step] for step in xy]),
        "xy": xy,
        "y": np.array([t[s]["selected_candidate"] for s in steps]),
    }

# Global scale for image features, used to measure look-alike distance between patches
all_img = np.concatenate([b["img_raw"].reshape(-1, N_IMG) for b in base.values()])
G_MU, G_SD = all_img.mean(0), all_img.std(0)


def history_features(b, direction="past", k=None):
    """dist_prev, novelty, familiarity per candidate, measured against the agent's picks.

    direction="past" uses picks made *before* each decision (what the agent could remember).
    direction="future" uses picks made *after* it: a placebo used only in the memory test of section 5.
    k limits the reference window to the k nearest picks in time (None = all of them).
    """
    n = len(b["y"])
    pick_xy = b["xy"][np.arange(n), b["y"]]
    img_g = (b["img_raw"] - G_MU) / G_SD
    pick_f = img_g[np.arange(n), b["y"]]
    out = np.zeros((n, N_CAND, 3))
    for t in range(n):
        if direction == "past":
            ref, nearest = np.arange(0 if k is None else max(0, t - k), t), t - 1
        else:
            ref, nearest = np.arange(t + 1, n if k is None else min(n, t + 1 + k)), t + 1
        if len(ref) == 0:
            continue  # undefined (first decision); z-scores to 0
        d_xy = np.linalg.norm(b["xy"][t][:, None] - pick_xy[ref][None], axis=-1)
        d_img = np.linalg.norm(img_g[t][:, None] - pick_f[ref][None], axis=-1)
        out[t] = np.c_[np.linalg.norm(b["xy"][t] - pick_xy[nearest], axis=1), d_xy.min(1), -d_img.min(1)]
    return out


def zscore_within_set(X):
    """Standardise each feature across the candidates of every decision; constant features become 0."""
    sd = X.std(1, keepdims=True)
    return np.where(sd > 1e-12, (X - X.mean(1, keepdims=True)) / np.where(sd > 1e-12, sd, 1), 0.0)


def assemble(b, hist):
    layout = np.stack([np.linalg.norm(b["xy"] - [W / 2, H / 2], axis=-1),
                       np.broadcast_to(np.arange(N_CAND, dtype=float), b["y"].shape + (N_CAND,))], -1)
    return zscore_within_set(np.concatenate([b["img_raw"], b["ctx_raw"], hist, layout], -1))


data = {name: {**b, "Z": assemble(b, history_features(b))} for name, b in base.items()}
print("feature tensor per trace (steps, candidates, features):", data["gpt_0"]["Z"].shape)

# %% [markdown]
# ## 3. The conditional-logit model

# %%
def neg_log_lik(w, Z, y, lam):
    R = Z @ w
    R = R - R.max(1, keepdims=True)
    logp = R - np.log(np.exp(R).sum(1, keepdims=True))
    P = np.exp(logp)
    nll = -logp[np.arange(len(y)), y].sum() + lam * w @ w
    grad = -(Z[np.arange(len(y)), y] - np.einsum("sc,scf->sf", P, Z)).sum(0) + 2 * lam * w
    return nll, grad


def fit_logit(Z, y, lam=1.0):
    res = optimize.minimize(neg_log_lik, np.zeros(Z.shape[-1]), args=(Z, y, lam), jac=True, method="L-BFGS-B")
    return res.x


def choice_probs(w, Z):
    R = Z @ w
    E = np.exp(R - R.max(1, keepdims=True))
    return E / E.sum(1, keepdims=True)


def evaluate(P, y):
    """Top-1/top-3 accuracy, mean rank of the true pick (1 = best) and log-likelihood gain over random, per decision."""
    p_true = P[np.arange(len(y)), y]
    rank = 1 + (P > p_true[:, None]).sum(1)
    return {"top1": (rank == 1).mean(), "top3": (rank <= 3).mean(), "mean_rank": rank.mean(),
            "ll_gain": np.mean(np.log(p_true + 1e-12) - np.log(1 / N_CAND))}


def blocked_folds(n, k=5):
    """Contiguous blocks of steps so that test decisions are never interleaved with training decisions."""
    return np.array_split(np.arange(n), k)

# %% [markdown]
# ### Three models of increasing flexibility
#
# 1. **Best single feature**: pick the candidate with the highest (or lowest) value of one feature. The feature and its sign are chosen on the training steps only.
# 2. **Sparse reward**: a conditional logit on at most 3 features, chosen by forward selection with inner cross-validation. This is the readable reward function.
# 3. **Full reward**: a conditional logit on all features with L2 regularisation (strength chosen by inner CV).
#
# All three are scored with **5-fold blocked cross-validation**: each block of 20 consecutive decisions is predicted by a
# model fitted only on the other 80. As a stricter check we also train on decisions 1–70 and test on 71–100.

# %%
LAMBDAS = [0.01, 0.1, 1.0, 10.0]
SPARSE_LAMBDA = 0.1
MAX_SPARSE = 3


def inner_cv_ll(Z, y, cols, lam, k=4):
    ll = 0.0
    for test in blocked_folds(len(y), k):
        train = np.setdiff1d(np.arange(len(y)), test)
        w = fit_logit(Z[train][..., cols], y[train], lam)
        ll += evaluate(choice_probs(w, Z[test][..., cols]), y[test])["ll_gain"] * len(test)
    return ll / len(y)


def fit_single(Z, y):
    return max(((f, s) for f in range(Z.shape[-1]) for s in (1, -1)),
               key=lambda fs: (np.argmax(fs[1] * Z[..., fs[0]], 1) == y).mean())


def fit_sparse(Z, y):
    chosen, best_ll = [], 0.0
    while len(chosen) < MAX_SPARSE:
        scores = {f: inner_cv_ll(Z, y, chosen + [f], SPARSE_LAMBDA) for f in range(Z.shape[-1]) if f not in chosen}
        f, ll = max(scores.items(), key=lambda kv: kv[1])
        if ll < best_ll + 0.01:
            break
        chosen, best_ll = chosen + [f], ll
    w = np.zeros(Z.shape[-1])
    if chosen:
        w[chosen] = fit_logit(Z[..., chosen], y, SPARSE_LAMBDA)
    return w


def fit_full(Z, y):
    lam = max(LAMBDAS, key=lambda l: inner_cv_ll(Z, y, list(range(Z.shape[-1])), l))
    return fit_logit(Z, y, lam)


def single_probs(fs, Z):
    f, s = fs
    return choice_probs(np.eye(Z.shape[-1])[f] * s * 50, Z)  # near-hard argmax rule


MODELS = {"single feature": (fit_single, single_probs), "sparse reward": (fit_sparse, choice_probs),
          "full reward": (fit_full, choice_probs)}


def cross_validate(Z, y, splits, models=MODELS):
    P = {m: np.full((len(y), N_CAND), np.nan) for m in models}
    for train, test in splits:
        for m, (fit, prob) in models.items():
            P[m][test] = prob(fit(Z[train], y[train]), Z[test])
    tested = ~np.isnan(P[next(iter(models))][:, 0])
    return {m: evaluate(P[m][tested], y[tested]) | {"P": P[m]} for m in models}


def cv_splits(n):
    return [(np.setdiff1d(np.arange(n), t), t) for t in blocked_folds(n)]


cv = {n: cross_validate(d["Z"], d["y"], cv_splits(100)) for n, d in data.items()}
chrono = {n: cross_validate(d["Z"], d["y"], [(np.arange(70), np.arange(70, 100))]) for n, d in data.items()}

# %% [markdown]
# ### A fourth model: a learned site map
#
# A quick check showed that agents keep returning to the same few small spots of the sample. The hand-crafted features
# describe *why* a spot is attractive only partly, so we also learn the spots directly: `site` is the log density of the
# agent's **training** picks (Gaussian kernel, 8 px) at each candidate's location. Held-out decisions never contribute to
# their own map. This model is less readable, so we use it as an upper reference: the gap between it and the reward models
# measures how much of the agent's taste the hand-crafted features miss.

# %%
SITE_BANDWIDTH = 8.0


def site_density(b, ref):
    """Log kernel density of the picks made at steps `ref`, evaluated at every candidate; a step's own pick is left out."""
    picks = b["xy"][ref, b["y"][ref]]
    K = np.exp(-((b["xy"][:, :, None] - picks[None, None]) ** 2).sum(-1) / (2 * SITE_BANDWIDTH ** 2))
    K[ref, :, np.arange(len(ref))] = 0
    return np.log(K.sum(-1) + 1e-3)


def site_models(name, splits):
    b, Z, y = data[name], data[name]["Z"], data[name]["y"]
    P = {"site map only": np.full((100, N_CAND), np.nan), "reward + site map": np.full((100, N_CAND), np.nan)}
    for train, test in splits:
        S = zscore_within_set(site_density(b, train)[..., None])
        for m, Zm in [("site map only", S), ("reward + site map", np.concatenate([Z, S], -1))]:
            P[m][test] = choice_probs(fit_full(Zm[train], y[train]), Zm[test])
    tested = ~np.isnan(P["site map only"][:, 0])
    return {m: evaluate(p[tested], y[tested]) | {"P": p} for m, p in P.items()}


for n in data:
    cv[n] |= site_models(n, cv_splits(100))
    chrono[n] |= site_models(n, [(np.arange(70), np.arange(70, 100))])
MODEL_NAMES = list(cv["gpt_0"])


def results_table(res):
    t = pd.DataFrame([{"trace": n, "model": m, **{k: v for k, v in r.items() if k != "P"}}
                      for n, rr in res.items() for m, r in rr.items()])
    t.loc[t["model"] == "single feature", "ll_gain"] = np.nan  # a hard rule has no meaningful likelihood
    return t


cv_table, chrono_table = results_table(cv), results_table(chrono)

# %% [markdown]
# ## 4. Prediction performance on held-out decisions
#
# `top1` is the headline metric (random = 5%). `top3` is whether the true pick is among the model's 3 favourites
# (random = 15%), `mean_rank` is the rank of the true pick (random = 10.5), and `ll_gain` is the log-likelihood gained per decision
# over random guessing, in nats (0 = no better than random).
# The 95% interval and p-value for top-1 come from a binomial test against 5%.

# %%
def with_stats(table, n_dec):
    t = table.copy()
    k = np.round(t["top1"] * n_dec).astype(int)
    ci = [stats.binomtest(int(x), n_dec).proportion_ci() for x in k]
    t["top1_95ci"] = [f"{c.low:.2f}–{c.high:.2f}" for c in ci]
    t["p_vs_random"] = [stats.binomtest(int(x), n_dec, 0.05, alternative="greater").pvalue for x in k]
    return t


headline = with_stats(cv_table, 100).set_index(["trace", "model"]).loc[list(data)]
headline

# %%
fig, ax = plt.subplots(figsize=(12, 4))
x = np.arange(len(data))
colors = {"single feature": "#c3cbd6", "sparse reward": "#7aa6e6", "full reward": "#3b7dd8",
          "site map only": "#e0b45c", "reward + site map": "#1b3a6b"}
bw = 0.8 / len(MODEL_NAMES)
for i, m in enumerate(MODEL_NAMES):
    vals = [cv[n][m]["top1"] for n in data]
    ax.bar(x + (i - (len(MODEL_NAMES) - 1) / 2) * bw, vals, bw, label=m, color=colors[m])
ax.axhline(0.05, color="#d64541", ls="--", lw=1.2, label="random (5%)")
ax.set_xticks(x, list(data))
ax.set_ylabel("top-1 accuracy (held-out)")
ax.set_ylim(0, 1.05)
ax.legend(ncol=6, frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.15), fontsize=8.5)
ax.axvspan(-0.5, 2.5, color="#f2c14e", alpha=0.12)
ax.text(1, 0.97, "GPT", ha="center", weight="bold")
ax.text(6, 0.97, "simulated agents", ha="center", weight="bold")
plt.tight_layout()
plt.show()

print("Train on decisions 1–70, test on 71–100 (30 decisions):")
with_stats(chrono_table, 30).pivot(index="trace", columns="model", values="top1").loc[list(data)]

# %% [markdown]
# ## 5. The discovered reward functions
#
# Weights are fitted on all 100 decisions of each trace. Features are z-scored within each candidate set, so every weight
# reads as *log-odds of being picked per within-set standard deviation of that feature*.

# %%
full_w = pd.DataFrame({n: fit_full(d["Z"], d["y"]) for n, d in data.items()}, index=FEATURES).T
sparse_w = pd.DataFrame({n: fit_sparse(d["Z"], d["y"]) for n, d in data.items()}, index=FEATURES).T


def reward_formula(w):
    terms = [f"{v:+.2f}·{f}" for f, v in sorted(w.items(), key=lambda kv: -abs(kv[1])) if abs(v) > 1e-9]
    return "R = " + (" ".join(terms) if terms else "0 (no reliable preference)")


for n in data:
    print(f"{n:6s} {reward_formula(sparse_w.loc[n])}")

# %%
fig, ax = plt.subplots(figsize=(12, 4.6))
lim = np.percentile(np.abs(full_w.values), 97)
im = ax.imshow(full_w.values, cmap="RdBu_r", vmin=-lim, vmax=lim, aspect="auto")
ax.set_xticks(range(len(FEATURES)), FEATURES, rotation=40, ha="right")
ax.set_yticks(range(len(data)), list(data))
for i in range(len(data)):
    for j in range(len(FEATURES)):
        v = full_w.values[i, j]
        ax.text(j, i, f"{v:.1f}", ha="center", va="center", fontsize=7.5,
                color="white" if abs(v) > 0.6 * lim else "black")
ax.axhline(2.5, color="black", lw=1.5)
for xline in np.cumsum([N_IMG, len(CONTEXT_FEATURES), len(HISTORY_FEATURES)]) - 0.5:
    ax.axvline(xline, color="grey", lw=0.8, ls=":")
fig.colorbar(im, ax=ax, label="weight (log-odds per within-set SD)")
ax.set_title("Full reward weights. Red = sought, blue = avoided")
plt.tight_layout()
plt.show()

# %% [markdown]
# ### Where does each GPT run like to go, and what do its favourite spots look like?
#
# Top: density of each run's 100 picks over the AFM image. Bottom: the run's 8 most revisited picks (highest site
# density), next to 8 random candidates it was offered, for contrast.

# %%
gy_grid, gx_grid = np.mgrid[0:H:2, 0:W:2]
fig = plt.figure(figsize=(15, 8.5))
outer = fig.add_gridspec(2, 3, height_ratios=[2.2, 1])
for j, n in enumerate(GPT):
    b = data[n]
    picks = b["xy"][np.arange(100), b["y"]]
    dens = np.exp(-((gx_grid[..., None] - picks[:, 0]) ** 2 + (gy_grid[..., None] - picks[:, 1]) ** 2)
                  / (2 * SITE_BANDWIDTH ** 2)).sum(-1)
    ax = fig.add_subplot(outer[0, j])
    ax.imshow(img, cmap="gray", extent=(0, W, H, 0))
    ax.imshow(np.ma.masked_less(dens, 0.3), cmap="magma", alpha=0.65, extent=(0, W, H, 0))
    ax.set_title(f"{n}: where its picks concentrate")
    ax.axis("off")

    revisit = np.exp(-((picks[:, None] - picks[None]) ** 2).sum(-1) / (2 * SITE_BANDWIDTH ** 2)).sum(1) - 1
    fav = np.argsort(-revisit)[:8]
    rand_steps = np.random.default_rng(j).integers(0, 100, 8)
    rand_cands = np.random.default_rng(j + 10).integers(0, N_CAND, 8)
    inner = outer[1, j].subgridspec(2, 8, hspace=0.25, wspace=0.05)
    for k in range(8):
        a1 = fig.add_subplot(inner[0, k])
        a1.imshow(traces[n][fav[k]]["selected_patch"], cmap="gray", vmin=0, vmax=1)
        a1.axis("off")
        a2 = fig.add_subplot(inner[1, k])
        a2.imshow(traces[n][rand_steps[k]]["patches"][rand_cands[k]], cmap="gray", vmin=0, vmax=1)
        a2.axis("off")
        if k == 0:
            a1.set_title("favourites →", fontsize=8, loc="left")
            a2.set_title("random offers →", fontsize=8, loc="left")
plt.tight_layout()
plt.show()

# %% [markdown]
# ## 6. Memory or fixed taste? A placebo test for the history features
#
# History features could matter for two different reasons:
#
# * **Memory**: the agent really conditions on its earlier picks (stays near them, or picks patches that look like them).
# * **Fixed taste**: the agent has a fixed preference for some kind of region. Its picks then cluster in that region anyway,
#   so "close to an earlier pick" becomes a proxy for "the kind of patch it likes", without any memory involved.
#   `sim_0` (always the brightest patch) is a built-in example: it has no memory, but bright areas cluster.
#
# The placebo: rebuild the same three history features from the agent's **next 10** picks instead of its **previous 10**.
# A fixed-taste agent is equally well described by both, because its future picks land in the same favoured regions.
# A memory-driven agent is described better by its past. We compare held-out log-likelihood of models without history
# features against the same models with past-based or future-based history features added.

# %%
WINDOW = 10
memory_rows = []
for n, b in base.items():
    variants = {"no history": assemble(b, np.zeros((100, N_CAND, 3))),
                "+ past 10 picks": assemble(b, history_features(b, "past", WINDOW)),
                "+ next 10 picks (placebo)": assemble(b, history_features(b, "future", WINDOW))}
    # Decisions with a full window on both sides, so past and future get equal information
    keep = np.arange(WINDOW, 100 - WINDOW)
    y_keep = b["y"][keep]
    log_p = {}
    for v, Z in variants.items():
        r = cross_validate(Z[keep], y_keep, cv_splits(len(keep)), {"full": MODELS["full reward"]})["full"]
        log_p[v] = np.log(r["P"][np.arange(len(keep)), y_keep])
        memory_rows.append({"trace": n, "features": v, "ll_gain": r["ll_gain"]})
    # Paired comparison over the same decisions: does remembering the past beat "remembering" the future?
    diff = log_p["+ past 10 picks"] - log_p["+ next 10 picks (placebo)"]
    memory_rows.append({"trace": n, "features": "past − placebo", "ll_gain": diff.mean()})
    memory_rows.append({"trace": n, "features": "p (past > placebo)",
                        "ll_gain": stats.ttest_1samp(diff, 0, alternative="greater").pvalue})
memory = pd.DataFrame(memory_rows)
memory_ll = memory.pivot(index="trace", columns="features", values="ll_gain").loc[list(data)]
memory_ll[["no history", "+ past 10 picks", "+ next 10 picks (placebo)", "past − placebo", "p (past > placebo)"]]

# %%
fig, ax = plt.subplots(figsize=(11, 3.6))
cols = ["no history", "+ past 10 picks", "+ next 10 picks (placebo)"]
palette = ["#9aa7b8", "#2e8b57", "#d9a441"]
for i, (c, col) in enumerate(zip(cols, palette)):
    ax.bar(x + (i - 1) * 0.27, memory_ll[c], 0.27, label=c, color=col)
ax.axhline(0, color="black", lw=0.8)
ax.set_xticks(x, list(data))
ax.set_ylabel("held-out log-lik gain\nper decision (nats)")
ax.legend(ncol=3, frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.15))
plt.tight_layout()
plt.show()

# %% [markdown]
# ## 7. GPT: one agent or three?
#
# `gpt_0` and `gpt_1` were shown **exactly the same 100 candidate sets**. If they were two random draws from one shared
# choice distribution $p$, they would agree with probability $\sum_c p_c^2 \ge 1/20$ at every step, i.e. at least 5% of the
# time **however noisy GPT is**. Observing far less than 5% means the runs follow *different* preferences.
#
# We also test transfer: a reward learned from one trace is applied to every other trace.

# %%
k_agree = int((choices["gpt_0"] == choices["gpt_1"]).sum())
print(f"gpt_0 vs gpt_1 agreement on identical candidate sets: {k_agree}/100")
print(f"P(≤{k_agree} agreements | a shared distribution, best case 5%) = {stats.binom.cdf(k_agree, 100, 0.05):.3f}")

transfer = pd.DataFrame({src: {dst: evaluate(choice_probs(full_w.loc[src].values, data[dst]["Z"]), data[dst]["y"])["top1"]
                               for dst in data} for src in data}).T
fig, ax = plt.subplots(figsize=(6.8, 5.6))
im = ax.imshow(transfer.values, cmap="viridis", vmin=0, vmax=1)
ax.set_xticks(range(len(data)), list(data), rotation=45, ha="right")
ax.set_yticks(range(len(data)), list(data))
ax.set_xlabel("evaluated on")
ax.set_ylabel("reward learned from")
for i in range(len(data)):
    for j in range(len(data)):
        ax.text(j, i, f"{transfer.values[i, j]:.2f}", ha="center", va="center", fontsize=7,
                color="black" if transfer.values[i, j] > 0.55 else "white")
fig.colorbar(im, ax=ax, label="top-1 accuracy")
ax.set_title("Transfer of learned rewards between traces\n(diagonal = in-sample)")
plt.tight_layout()
plt.show()

# %% [markdown]
# ### Leave-one-run-out: a single shared GPT reward
#
# Fit one reward on two GPT runs and predict the third. If GPT had one stable objective, this would approach the
# per-run cross-validated accuracy.

# %%
loro = []
for held in GPT:
    train = [g for g in GPT if g != held]
    w = fit_full(np.concatenate([data[g]["Z"] for g in train]), np.concatenate([data[g]["y"] for g in train]))
    r = evaluate(choice_probs(w, data[held]["Z"]), data[held]["y"])
    loro.append({"held-out run": held, "shared reward top1": r["top1"], "shared reward ll_gain": r["ll_gain"],
                 "own-run CV top1": cv[held]["full reward"]["top1"], "own-run CV ll_gain": cv[held]["full reward"]["ll_gain"]})
pd.DataFrame(loro).set_index("held-out run")

# %% [markdown]
# The part GPT's runs share, as a sparse reward fitted on all three runs pooled:

# %%
pooled_w = pd.Series(fit_sparse(np.concatenate([data[g]["Z"] for g in GPT]), np.concatenate([data[g]["y"] for g in GPT])),
                     index=FEATURES)
print("GPT consensus:", reward_formula(pooled_w))

# %% [markdown]
# ### Does GPT become more predictable as its history grows?
#
# If GPT anchors on its own earlier picks, the history features carry more information later in a run.

# %%
halves = []
for n in data:
    P = cv[n]["full reward"]["P"]
    for label, sl in [("decisions 1–50", slice(0, 50)), ("decisions 51–100", slice(50, 100))]:
        halves.append({"trace": n, "half": label, **evaluate(P[sl], data[n]["y"][sl])})
pd.DataFrame(halves).pivot(index="trace", columns="half", values=["top1", "ll_gain"]).loc[list(data)]

# %% [markdown]
# ## 8. Presentation-order bias
#
# LLMs often favour items by their position in a list. We test whether GPT's picks are uniform across slots 0–19.

# %%
for n in data:
    print(f"{n:6s} slot-uniformity χ² p = {stats.chisquare(np.bincount(data[n]['y'], minlength=N_CAND)).pvalue:.3f}")

fig, axes = plt.subplots(1, 2, figsize=(12, 3.2), sharey=True)
for ax, group, label in [(axes[0], GPT, "GPT runs pooled"), (axes[1], SIM, "simulated agents pooled")]:
    counts = np.bincount(np.concatenate([data[n]["y"] for n in group]), minlength=N_CAND)
    chi = stats.chisquare(counts)
    ax.bar(range(N_CAND), counts, color="#3b7dd8")
    ax.axhline(counts.mean(), color="#d64541", ls="--", lw=1)
    ax.set_title(f"{label}: χ² p = {chi.pvalue:.2f}")
    ax.set_xlabel("slot in candidate list")
axes[0].set_ylabel("times picked")
plt.tight_layout()
plt.show()

# %% [markdown]
# ## 9. Actual vs predicted decisions
#
# Held-out probabilities from the cross-validated full reward. Green = actual pick, red = predicted pick,
# blue = both. The bar under each patch is the model's probability for that candidate.

# %%
def plot_decision(name, step, model="full reward"):
    P = cv[name][model]["P"][step]
    actual, pred = data[name]["y"][step], int(np.argmax(P))
    patches = traces[name][step]["patches"]
    fig, axes = plt.subplots(2, 10, figsize=(15, 3.6))
    for c, ax in enumerate(axes.flat):
        ax.imshow(patches[c], cmap="gray", vmin=0, vmax=1)
        color = "#2d6cdf" if c == actual == pred else "#2e8b57" if c == actual else "#d64541" if c == pred else None
        if color:
            for sp in ax.spines.values():
                sp.set_visible(True)
                sp.set_edgecolor(color)
                sp.set_linewidth(4)
        ax.set_title(f"#{c}  p={P[c]:.2f}", fontsize=8, color=color or "black", weight="bold" if color else None)
        ax.set_xticks([])
        ax.set_yticks([])
    verdict = "correct" if actual == pred else f"missed (true pick ranked {1 + (P > P[actual]).sum()})"
    fig.suptitle(f"{name}, decision {step + 1}: {verdict}", weight="bold")
    plt.tight_layout()
    plt.show()


rng = np.random.default_rng(0)
for name in ["gpt_0", "gpt_1", "gpt_2", "sim_2"]:
    plot_decision(name, int(rng.integers(10, 100)))

# %%
fig, axes = plt.subplots(1, 3, figsize=(15, 5))
for ax, n in zip(axes, GPT):
    P = cv[n]["full reward"]["P"]
    y = data[n]["y"]
    picks = data[n]["xy"][np.arange(100), y]
    hit = np.argmax(P, 1) == y
    ax.imshow(img, cmap="gray")
    ax.plot(picks[:, 0], picks[:, 1], color="#f2c14e", lw=0.7, alpha=0.7)
    ax.scatter(*picks[~hit].T, s=28, color="#d64541", edgecolors="black", lw=0.4, label="missed")
    ax.scatter(*picks[hit].T, s=40, color="#2e8b57", edgecolors="black", lw=0.4, label="predicted")
    ax.set_title(f"{n}: {hit.mean():.0%} of picks predicted (held-out)")
    ax.axis("off")
axes[0].legend(loc="lower left", fontsize=8)
plt.tight_layout()
plt.show()

# %%
fig, ax = plt.subplots(figsize=(11, 3.2))
for n, col in zip(GPT, ["#3b7dd8", "#2e8b57", "#d9a441"]):
    P = cv[n]["full reward"]["P"]
    y = data[n]["y"]
    rank = 1 + (P > P[np.arange(100), y][:, None]).sum(1)
    ax.plot(np.arange(1, 101), pd.Series(rank).rolling(10, min_periods=1).mean(), color=col, label=n)
ax.axhline(10.5, color="#d64541", ls="--", lw=1, label="random")
ax.set_xlabel("decision")
ax.set_ylabel("rank of true pick\n(10-step rolling mean)")
ax.invert_yaxis()
ax.legend(ncol=4, frameon=False)
plt.tight_layout()
plt.show()

# %% [markdown]
# ## 10. Summary and interpretation

# %%
summary = pd.DataFrame({
    n: {"reward top-1": cv[n]["full reward"]["top1"], "reward + site top-1": cv[n]["reward + site map"]["top1"],
        "reward + site top-3": cv[n]["reward + site map"]["top3"], "× random": cv[n]["reward + site map"]["top1"] / 0.05,
        "readable reward (sparse)": reward_formula(sparse_w.loc[n])}
    for n in data}).T
summary

# %% [markdown]
# ### The discovered objective
#
# > **GPT does not have one objective. Each run behaves like an agent with its own fixed visual taste, stable within the
# > run and different between runs, and it keeps returning to a handful of favourite spots on the sample.**
# > We quantified this with a conditional-logit reward over 23 interpretable features, plus a learned site map, and
# > predicted **25–49% of held-out GPT decisions** (5–10× random; the true pick is in the model's top 3 for 54–86%).
# > The evidence: binomial tests, a chronological split, a past-vs-future placebo test, cross-run transfer and run agreement.
#
# | run | what it seeks (sparse reward + full weights) | its favourite spots (section 5) |
# |---|---|---|
# | `gpt_0` | patches with fine texture and domain walls but few large sharp steps (−`edge_frac`, −`std`, +`entropy`, +`lap_var`), near its usual spots | **Y-shaped junctions of dark domain walls** |
# | `gpt_1` | **bright, smooth, featureless** patches (+`mean`, −`edge_frac`, −`min`) | uniform mid-grey areas |
# | `gpt_2` | **uniform, low-contrast, low-entropy** patches with only fine stripe texture (−`std`, −`entropy`, +`edge_frac`) | the uniform dark domain along the bottom of the image |
#
# What the three runs share (the pooled reward) is mostly *where* they go, not *what* they like: concentration on a few
# revisited sites, with a mild preference for fine high-frequency texture.
#
# ### Evidence
#
# 1. **Far above chance.** Every GPT run is predicted well above 5% under 5-fold blocked cross-validation (binomial p < 1e-8),
#    and also on the last 30 decisions with the model trained only on the first 70.
# 2. **The runs really are different agents.** `gpt_0` and `gpt_1` saw identical candidate sets and agreed on 1 of 100 picks.
#    Two draws from any shared choice distribution agree at least 5% of the time, so 1/100 (p = 0.037) rules out one
#    stable GPT objective. Consistently, a reward learned on two runs transfers poorly to the third (11–36% versus 25–45% within a run).
# 3. **Taste, not memory.** History features ("near / similar to earlier picks") help prediction, but in the placebo test,
#    features built from the agent's *next* 10 picks work just as well as those from its *previous* 10 (no trace shows
#    past > placebo at p < 0.05). The agents are not reacting to their own history. They have a fixed preference whose
#    picks cluster in space. The memory-free `sim_0` (brightest patch) shows exactly the same pattern, which confirms the
#    test reads it correctly.
# 4. **Readable rewards for the simulated agents.** On agents built from a known kind of rule, the same pipeline finds
#    clean objectives, so a GPT result is not an artefact of the method:
#    `sim_0` = brightest patch (99%), `sim_1` = darkest patch (99%), `sim_2` = flattest patch (lowest contrast/gradient, 93%),
#    `sim_4` = smooth Phase2 signal, bright surroundings and sharp edges (≈60%), `sim_5` = domain walls inside a few favoured
#    regions (≈55%). `sim_3` and `sim_6` are only partly decoded (≈30% and ≈50%): a high-contrast, two-phase preference
#    and a textured, bright, low-entropy preference, probably mixed with noise. Pairs that agree often in the raw choices
#    (`sim_1`/`sim_2` 41%, `sim_0`/`sim_4` 33%) share reward terms (darkness/flatness, brightness).
#
# ### Limitations
#
# * **Small samples.** 100 decisions per run gives 95% intervals of about ±9 points on top-1; the chronological split uses only 30.
# * **Hand-crafted features miss part of GPT's taste.** For `gpt_0` the site map alone (42%) beats the feature-based reward (29%).
#   GPT recognises a motif, the wall junction, that the features capture only roughly (`wall_junctions` alone gets 25%).
# * **The prompt is unknown.** If GPT saw only the patch, any weight on context, other channels or history must be a proxy
#   for patch appearance. That is consistent with the placebo result.
# * **List-order effects.** `gpt_1` never picked slots 4, 7 or 8 (uniformity p = 0.005, borderline after correcting for 10
#   traces), but the `slot` weight in its reward is small.
# * **Deterministic agents.** For single-rule agents (`sim_0`/`sim_1`), the regularised full logit (82–85%) is worse than the
#   exact single-feature rule (99%), because L2 spreads weight over correlated features. There, the sparse or single rule
#   is the right description.
# * **A new GPT run needs a warm start.** Taste is set per run, so predicting a fresh run well requires some of its decisions first.
