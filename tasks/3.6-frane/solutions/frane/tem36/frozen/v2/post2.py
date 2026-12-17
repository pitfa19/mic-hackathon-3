"""Version 1 on a finer output grid (P) and version 2 (Prior2), which lets the images move the main diameter away from 0.85 x catalyst."""
import math, pathlib, sys, types
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT))
src = (ROOT / "posterior.py").read_text()
for a, b, n in (("(np.arange(200) + .5) / 200", "(np.arange(1000) + .5) / 1000", 1), ("np.empty((len(C), 200))", "np.empty((len(C), 1000))", 1), ("np.arange(200)]", "np.arange(1000)]", 2)):
    assert src.count(a) == n, a; src = src.replace(a, b)          # the frozen file itself is not touched
P = types.ModuleType("posterior_fine"); P.__file__ = str(ROOT / "posterior.py"); exec(compile(src, "posterior_fine", "exec"), P.__dict__)
Q1000 = P.Q200
SIG, PT = .10, .8                                                  # chosen on the development recipes, see PLAN2.md


class Prior1(P.Prior):
    """Version 1. `off` makes the rule's constant wrong on purpose (stress test only)."""
    def __init__(self, others, log, off=1.):
        self.off = off; super().__init__(others, log)
    def draw(self, b, box, n):
        m0 = self.m0; self.m0 = m0 * self.off; r = super().draw(b, box, n); self.m0 = m0; return r
    def rule(self, log):
        return P.quant([(a, b * self.off, c) for a, b, c in P.estimator.groups(log, self.c)])


class Prior2(Prior1):
    """Branches 0-2: rule holds, as version 1. Branches 3-5: the same three shapes with the main diameter free."""
    def __init__(self, others, log, off=1., sig=None, pt=None):
        self.sig, self.pt = SIG if sig is None else sig, PT if pt is None else pt; super().__init__(others, log, off)
        R = 2.5 * self.sig; n = [len(C) for C, _ in self.S]
        self.box = [np.vstack([b, (0, 0)]) for b in self.box]; self.box += [np.vstack([b[:3], (-R, R)]) for b in self.box]
        self.S = [(C, np.column_stack([t, np.zeros(len(t))])) for C, t in self.S]; w = [self.draw(b, self.box[b], k) for b, k in zip((3, 4, 5), n)]
        self.S += w; self.Q += [P.quant_many(C) for C, _ in w]; self.pb = np.concatenate([self.pb * self.pt, self.pb * (1 - self.pt)]); self.pb = np.maximum(self.pb, 1e-12)
    def draw(self, b, box, n):
        if box.shape[0] == 3: return super().draw(b, box, n)
        C, th = super().draw(b % 3, box[:3], n); u = box[3, 0] + self.rng.random(n) * (box[3, 1] - box[3, 0])
        if b < 3: return C, np.column_stack([th, np.zeros(n)])
        m = C[:, 0, 1] * np.exp(u); C = C.copy(); f_ = np.where(m < self.c["cut"], self.c["dw_feed"] * self.feed, 0.); thin = m < self.c["cut"]; pick = lambda g: self.rng.choice(self.po[g], n)
        def mode(k, m, w):
            t = m < self.c["cut"]; f = np.where(t, self.c["dw_feed"] * self.feed, 0.)
            C[:, k] = np.stack([w * (1 - f), m, th[:, 0], np.where(t, pick(1), pick(3))], 1); C[:, k + 1] = np.stack([w * f, self.c["dw_ratio"] * m, th[:, 0], pick(2)], 1)
        mode(0, m, 1 - th[:, 1])
        if b > 3: mode(2, m * np.exp(th[:, 2]), th[:, 1])
        return C, np.column_stack([th, u])
    def lp(self, b, th):                                           # prior of the shift, relative to an even spread over its box
        if b < 3: return np.zeros(len(th))
        z = th[:, 3] / self.sig; return -.5 * z * z - math.log(self.sig * 2.5066 * .98758) + math.log(5 * self.sig)
    def estimate(self, D=(), n2=3000):
        L = [self.loglik(C, D) + self.lp(b, th) for b, (C, th) in enumerate(self.S)]; W = [l + math.log(p / len(l)) for l, p in zip(L, self.pb)]; Q = list(self.Q); U = [t[:, 3] for _, t in self.S]
        if len(D) > 4:
            top = max(w.max() for w in W); mass = [np.exp(w - top).sum() for w in W]; W2, Q2, U2 = [], [], []
            for b in range(6):
                if mass[b] < 1e-3 * sum(mass): continue
                (C, th), l, wid = self.S[b], L[b], self.box[b][:, 1] - self.box[b][:, 0]
                for _ in range(3 if b > 2 else 2):
                    w = np.exp(l - l.max()); w /= w.sum(); mu = w @ th; sd = np.maximum(np.sqrt(w @ (th - mu) ** 2), .015 * wid)
                    box = np.stack([np.maximum(self.box[b][:, 0], mu - 4 * sd), np.minimum(self.box[b][:, 1], mu + 4 * sd)], 1); C, th = self.draw(b, box, n2); l = self.loglik(C, D) + self.lp(b, th)
                g = wid > 0; W2.append(l + math.log(self.pb[b] * np.prod((box[g, 1] - box[g, 0]) / wid[g]) / n2)); Q2.append(P.quant_many(C)); U2.append(th[:, 3])
            W, Q, U = W2, Q2, U2
        W, Q, U = np.concatenate(W), np.concatenate(Q), np.concatenate(U); w = np.exp(W - W.max()); w /= w.sum()
        o = np.argsort(Q, 0); cw = np.cumsum(w[o], 0); q = Q[o[(cw >= .5).argmax(0), np.arange(1000)], np.arange(1000)]
        self.ess = 1 / (w ** 2).sum(); self.shift = float(w @ U)
        return q, float((w[:, None] * np.abs(Q - q)).sum(0).mean())
