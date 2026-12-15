"""1.3 Decision forensics, swarm solver P6 (laptop).
Choice models (conditional logit, Bayesian IRL with Laplace posterior, sparse Bradley-Terry, gradient-boosted ranker)
on hand / spatial / history / position features and on frozen vision encoders (PRH question).
Run from repo root:
  OMP_NUM_THREADS=4 llm-ml/.venv/bin/python llm-ml/t13_swarm_data.py        # once: caches + embeddings
  OMP_NUM_THREADS=4 llm-ml/.venv/bin/python llm-ml/t13_swarm_forensics.py [--log]
"""
import os, sys, json, time, argparse, numpy as np
from scipy.optimize import minimize
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t13_swarm_data as SD

ap = argparse.ArgumentParser(); ap.add_argument('--log', action='store_true'); ap.add_argument('--boot', type=int, default=2000)
args = ap.parse_args()
T0 = time.time(); D = SD.build(); KEYS = sorted(k[:-2] for k in D if k.endswith('/P'))
GPT = [k for k in KEYS if k.startswith('gpt')]; SIM = [k for k in KEYS if k.startswith('sim')]
F = {k: SD.features(D, k) for k in KEYS}; Y = {k: D[k + '/y'] for k in KEYS}
OUT = {}

# ---------------- choice models ----------------
def softmax(z):
    z = z - z.max(1, keepdims=True); e = np.exp(z); return e / e.sum(1, keepdims=True)

def clogit_nll(w, X, y, prec):
    z = X @ w; p = softmax(z); n = np.arange(len(y))
    nll = -np.log(p[n, y] + 1e-300).sum(); g = -(X[n, y] - (p[..., None] * X).sum(1)).sum(0)
    return nll + 0.5 * prec * w @ w, g + prec * w

def fit_map(X, y, prec):
    return minimize(clogit_nll, np.zeros(X.shape[2]), args=(X, y, prec), jac=True, method='L-BFGS-B').x

def hessian(w, X, prec):
    p = softmax(X @ w); m = (p[..., None] * X).sum(1)
    H = np.einsum('tj,tja,tjb->ab', p, X, X) - m.T @ m
    return H + prec * np.eye(X.shape[2])

class Std:
    def fit(self, X): self.mu = X.reshape(-1, X.shape[2]).mean(0); self.sd = X.reshape(-1, X.shape[2]).std(0) + 1e-9; return self
    def __call__(self, X): return (X - self.mu) / self.sd

class CLogit:            # the baseline model: L2 = 1.0 on standardised features (t13_baseline.fit_clogit uses l2*w.w)
    name = 'clogit'
    def __init__(self, l2=1.0): self.l2 = l2
    def fit(self, X, y): self.s = Std().fit(X); self.w = fit_map(self.s(X), y, 2 * self.l2); return self
    def proba(self, X): return softmax(self.s(X) @ self.w)

class BayesIRL:          # Boltzmann-rational chooser, Gaussian prior on reward weights, prior scale by Laplace evidence,
    name = 'bayes_irl'   # posterior predictive by Monte Carlo over the Laplace posterior
    def __init__(self, grid=(0.05, 0.1, 0.2, 0.5, 1, 2, 5), ns=300, seed=0): self.grid, self.ns, self.seed = grid, ns, seed
    def fit(self, X, y):
        self.s = Std().fit(X); Xs = self.s(X); d = X.shape[2]; best = None
        for sg in self.grid:
            prec = 1 / sg ** 2; w = fit_map(Xs, y, prec); H = hessian(w, Xs, prec)
            nll, _ = clogit_nll(w, Xs, y, prec)
            ev = -nll - 0.5 * d * np.log(sg ** 2) - 0.5 * np.linalg.slogdet(H)[1]
            if best is None or ev > best[0]: best = (ev, sg, w, H)
        self.ev, self.sigma, self.w, H = best; self.cov = np.linalg.inv(H)
        self.W = np.random.default_rng(self.seed).multivariate_normal(self.w, self.cov, self.ns); return self
    def proba(self, X):
        Z = np.einsum('tjd,sd->stj', self.s(X), self.W); return np.mean([softmax(z) for z in Z], 0)

