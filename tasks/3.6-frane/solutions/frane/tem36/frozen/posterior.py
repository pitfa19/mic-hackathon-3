"""Steps 5-6: from the reactor log and the measured tubes to the diameter distribution. Standard Bayesian weighting of candidate mixtures.

Candidate = [(tube share, median, sigma, mean tubes per object)]. All habits (0.85 rule, spreads, how often and how far a second group
sits, bundle sizes) are learned from the OTHER 32 recipes. Objects are what the survey sees: a bundle is one object, so a group's share
of objects is its tube share divided by its tubes per object."""
import math
import numpy as np
from scipy.stats import norm
import estimator

Q200 = (np.arange(200) + .5) / 200
X = np.exp(np.linspace(np.log(.1), np.log(150), 1200))


def quant(cs, q=Q200):
    cs = np.asarray(cs, float); cs = cs[cs[:, 0] > 0]
    F = (cs[:, 0, None] * norm.cdf(np.log(X / cs[:, 1, None]) / cs[:, 2, None])).sum(0) / cs[:, 0].sum()
    return np.maximum(np.interp(q, F, X), .4)


def second(r):
    """(log ratio, share) of the hidden second group of a training recipe, or None."""
    g = r["groups"]; nm = 2 if r["walls"][0] == [1, 1] else 1
    return (math.log(g[nm][1] / g[0][1]), sum(x[0] for x in g[nm:]) / sum(x[0] for x in g)) if len(g) > nm else None


def per_object(r):
    return [1 - b[0] + b[0] * max(1., b[1]) for b in r["bundle"]]


def load():
    import tomllib
    R = estimator.load_training()
    for r in R:
        K = [k for c in tomllib.loads((estimator.TRAIN / f"{r['name']}.toml").read_text())["cnt"] for k in c["kind"]]
        r["bundle"] = [k["bundle"] for k in K]; r["T"] = quant(r["groups"])
    return R


def quant_many(C):
    from scipy.special import ndtr
    lx = np.log(X); out = np.empty((len(C), 200))
    for k in range(0, len(C), 1000):
        c = C[k:k + 1000]; F = (c[:, :, 0, None] * ndtr((lx - np.log(c[:, :, 1, None])) / c[:, :, 2, None])).sum(1) / c[:, :, 0].sum(1)[:, None]
        for i, f in enumerate(F): out[k + i] = np.interp(Q200, f, X)
    return np.maximum(out, .4)


