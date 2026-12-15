"""1.3 swarm (P6): shared data layer. Loads traces, locates every candidate in the AFM image,
builds hand / spatial / history / position-bias features, and caches frozen-encoder embeddings.
Run from repo root: OMP_NUM_THREADS=4 llm-ml/.venv/bin/python llm-ml/t13_swarm_data.py
Caches go to llm-ml/t13_swarm_cache/ (git-ignored)."""
import os, sys, time, numpy as np
from numpy.lib.stride_tricks import sliding_window_view as swv
from scipy import ndimage as ndi
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from t13_load import load_all
from igor2 import binarywave

CACHE = os.path.join(HERE, 't13_swarm_cache'); os.makedirs(CACHE, exist_ok=True)
GPT = ['gpt_decision_trace_0', 'gpt_decision_trace_1', 'gpt_decision_trace_2']


def load_image():
    w = binarywave.load(os.path.join(HERE, 't13/data/scan_main_0000.ibw'))['wave']['wData']
    img = np.moveaxis(np.array(w), -1, 0)[2].T            # amplitude channel, same as the starter notebook
    return ((img - img.min()) / (img.max() - img.min())).astype(np.float32)


def locate_all(img, P):
    """P: (n,20,20) -> (n,2) centre (x,y) in the 'position' convention, plus max residual."""
    W = swv(img, (20, 20)).reshape(-1, 400).astype(np.float64); Wn = (W ** 2).sum(1)
    Q = P.reshape(len(P), -1).astype(np.float64); out = np.zeros((len(P), 2), int); res = 0.0
    for i in range(0, len(Q), 400):
        q = Q[i:i + 400]; d = Wn[:, None] - 2 * W @ q.T + (q ** 2).sum(1)[None]
        j = d.argmin(0); res = max(res, float(d[j, np.arange(len(j))].max()))
        out[i:i + 400] = np.c_[j % 237 + 10, j // 237 + 10]
    return out, res


HAND = ['mean', 'std', 'min', 'max', 'grad_energy', 'laplace_var', 'hf_ratio', 'skew', 'center_minus_border']


def patch_feats(p):   # identical to t13_baseline.patch_feats
    p = p.astype(float); gx, gy = ndi.sobel(p, 0), ndi.sobel(p, 1)
    F = np.abs(np.fft.fftshift(np.fft.fft2(p - p.mean()))) ** 2
    yy, xx = np.mgrid[-10:10, -10:10]; r = np.hypot(yy, xx); s = p.std() + 1e-9
    return [p.mean(), p.std(), p.min(), p.max(), np.mean(gx ** 2 + gy ** 2), ndi.laplace(p).var(),
            F[r > 5].sum() / (F.sum() + 1e-12), np.mean(((p - p.mean()) / s) ** 3), p[5:15, 5:15].mean() - p.mean()]


SPAT = ['x', 'y', 'dist_center']
HIST = ['dist_prev_pick', 'dist_nearest_visited', 'log_dist_prev', 'log_dist_nearest', 'n_visited_r20',
        'cos_continue', 'is_revisit', 'step_frac']
POS = ['cand_index', 'is_first', 'is_last', 'idx_lt5', 'idx_ge15']


def history_feats(locs, picks):
    """locs (T,20,2), picks (T,) -> (T,20,len(HIST)). Uses only picks made before step t."""
    T = len(picks); H = np.zeros((T, 20, len(HIST)))
    for t in range(T):
        L = locs[t].astype(float); vis = locs[np.arange(t), picks[:t]].astype(float) if t else np.zeros((0, 2))
        if t:
            d = np.hypot(L[:, None, 0] - vis[None, :, 0], L[:, None, 1] - vis[None, :, 1])
            dprev, dnear, nr = d[:, -1], d.min(1), (d < 20).sum(1)
        else:
            dprev = dnear = np.full(20, 0.0); nr = np.zeros(20)
        cosc = np.zeros(20)
        if t >= 2:
            m = vis[-1] - vis[-2]; c = L - vis[-1]
            cosc = (c @ m) / (np.linalg.norm(c, axis=1) * np.linalg.norm(m) + 1e-9)
        H[t] = np.c_[dprev, dnear, np.log1p(dprev), np.log1p(dnear), nr, cosc, (dnear < 1) & (t > 0), np.full(20, t / T)]
    return H


def pos_feats():
    i = np.arange(20); return np.c_[i, i == 0, i == 19, i < 5, i >= 15].astype(float)


def build():
    f = os.path.join(CACHE, 'traces.npz')
    if os.path.exists(f):
        z = np.load(f, allow_pickle=False); return {k: z[k] for k in z.files}
    T = load_all(os.path.join(HERE, 't13/data')); img = load_image(); out = {'img': img}
    for k, tr in T.items():
        st = sorted(tr); P = np.stack([np.asarray(tr[s]['patches'], np.float32) for s in st])
        y = np.array([int(tr[s]['selected_candidate']) for s in st])
        locs, res = locate_all(img, P.reshape(-1, 20, 20)); locs = locs.reshape(len(st), 20, 2)
        pos = np.array([tuple(tr[s]['position']) for s in st])
        assert (locs[np.arange(len(st)), y] == pos).all() and res < 1e-3, (k, res)
        hand = np.array([[patch_feats(p) for p in pp] for pp in P])
        out[k + '/P'] = P; out[k + '/y'] = y; out[k + '/locs'] = locs; out[k + '/hand'] = hand
    np.savez_compressed(f, **out); return out


def features(D, k):
    """Return dict of (T,20,d) blocks for trace k."""
    locs, y = D[k + '/locs'], D[k + '/y']; T = len(y)
    sp = np.concatenate([locs, np.hypot(locs[..., :1] - 128, locs[..., 1:] - 128)], 2).astype(float)
    return {'hand': D[k + '/hand'], 'spatial': sp, 'history': history_feats(locs, y),
            'position': np.broadcast_to(pos_feats(), (T, 20, len(POS))).copy()}


# ---------------- frozen encoders ----------------
ENCODERS = {   # name -> timm id (all small enough for the laptop; weights from the HF hub)
    'resnet18_in1k': 'resnet18.a1_in1k',
    'dinov2_s14': 'vit_small_patch14_dinov2.lvd142m',
    'dinov2_b14': 'vit_base_patch14_dinov2.lvd142m',
    'dinov3_s16': 'vit_small_patch16_dinov3.lvd1689m',
    'clip_b16': 'vit_base_patch16_clip_224.openai',
    'siglip_b16': 'vit_base_patch16_siglip_224.webli',
    'siglip2_b16': 'vit_base_patch16_siglip_224.v2_webli',
}


def unique_patches(D):
    keys = [k for k in D if k.endswith('/P')]
    allp = np.concatenate([D[k].reshape(-1, 20, 20) for k in keys])
    u, inv = np.unique(allp.reshape(len(allp), -1).round(6), axis=0, return_inverse=True)
    return u.reshape(-1, 20, 20).astype(np.float32), inv.reshape(-1), keys


def embed_all(D, names=None):
    import torch, timm
    torch.set_num_threads(4)
    U, inv, keys = unique_patches(D); out = {}
    dev = 'mps' if torch.backends.mps.is_available() else 'cpu'
    for name, tid in ENCODERS.items():
        if names and name not in names: continue
        f = os.path.join(CACHE, f'emb_{name}.npy')
        if not os.path.exists(f):
            t0 = time.time(); m = timm.create_model(tid, pretrained=True, num_classes=0).eval().to(dev)
            cfg = timm.data.resolve_data_config({}, model=m); S = cfg['input_size'][-1]
            mean = torch.tensor(cfg['mean']).view(1, 3, 1, 1); std = torch.tensor(cfg['std']).view(1, 3, 1, 1)
            E = []
            with torch.no_grad():
                for i in range(0, len(U), 128):
                    x = torch.tensor(U[i:i + 128])[:, None].repeat(1, 3, 1, 1)   # keep the global [0,1] intensity scale
                    x = torch.nn.functional.interpolate(x, size=S, mode='bicubic', align_corners=False).clamp(0, 1)
                    E.append(m(((x - mean) / std).to(dev)).float().cpu().numpy())
            np.save(f, np.concatenate(E)); print(f'embedded {name} ({tid}) {len(U)} patches in {time.time()-t0:.0f}s', flush=True)
        out[name] = np.load(f)
    out['pixels'] = U.reshape(len(U), -1)
    out['hand'] = np.array([patch_feats(p) for p in U])
    # map back to per-trace (T,20,d)
    per = {}; off = 0
    for k in keys:
        n = D[k].shape[0] * 20; per[k[:-2]] = inv[off:off + n].reshape(-1, 20); off += n
    return out, per


if __name__ == '__main__':
    t0 = time.time(); D = build(); print('traces cached', time.time() - t0)
    E, per = embed_all(D); print({k: v.shape for k, v in E.items()}, f'{time.time()-t0:.0f}s')