class SparseBT:          # Bradley-Terry on (chosen - other) differences with L1, C picked by inner grouped CV
    name = 'sparse_bt'
    def __init__(self, Cs=(0.01, 0.03, 0.1, 0.3, 1.0)): self.Cs = Cs
    def _fit(self, Xs, y, C):
        from sklearn.linear_model import LogisticRegression
        n = np.arange(len(y)); diff = (Xs[n, y][:, None] - Xs)
        mask = np.ones(Xs.shape[:2], bool); mask[n, y] = False; Dd = diff[mask]
        Z = np.r_[Dd, -Dd]; lab = np.r_[np.ones(len(Dd)), np.zeros(len(Dd))]
        return LogisticRegression(penalty='l1', C=C, solver='liblinear', fit_intercept=False, max_iter=2000).fit(Z, lab).coef_[0]
    def fit(self, X, y):
        self.s = Std().fit(X); Xs = self.s(X); folds = np.array_split(np.arange(len(y)), 4); sc = []
        for C in self.Cs:
            ll = 0
            for f in folds:
                tr = np.setdiff1d(np.arange(len(y)), f); w = self._fit(Xs[tr], y[tr], C)
                ll += np.log(softmax(Xs[f] @ w)[np.arange(len(f)), y[f]] + 1e-12).sum()
            sc.append(ll)
        self.C = self.Cs[int(np.argmax(sc))]; self.w = self._fit(Xs, y, self.C); return self
    def proba(self, X): return softmax(self.s(X) @ self.w)

class GBRank:            # nonlinear utility: gradient-boosted trees on raw + within-choice-set z-scores and ranks
    name = 'gb_rank'
    @staticmethod
    def rel(X):
        z = (X - X.mean(1, keepdims=True)) / (X.std(1, keepdims=True) + 1e-9)
        r = X.argsort(1).argsort(1) / (X.shape[1] - 1); return np.concatenate([X, z, r], 2)
    def fit(self, X, y):
        from sklearn.ensemble import HistGradientBoostingClassifier
        R = self.rel(X); lab = np.zeros(X.shape[:2]); lab[np.arange(len(y)), y] = 1
        self.m = HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05, max_iter=150, min_samples_leaf=20,
                                                l2_regularization=1.0, random_state=0).fit(R.reshape(-1, R.shape[2]), lab.ravel())
        return self
    def proba(self, X):
        R = self.rel(X); p = self.m.predict_proba(R.reshape(-1, R.shape[2]))[:, 1].reshape(X.shape[:2]) + 1e-6
        return p / p.sum(1, keepdims=True)

# ---------------- splits and scoring ----------------
def folds_random(n, k=5, seed=0):        # identical to t13_baseline.cv
    idx = np.random.default_rng(seed).permutation(n); return np.array_split(idx, k)

def folds_block(n, k=5):                 # grouped: contiguous blocks of steps (no temporal-neighbour leakage)
    return np.array_split(np.arange(n), k)

def run_cv(Xfun, y, folds, make):
    """Xfun(tr, te) -> (Xtr, Xte). Returns per-decision arrays: hit1, hit3, loglik, prob matrix."""
    n = len(y); P = np.zeros((n, 20))
    for f in folds:
        tr = np.setdiff1d(np.arange(n), f); Xtr, Xte = Xfun(tr, f)
        P[f] = make().fit(Xtr, y[tr]).proba(Xte)
    rank = (P > P[np.arange(n), y][:, None]).sum(1)
    return dict(hit1=(rank == 0).astype(float), hit3=(rank < 3).astype(float), ll=np.log(P[np.arange(n), y] + 1e-12), P=P)

def boot_ci(v, groups=None, B=None, seed=0):
    B = B or args.boot; rng = np.random.default_rng(seed); v = np.asarray(v, float)
    if groups is None: groups = np.arange(len(v))
    ug = np.unique(groups); gi = {g: np.where(groups == g)[0] for g in ug}
    bs = [v[np.concatenate([gi[g] for g in rng.choice(ug, len(ug))])].mean() for _ in range(B)]
    return float(v.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))