class Prior:
    """Candidates are drawn evenly over the learned ranges; after a first look they are redrawn inside the part that fits."""
    def __init__(self, others, log, n=12000, seed=0):
        self.rng = np.random.default_rng(seed); self.c = c = estimator.fit(others); self.m0 = c["k"] * log["catalyst_nm"]; self.feed = log["feed"]
        s = np.array([r["groups"][0][2] for r in others]); se = [x for x in map(second, others) if x]
        L = np.array([abs(x[0]) for x in se]); W = np.array([x[1] for x in se])
        self.po = {1: [], 2: [], 3: []}                       # tubes per object: single-walled, double-walled, other groups
        for r in others:
            for w, p in zip(r["walls"], per_object(r)): self.po[1 if w == [1, 1] else 2 if w == [2, 2] else 3].append(p)
        lo_s, hi_s = s.min() * .95, s.max() * 1.05; w_ = (max(W.min() * .7, .03), min(W.max() * 1.2, .6)); r_ = (L.min() * .85, L.max() * 1.15); ps = len(se) / len(others)
        # branches: no second group, second group larger, second group smaller; box = spread, share, log ratio
        self.box = [np.array([(lo_s, hi_s), (0, 0), (0, 0)]), np.array([(lo_s, hi_s), w_, r_]), np.array([(lo_s, hi_s), w_, (-r_[1], -r_[0])])]
        self.pb = np.array([1 - ps, ps / 2, ps / 2]); nb = np.round(self.pb * n).astype(int)
        self.S = [self.draw(b, self.box[b], k) for b, k in enumerate(nb)]; self.Q = [quant_many(C) for C, _ in self.S]

    def draw(self, b, box, n):
        th = box[:, 0] + self.rng.random((n, 3)) * (box[:, 1] - box[:, 0]); m = self.m0 * np.exp(self.rng.normal(0, .004, n)); C = np.zeros((n, 4, 4)); C[:, :, 1:] = (1., .2, 1.)
        def mode(k, m, w):
            thin = m < self.c["cut"]; f = np.where(thin, self.c["dw_feed"] * self.feed, 0.); pick = lambda g: self.rng.choice(self.po[g], n)
            C[:, k] = np.stack([w * (1 - f), m, th[:, 0], np.where(thin, pick(1), pick(3))], 1)
            C[:, k + 1] = np.stack([w * f, self.c["dw_ratio"] * m, th[:, 0], pick(2)], 1)
        mode(0, m, 1 - th[:, 1])
        if b: mode(2, m * np.exp(th[:, 2]), th[:, 1])
        return C, th

    @staticmethod
    def loglik(C, D, eps=.03):
        """Log likelihood of all measured objects under each candidate. D rows: diameter, tubes in it (1 = lone), measurement error."""
        ow = C[:, :, 0] / C[:, :, 3]; ow = ow / ow.sum(1, keepdims=True); s = np.zeros(len(C)); lm = np.log(C[:, :, 1])
        for x, k, e in D:
            sp = np.hypot(C[:, :, 2] / math.sqrt(k), max(e, .03) / x)       # mean of k tubes varies less than one tube
            p = (ow * np.exp(-.5 * ((math.log(x) - lm) / sp) ** 2) / sp).sum(1) / 2.5066
            s += np.log((1 - eps) * p + eps * .3)                           # a few measurements may be plain wrong
        return s

    def estimate(self, D=(), n2=3000):
        """(quantiles, own expected error). D = measured objects."""
        ll = [self.loglik(C, D) for C, _ in self.S]; n1 = [len(C) for C, _ in self.S]; W = [l + math.log(p / k) for l, p, k in zip(ll, self.pb, n1)]; Q = list(self.Q)
        if len(D) > 4:
            top = max(w.max() for w in W); mass = [np.exp(w - top).sum() for w in W]; W2, Q2 = [], []
            for b in range(3):
                if mass[b] < 1e-3 * sum(mass): continue
                box, f = self.box[b], 1.
                for _ in range(2):                       # close in twice
                    C, th = self.S[b] if box is self.box[b] else (C, th); l = self.loglik(C, D); w = np.exp(l - l.max()); w /= w.sum()
                    mu = w @ th; sd = np.sqrt(w @ (th - mu) ** 2); wid = self.box[b][:, 1] - self.box[b][:, 0]; sd = np.maximum(sd, .015 * wid)
                    nb = np.stack([np.maximum(self.box[b][:, 0], mu - 4 * sd), np.minimum(self.box[b][:, 1], mu + 4 * sd)], 1); box = nb
                    C, th = self.draw(b, box, n2)
                g = wid > 0; f = np.prod((box[g, 1] - box[g, 0]) / wid[g])
                W2.append(self.loglik(C, D) + math.log(self.pb[b] * f / n2)); Q2.append(quant_many(C))
            W, Q = W2, Q2
        W, Q = np.concatenate(W), np.concatenate(Q); w = np.exp(W - W.max()); w /= w.sum()
        o = np.argsort(Q, 0); cw = np.cumsum(w[o], 0); q = Q[o[(cw >= .5).argmax(0), np.arange(200)], np.arange(200)]
        self.ess = 1 / (w ** 2).sum()
        return q, float((w[:, None] * np.abs(Q - q)).sum(0).mean())

    def rule(self, log):
        return quant([(a, b, c) for a, b, c in estimator.groups(log, self.c)])


def w1(a, b):
    return float(np.abs(a - b).mean())


def meas_sd(f):
    """Honest measurement error (nm), from development tubes: the fit's own bars are too small."""
    if f["kind"] == "bundle": return max(f["sd"], .2)
    if f["chi"] > 3.5 and f["d"] < 7: return .5                # probably an uneven bundle read as one tube
    return max(f["sd"], .15 if f["z"] < 15 else .05)


def dedupe(F, lines):
    """Drop second measurements of the same tube: same stop, same width and walls, and the two lines touch or continue each other."""
    keep = []
    for f in F:
        p = np.array(lines[f["stop"]][f["line"]]["xy"]); same = False
        for g in keep:
            if g["stop"] != f["stop"] or g["kind"] != f["kind"] or abs(g["d"] - f["d"]) > max(.08, .012 * f["d"]) * (3 if f["kind"] == "bundle" else 1) or (f["kind"] == "lone" and abs(g["walls"] - f["walls"]) > 1): continue
            q = np.array(lines[g["stop"]][g["line"]]["xy"]); d = np.sqrt(((p[:, None] - q[None]) ** 2).sum(-1))
            if d.min() < 80: same = True; break
            i, j = np.unravel_index(d.argmin(), d.shape)        # nearest ends: is one the continuation of the other?
            a = p[i] - p[min(max(i + (5 if i < len(p) / 2 else -5), 0), len(p) - 1)]; v = q[j] - p[i]
            if d.min() < 600 and np.hypot(*a) > 0 and a @ v > math.cos(.35) * np.hypot(*a) * np.hypot(*v): same = True; break
        if not same: keep.append(f)
    return keep


def load_run(root):
    """Accepted, de-duplicated measurements per specimen."""
    import json, pathlib
    out = {}
    for p in pathlib.Path(root).glob("train-*.fits.json"):
        J = json.loads((p.parent / p.name.replace(".fits", "")).read_text()); L = {r["stop"]: r["lines"] for r in J["log"] if r["kind"] == "survey"}
        out[p.name.split("-")[1].split(".")[0]] = dedupe([f for f in json.loads(p.read_text()) if f["kind"] != "reject"], L)
    return out


def rows(F): return [(f["d"], f["n"], meas_sd(f)) for f in F]
