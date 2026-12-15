"""1.3 x PRH: which frozen representation best explains the LLM's picks? Run: .venv/bin/python prh13.py"""
import time, numpy as np, torch, torchvision
src = open('t13_baseline.py').read(); exec(src[:src.index("print(f\"{'trace'")])  # reuse loader, locate, patch_feats, fit_clogit
t1 = time.time()
def collect(tr):
    steps = sorted(tr.keys()); P, S, H, y, vis = [], [], [], [], []
    for s in steps:
        pp = np.asarray(tr[s]['patches'], dtype=np.float32); rows = []; hand = []
        for p in pp:
            x, yv, _ = locate(p)
            dprev = np.hypot(x - vis[-1][0], yv - vis[-1][1]) if vis else 0.0
            dnear = min(np.hypot(x - a, yv - b) for a, b in vis) if vis else 0.0
            rows.append([x, yv, dprev, dnear]); hand.append(patch_feats(p))
        sel = int(tr[s]['selected_candidate']); vis.append(tuple(rows[sel][:2]))
        P.append(pp); S.append(rows); H.append(hand); y.append(sel)
    return np.array(P), np.array(S, float), np.array(H, float), np.array(y)
data = {k: collect(tr) for k, tr in T.items()}
allP = np.concatenate([d[0].reshape(-1, 20, 20) for d in data.values()])
def embed(model, P):
    x = torch.tensor(P)[:, None].repeat(1, 3, 1, 1); x = (x - x.mean()) / (x.std() + 1e-6)
    x = torch.nn.functional.interpolate(x, size=112, mode='bilinear', align_corners=False)
    out = []
    with torch.no_grad():
        for i in range(0, len(x), 512): out.append(model(x[i:i+512]).numpy())
    return np.concatenate(out)
def trunk(weights, seed=0):
    torch.manual_seed(seed); m = torchvision.models.resnet18(weights=weights); m.fc = torch.nn.Identity(); return m.eval()
enc = {'pixels': allP.reshape(len(allP), -1),
       'resnet18_imagenet': embed(trunk('IMAGENET1K_V1'), allP),
       'resnet18_random': embed(trunk(None), allP)}
def pca(E, d=16):
    E = E - E.mean(0); U, S_, Vt = np.linalg.svd(E[np.random.default_rng(0).choice(len(E), min(5000, len(E)), replace=False)], full_matrices=False)
    return E @ Vt[:d].T
encP = {k: pca(v) for k, v in enc.items()}
def cv_top1(X, y, k=5):
    n = len(y); idx = np.random.default_rng(0).permutation(n); hit = np.zeros(n)
    for f in np.array_split(idx, k):
        tr = np.setdiff1d(idx, f); mu = X[tr].reshape(-1, X.shape[2]).mean(0); sd = X[tr].reshape(-1, X.shape[2]).std(0) + 1e-9
        w = fit_clogit((X[tr] - mu) / sd, y[tr]); hit[f] = (((X[f] - mu) / sd) @ w).argmax(1) == y[f]
    return hit.mean()
off = 0; rows = {}
for k, (P, S, Hf, y) in data.items():
    n = P.shape[0] * 20; sl = slice(off, off + n); off += n
    feats = {'spatial only': S, 'hand+spatial': np.concatenate([Hf, S], 2)}
    for e, E in encP.items(): feats[e + '+spatial'] = np.concatenate([E[sl].reshape(P.shape[0], 20, -1), S], 2)
    rows[k] = {f: cv_top1(X, y) for f, X in feats.items()}
cols = list(next(iter(rows.values())))
print('top-1 accuracy, 5-fold CV over steps, chance 5%')
print(f"{'trace':28s}" + ''.join(f"{c:>26s}" for c in cols))
for k, r in rows.items(): print(f"{k:28s}" + ''.join(f"{r[c]:26.1%}" for c in cols))
for grp in ('gpt', 'sim'):
    print(f"{'MEAN '+grp:28s}" + ''.join(f"{np.mean([r[c] for k, r in rows.items() if k.startswith(grp)]):26.1%}" for c in cols))
# PRH-style agreement between patch representations (unique patches), minus permutation null
def cka(A, B):
    A = A - A.mean(0); B = B - B.mean(0); return np.linalg.norm(A.T @ B) ** 2 / (np.linalg.norm(A.T @ A) * np.linalg.norm(B.T @ B))
def knn(E, k=10):
    E = E / (np.linalg.norm(E, axis=1, keepdims=True) + 1e-9); D = E @ E.T; np.fill_diagonal(D, -np.inf); return np.argsort(-D, 1)[:, :k]
def mknn(A, B, k=10):
    a, b = knn(A, k), knn(B, k); return np.mean([len(set(x) & set(z)) / k for x, z in zip(a, b)])
_, ui = np.unique(allP.reshape(len(allP), -1).round(5), axis=0, return_index=True)
ui = np.random.default_rng(1).choice(ui, min(2000, len(ui)), replace=False)
H_all = np.concatenate([d[2].reshape(-1, 9) for d in data.values()]); Hs = (H_all - H_all.mean(0)) / (H_all.std(0) + 1e-9)
reps = {'hand': Hs[ui], **{k: v[ui] for k, v in enc.items()}}
perm = np.random.default_rng(2).permutation(len(ui))
print(f"\nrepresentation agreement on {len(ui)} unique patches (score minus permutation null)")
names = list(reps)
for i, a in enumerate(names):
    for b in names[i+1:]:
        A, B = reps[a], reps[b]
        print(f"  {a:18s} vs {b:18s} mKNN(k=10) {mknn(A,B)-mknn(A,B[perm]):+.3f}   CKA {cka(A,B)-cka(A,B[perm]):+.3f}")
print(f"wall time {time.time()-t1:.1f}s")