def fmt(m, lo, hi, pct=True):
    return f"{m:.1%} [{lo:.1%},{hi:.1%}]" if pct else f"{m:+.3f} [{lo:+.3f},{hi:+.3f}]"

def blocks(k, names):
    return np.concatenate([F[k][n] for n in names], 2)

def base_X(k):   # exactly the 15 baseline features (hand9, x, y, dist_center, dist_prev, dist_nearest, cand_index)
    f = F[k]; return np.concatenate([f['hand'], f['spatial'], f['history'][..., :2], f['position'][..., :1]], 2)
RICH = ['hand', 'desc16', 'spatial', 'history']            # content + context, no order terms
def rich_X(k): return blocks(k, RICH)
def slot_X(k): return blocks(k, RICH + ['slots'])          # + 20 per-slot offsets (order/position bias)
def gb_X(k): return blocks(k, RICH + ['position'])

def per_trace(Xof, make, keys, split):
    res = {}
    for k in keys:
        X = Xof(k); y = Y[k]; fo = folds_random(len(y)) if split == 'random5' else folds_block(len(y))
        res[k] = run_cv(lambda tr, te: (X[tr], X[te]), y, fo, make)
    cat = {m: np.concatenate([res[k][m] for k in keys]) for m in ('hit1', 'hit3', 'll')}
    grp = np.concatenate([np.arange(len(Y[k])) for k in keys])   # cluster bootstrap by step (= candidate set)
    return res, cat, grp

def log(method_id, metric, new, cmd, rt, seed=0, baseline=0.317, extra=None):
    row = {"task": "1.3", "method_id": method_id, "metric": metric, "baseline": baseline, "new": round(float(new), 4),
           "delta": round(float(new) - baseline, 4), "cmd": cmd, "seed": seed, "runtime_s": round(rt, 1), "agent": "P6", "machine": "laptop"}
    if extra: row.update(extra)
    OUT.setdefault('log', []).append(row)
    if args.log:
        with open(os.path.join(HERE, '..', 'swarm', 'results.jsonl'), 'a') as fh: fh.write(json.dumps(row) + '\n')

CMD = 'OMP_NUM_THREADS=4 llm-ml/.venv/bin/python llm-ml/t13_swarm_data.py && OMP_NUM_THREADS=4 llm-ml/.venv/bin/python llm-ml/t13_swarm_forensics.py --log'

# ================= 0. data facts: noise ceiling and position bias =================
print('=== 0. data facts ===')
same = np.mean(Y['gpt_decision_trace_0'] == Y['gpt_decision_trace_1'])
print(f"gpt_0 and gpt_1 saw identical candidate sets at all 100 steps; same pick in {same:.0%} of steps (chance 5%)")
for k in GPT + ['GPT pooled']:
    h = np.bincount(np.concatenate([Y[g] for g in GPT]) if k == 'GPT pooled' else Y[k], minlength=20)
    print(f"  index histogram {k:22s} chi2 p={stats.chisquare(h).pvalue:.3f}  first5 {h[:5].sum()} last5 {h[15:].sum()} (expect {h.sum()/4:.0f})")
OUT['same_pick_gpt01'] = float(same)

# ================= 1. reproduce baseline =================
print('\n=== 1. baseline reproduction (hand+spatial clogit, l2=1, 5-fold random split seed 0, per trace) ===')
t = time.time(); _, cb, gb = per_trace(base_X, CLogit, GPT, 'random5'); rt = time.time() - t
print('GPT top-1', fmt(*boot_ci(cb['hit1'], gb)), ' (BASELINE.md: 31.7%)')
log('baseline-clogit-repro', 'top1_gpt_mean_random5', cb['hit1'].mean(), CMD, rt)
_, cbs, _ = per_trace(base_X, CLogit, SIM, 'random5'); print('SIM top-1', f"{cbs['hit1'].mean():.1%}  (BASELINE.md: 61.0%)")
OUT['repro'] = dict(gpt=cb['hit1'].mean(), sim=cbs['hit1'].mean())

# ================= 2. competing models, both splits =================
print('\n=== 2. competing models (per-trace models, mean over the 3 GPT traces; 95% CI = cluster bootstrap over steps) ===')
MODELS = [('baseline-clogit', base_X, CLogit), ('clogit-rich', rich_X, CLogit), ('clogit-rich-slots', slot_X, CLogit),
          ('m-P6L-03', rich_X, BayesIRL), ('m-P6L-03-slots', slot_X, BayesIRL),
          ('m-P6L-10-slots', slot_X, SparseBT), ('m-P6L-01', gb_X, GBRank)]
NICE = {'baseline-clogit': 'clogit, baseline 15 feats', 'clogit-rich': 'clogit, +desc16+history', 'clogit-rich-slots': 'clogit, +desc16+hist+slots',
        'm-P6L-03': 'Bayesian IRL (Laplace)', 'm-P6L-03-slots': 'Bayesian IRL + slots',
        'm-P6L-10-slots': 'sparse Bradley-Terry + slots', 'm-P6L-01': 'gradient-boosted ranker'}
OUT['models'] = {}; ref = {}
for split in ('random5', 'block5'):
    print(f"-- split {split} --")
    print(f"{'model':30s} {'GPT top-1':22s} {'GPT top-3':8s} {'GPT LL/decision (nats, uniform -3.00)':40s} {'SIM top-1':9s}")
    for mid, Xof, mk in MODELS:
        t = time.time(); res, c, g = per_trace(Xof, mk, GPT, split); rt = time.time() - t
        _, cs, _ = per_trace(Xof, mk, SIM, split)
        if mid == 'baseline-clogit': ref[split] = c
        d1 = boot_ci(c['hit1'] - ref[split]['hit1'], g); dl = boot_ci(c['ll'] - ref[split]['ll'], g)
        ll = boot_ci(c['ll'], g)
        print(f"{NICE[mid]:30s} {fmt(*boot_ci(c['hit1'], g)):22s} {c['hit3'].mean():7.1%}  {fmt(*ll, pct=False):26s} "
              f"d_top1 {d1[0]:+.1%} [{d1[1]:+.1%},{d1[2]:+.1%}]  {cs['hit1'].mean():7.1%}  per-trace "
              + ' '.join(f"{res[k]['hit1'].mean():.0%}" for k in GPT))
        OUT['models'][f'{mid}/{split}'] = dict(top1=c['hit1'].mean(), top1_ci=boot_ci(c['hit1'], g)[1:], top3=c['hit3'].mean(),
                                               ll=ll[0], ll_ci=ll[1:], sim_top1=cs['hit1'].mean(), d_top1_ci=d1, d_ll_ci=dl)
        if mid != 'baseline-clogit' or split == 'block5':
            log(mid if mid != 'baseline-clogit' else 'baseline-clogit-blocked', f'top1_gpt_mean_{split}', c['hit1'].mean(), CMD, rt,
                extra={"ll_per_decision": round(ll[0], 4), "ci95": [round(x, 4) for x in boot_ci(c['hit1'], g)[1:]], "model": NICE[mid]})

# ---- strict episode transfer: leave-one-GPT-trace-out (train on 2 traces, test on the third) ----
print('\n-- leave-one-GPT-trace-out (the strictest grouping: no episode shared) --')
OUT['loto'] = {}
for mid, Xof, mk in [MODELS[0], MODELS[3], MODELS[4]]:
    accs = []
    for k in GPT:
        tr = [g for g in GPT if g != k]; m = mk().fit(np.concatenate([Xof(g) for g in tr]), np.concatenate([Y[g] for g in tr]))
        accs.append((m.proba(Xof(k)).argmax(1) == Y[k]).mean())
    print(f"{NICE[mid]:30s} " + ' '.join(f"{a:.0%}" for a in accs) + f"  mean {np.mean(accs):.1%}")
    OUT['loto'][mid] = accs

# ---- prequential: fit on steps < t, predict step t (t >= 30), the 'next pick' protocol ----
print('\n-- prequential (train on all earlier steps, predict the next pick, t = 30..99) --')
OUT['preq'] = {}
for mid, Xof, mk in [MODELS[0], MODELS[3], MODELS[4]]:
    t = time.time(); h, l = [], []
    for k in GPT:
        X = Xof(k); y = Y[k]
        for s_ in range(30, 100):
            p = mk().fit(X[:s_], y[:s_]).proba(X[s_:s_ + 1])[0]; h.append(p.argmax() == y[s_]); l.append(np.log(p[y[s_]] + 1e-12))
    rt = time.time() - t; g = np.tile(np.arange(70), 3); a = boot_ci(np.array(h, float), g); ll = boot_ci(np.array(l), g)
    print(f"{NICE[mid]:30s} top-1 {fmt(*a):22s} LL {fmt(*ll, pct=False)}")
    OUT['preq'][mid] = dict(top1=a, ll=ll)
    log(mid if mid != 'baseline-clogit' else 'baseline-clogit', 'top1_gpt_mean_prequential_t30', a[0], CMD, rt,
        extra={"ll_per_decision": round(ll[0], 4), "ci95": [round(a[1], 4), round(a[2], 4)], "model": NICE[mid]})

# ================= 3. PRH: which frozen representation explains the picks? =================
print('\n=== 3. PRH: per-encoder choice models (Bayesian IRL on PCA-16 of each frozen embedding, PCA fit on train steps only) ===')
E, PER = SD.embed_all(D)
ENC = ['pixels', 'hand', 'desc16'] + [e for e in SD.ENCODERS if e in E]
PROJ = {}
for e in ENC:                     # PCA-16 fit on 4000 label-free AFM crops: same budget per encoder, no trace data used
    if e in ('hand', 'desc16'): continue
    Cr = E[e][1].astype(float); mu = Cr.mean(0); Vt = np.linalg.svd(Cr - mu, full_matrices=False)[2][:16]; PROJ[e] = (mu, Vt)
def enc_X(k, e, tr, te, ctx):
    Z = E[e][0][PER[k]].astype(float)                             # (T,20,dim)
    if e in PROJ: Z = (Z - PROJ[e][0]) @ PROJ[e][1].T
    if ctx: Z = np.concatenate([Z, F[k]['spatial'], F[k]['history'], F[k]['slots']], 2)
    return Z[tr], Z[te]
OUT['prh'] = {}; LLV = {}
for ctx in (False, True):
    print(f"-- {'content + nuisance block (spatial, history, 20 slot offsets)' if ctx else 'content only'} (block5 split) --")
    print(f"{'encoder':14s} {'GPT top-1 [95% CI]':22s} {'GPT LL/decision [95% CI]':28s} {'SIM top-1':9s} {'pred same-pick gpt0~gpt1':8s}")
    for e in ENC:
        t = time.time(); cat = {}; Ps = {}
        for grp_keys, tag in ((GPT, 'gpt'), (SIM, 'sim')):
            hs, ls = [], []
            for k in grp_keys:
                r = run_cv(lambda tr, te: enc_X(k, e, tr, te, ctx), Y[k], folds_block(100), BayesIRL)
                hs.append(r['hit1']); ls.append(r['ll']); Ps[k] = r['P']
            cat[tag] = (np.concatenate(hs), np.concatenate(ls))
        rt = time.time() - t; g = np.tile(np.arange(100), 3); LLV[(e, ctx)] = cat['gpt'][1]
        a1 = boot_ci(cat['gpt'][0], g); ll = boot_ci(cat['gpt'][1], g)
        # if picks were driven by this content utility, how often would gpt_0 and gpt_1 agree? (observed: 1%)
        agree = np.mean((Ps['gpt_decision_trace_0'] * Ps['gpt_decision_trace_1']).sum(1))
        print(f"{e:14s} {fmt(*a1):22s} {fmt(*ll, pct=False):28s} {cat['sim'][0].mean():8.1%}  {agree:.3f}")
        OUT['prh'][f"{e}/{'ctx' if ctx else 'content'}"] = dict(top1=a1, ll=ll, sim_top1=cat['sim'][0].mean(), sim_ll=cat['sim'][1].mean(), agree=agree)
        log(f"prh-{e}-{'ctx' if ctx else 'content'}", 'top1_gpt_mean_block5', a1[0], CMD, rt, seed=0,
            extra={"ll_per_decision": round(ll[0], 4), "ci95": [round(a1[1], 4), round(a1[2], 4)], "sim_top1": round(cat['sim'][0].mean(), 4)})

# ---- paired test vs the author's 16 descriptors, Holm-corrected over encoders ----
print('\n-- paired dLL/decision vs desc16 (content only and with nuisance block), bootstrap p, Holm over encoders --')
g = np.tile(np.arange(100), 3); rng_ = np.random.default_rng(5); OUT['paired'] = {}
for ctx in (False, True):
    rows = []
    for e in ENC:
        if e == 'desc16': continue
        d = LLV[(e, ctx)] - LLV[('desc16', ctx)]; m_, lo, hi = boot_ci(d, g)
        bs = np.array([d[np.concatenate([np.where(g == q)[0] for q in rng_.choice(100, 100)])].mean() for _ in range(1000)])
        rows.append((e, m_, lo, hi, min(1.0, 2 * min((bs <= 0).mean(), (bs >= 0).mean()))))
    order = np.argsort([r[4] for r in rows]); holm = {}; run = 0
    for rank_, i in enumerate(order): run = max(run, min(1.0, (len(rows) - rank_) * rows[i][4])); holm[rows[i][0]] = run
    for e, m_, lo, hi, pv in rows:
        print(f"  {'ctx' if ctx else 'content':8s} {e:14s} dLL {m_:+.3f} [{lo:+.3f},{hi:+.3f}]  p={pv:.3f} Holm p={holm[e]:.3f}")
        OUT['paired'][f"{e}/{'ctx' if ctx else 'content'}"] = dict(dll=(m_, lo, hi), p=pv, holm=holm[e])

# ---- representational convergence (PRH metric) and does it predict next-pick skill? ----
print('\n-- representational alignment between encoders (mutual kNN k=10 minus permutation null, 2000 unique patches) --')
def knn(Z, k=10):
    Z = Z - Z.mean(0); Z = Z / (np.linalg.norm(Z, axis=1, keepdims=True) + 1e-9); S = Z @ Z.T; np.fill_diagonal(S, -np.inf)
    return np.argsort(-S, 1)[:, :k]
def mknn(a, b, k=10): return np.mean([len(set(x) & set(z)) / k for x, z in zip(a, b)])
def cka(A, B):
    A = A - A.mean(0); B = B - B.mean(0); return np.linalg.norm(A.T @ B) ** 2 / (np.linalg.norm(A.T @ A) * np.linalg.norm(B.T @ B))
rng = np.random.default_rng(1); sub = rng.choice(len(E['pixels'][0]), min(2000, len(E['pixels'][0])), replace=False); perm = rng.permutation(len(sub))
def zs(A): return (A - A.mean(0)) / (A.std(0) + 1e-9)
R = {e: (zs(E[e][0]) if e in ('hand', 'desc16') else E[e][0])[sub].astype(float) for e in ENC}; NN = {e: knn(R[e]) for e in ENC}
M = np.zeros((len(ENC), len(ENC))); C = np.zeros_like(M)
for i, a in enumerate(ENC):
    for j, b in enumerate(ENC):
        if i < j:
            M[i, j] = M[j, i] = mknn(NN[a], NN[b]) - mknn(NN[a], NN[b][perm])
            C[i, j] = C[j, i] = cka(R[a], R[b]) - cka(R[a], R[b][perm])
print(' ' * 14 + ''.join(f"{e[:9]:>10s}" for e in ENC))
for i, e in enumerate(ENC): print(f"{e:14s}" + ''.join(f"{M[i, j]:10.3f}" if i != j else f"{'-':>10s}" for j in range(len(ENC))))
neural = [e for e in ENC if e not in ('pixels', 'hand')]
conv = {e: np.mean([M[ENC.index(e), ENC.index(o)] for o in neural if o != e]) for e in ENC}
ll_c = {e: OUT['prh'][f'{e}/content']['ll'][0] for e in ENC}
sims_ll = {e: OUT['prh'][f'{e}/content']['sim_ll'] for e in ENC}
rho, p = stats.spearmanr([conv[e] for e in neural], [ll_c[e] for e in neural])
rho_s, p_s = stats.spearmanr([conv[e] for e in neural], [sims_ll[e] for e in neural])
print('convergence (mean mKNN to the other neural encoders): ' + ', '.join(f"{e} {conv[e]:.3f}" for e in ENC))
print(f"Spearman(convergence, GPT held-out LL) over {len(neural)} neural encoders: rho={rho:+.2f} p={p:.2f}")
print(f"Spearman(convergence, SIM held-out LL): rho={rho_s:+.2f} p={p_s:.2f}")
OUT['align'] = dict(enc=ENC, mknn=M.tolist(), cka=C.tolist(), conv=conv, rho_gpt=(rho, p), rho_sim=(rho_s, p_s))

# ================= 4. what does the LLM value? full-data posterior, per trace and pooled =================
print('\n=== 4. interpretable reward: Bayesian IRL posterior on all 100 steps (standardised weights, mean +- sd) ===')
NAMES = SD.HAND + SD.DESC16 + SD.SPAT + SD.HIST + SD.SLOTS
OUT['weights'] = {}
for k in GPT + ['GPT pooled']:
    X = np.concatenate([slot_X(g) for g in GPT]) if k == 'GPT pooled' else slot_X(k)
    y = np.concatenate([Y[g] for g in GPT]) if k == 'GPT pooled' else Y[k]
    m = BayesIRL().fit(X, y); sd = np.sqrt(np.diag(m.cov)); z = m.w / sd; o = np.argsort(-np.abs(z))[:6]
    print(f"{k:22s} sigma={m.sigma}: " + ', '.join(f"{NAMES[j]} {m.w[j]:+.2f}±{sd[j]:.2f}" for j in o))
    OUT['weights'][k] = {NAMES[j]: (float(m.w[j]), float(sd[j])) for j in range(len(NAMES))}
    if k != 'GPT pooled':
        b = SparseBT().fit(X, y); nz = np.flatnonzero(np.abs(b.w) > 1e-6)
        print(f"{'':22s} sparse BT keeps {len(nz)}/{len(NAMES)} (C={b.C}): " + ', '.join(f"{NAMES[j]} {b.w[j]:+.2f}" for j in nz[np.argsort(-np.abs(b.w[nz]))][:6]))
for k in SIM:
    m = BayesIRL().fit(slot_X(k), Y[k]); o = np.argsort(-np.abs(m.w / np.sqrt(np.diag(m.cov))))[:3]
    print(f"{k:28s}: " + ', '.join(f"{NAMES[j]} {m.w[j]:+.2f}" for j in o))

# ---- ablation of feature groups for GPT (block5, Bayesian IRL) ----
print('\n-- feature-group ablation, GPT, block5, Bayesian IRL --')
OUT['ablation'] = {}
for groups in (['history'], ['slots'], ['hand'], ['desc16'], ['spatial'], ['hand', 'desc16'], ['spatial', 'history'], ['spatial', 'history', 'slots'],
               ['hand', 'desc16', 'spatial', 'history'], ['hand', 'desc16', 'spatial', 'history', 'slots']):
    _, c, g = per_trace(lambda k: blocks(k, groups), BayesIRL, GPT, 'block5')
    a = boot_ci(c['hit1'], g); l = boot_ci(c['ll'], g)
    print(f"{'+'.join(groups):34s} top-1 {fmt(*a):22s} LL {fmt(*l, pct=False)}")
    OUT['ablation']['+'.join(groups)] = dict(top1=a, ll=l)

json.dump(OUT, open(os.path.join(SD.CACHE, 'forensics_out.json'), 'w'), default=lambda o: o.tolist() if hasattr(o, 'tolist') else float(o), indent=1)
print(f"\nwall time {time.time()-T0:.0f}s")
