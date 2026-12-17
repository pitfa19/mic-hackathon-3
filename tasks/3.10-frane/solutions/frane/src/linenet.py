"""Causal line network: raw trace/retrace lines -> P(tip has changed by now), damage type, log radius.
Row y of every output depends on rows 0..y only. Used for training (whole scans) and streaming (one line)."""
import math
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

N_IN = 9


def channels(tr, rt, prev, pitch):
    """(n, nx) trace/retrace rows, prev = dict from the last call or None -> (N_IN, n, nx) float32, prev."""
    tr = np.asarray(tr, np.float32); rt = np.asarray(rt, np.float32)
    d = tr - rt; off = np.median(d, axis=1, keepdims=True); d = d - off
    sig = np.maximum(1.0484 * np.median(np.abs(d), axis=1, keepdims=True), 0.005)
    rt = rt + off; z = np.minimum(tr, rt); m = 0.5 * (tr + rt)
    zp = np.concatenate([(z[:1] if prev is None else prev["z"]), z[:-1]]); mp = np.concatenate([(m[:1] if prev is None else prev["m"]), m[:-1]])
    dz = z - zp; dz = dz - np.median(dz, axis=1, keepdims=True)
    dm = m - mp; dm = dm - np.median(dm, axis=1, keepdims=True)
    dx = np.diff(z, axis=1, append=z[:, -1:]); rel = z - np.median(z, axis=1, keepdims=True)
    lip = 3.732 * pitch; a = lambda v, s: np.arcsinh(v / s)
    c = np.stack([a(dz, .2) * .5, dz / lip, a(dm, .2) * .5, a(dx, .2) * .5, dx / lip, a(d, .2) * .5, a(rel, 2.) * .5,
                  np.broadcast_to(np.log(sig / .06), z.shape), np.full_like(z, 1. if pitch > 2 else -1.)]).astype(np.float32)
    return np.clip(c, -6, 6), {"z": z[-1:].copy(), "m": m[-1:].copy()}


class CNorm(nn.Module):  # norm over channels at each pixel: no mixing of lines
    def __init__(s, c): super().__init__(); s.g = nn.Parameter(torch.ones(c, 1, 1)); s.b = nn.Parameter(torch.zeros(c, 1, 1))
    def forward(s, x): return s.g * x * torch.rsqrt((x * x).mean(1, keepdim=True) + 1e-2) + s.b


# (in, out, kernel_x, stride_x, dilation_y); all kernels use 3 lines: y, y-d, y-2d
def spec(w): return [(N_IN, w, 5, 2, 1), (w, 2 * w, 5, 2, 1), (2 * w, 2 * w, 5, 2, 2), (2 * w, 3 * w, 5, 2, 4), (3 * w, 3 * w, 5, 1, 8),
                    (3 * w, 3 * w, 5, 1, 16), (3 * w, 3 * w, 5, 1, 32)]
POOL = (1, 3, 4, 6)


class LineNet(nn.Module):
    def __init__(s, w=20, hid=96):
        super().__init__(); s.w, s.hid = w, hid; s.spec = spec(w)
        s.conv = nn.ModuleList([nn.Conv2d(i, o, (3, k), stride=(1, st), dilation=(d, 1)) for i, o, k, st, d in s.spec])
        s.norm = nn.ModuleList([CNorm(o) for _, o, *_ in s.spec])
        ne = 2 * (2 * w + 3 * w + 3 * w + 3 * w)
        s.emb = nn.Linear(ne, hid); s.mix = nn.Linear(3 * hid, hid); s.gru = nn.GRU(hid, hid, batch_first=True)
        s.out = nn.Sequential(nn.Linear(2 * hid, 64), nn.SiLU(), nn.Dropout(.1), nn.Linear(64, 6))  # change, 4 types, log radius

    def pool(s, x): return torch.cat([x.mean(-1), x.amax(-1)], 1)

    def rows(s, x):                      # (B, C, T, X) -> (B, T, hid)
        p = []
        for i, (c, n, (_, _, k, _, d)) in enumerate(zip(s.conv, s.norm, s.spec)):
            r = F.silu(n(c(F.pad(x, (k // 2, k // 2, 2 * d, 0))))); x = x + r if i > 3 else r
            if i in POOL: p.append(s.pool(x))
        return torch.tanh(s.emb(torch.cat(p, 1).transpose(1, 2)) * .3) * 3

    def temporal(s, e):                  # running averages of the past (slow = all lines so far) + GRU
        T = e.shape[1]; n = torch.arange(1, T + 1, device=e.device, dtype=e.dtype)[None, :, None]
        cs = torch.cumsum(e, 1); mean = cs / n
        k = 16; rec = (cs - F.pad(cs, (0, 0, k, 0))[:, :T]) / torch.clamp(n, max=k)
        h = F.silu(s.mix(torch.cat([e, rec, rec - mean], -1))); g, _ = s.gru(h)
        return s.out(torch.cat([g, h], -1))

    def forward(s, x): return s.temporal(s.rows(x))


class Stream:
    """One line at a time, same arithmetic as forward()."""
    def __init__(s, net, pitch, nx=1024):
        s.n, s.pitch, s.prev, s.buf = net, pitch, None, [None] * len(net.spec)
        s.cs = torch.zeros(net.hid, dtype=torch.float64); s.hist = []; s.h = None; s.t = 0

    def step(s, tr, rt): return s.feat(tr, rt)[-6:].numpy().astype(np.float64)

    @torch.no_grad()
    def feat(s, tr, rt):                 # GRU state, recent-minus-past, the 6 outputs
        c, s.prev = channels(tr[None], rt[None], s.prev, s.pitch); x = torch.from_numpy(c)[None]; p = []
        for i, (cv, nm, (_, _, k, st, d)) in enumerate(zip(s.n.conv, s.n.norm, s.n.spec)):
            if s.buf[i] is None: s.buf[i] = [torch.zeros_like(x)] * (2 * d)
            b = s.buf[i]; b.append(x); z = torch.cat([b[0], b[d], b[2 * d]], 2); b.pop(0)
            r = F.silu(nm(F.conv2d(F.pad(z, (k // 2, k // 2)), cv.weight, cv.bias, stride=(1, st)))); x = x + r if i > 3 else r
            if i in POOL: p.append(s.n.pool(x))
        e = torch.tanh(s.n.emb(torch.cat(p, 1)[:, :, 0]) * .3)[0] * 3
        s.t += 1; s.cs = s.cs + e.double(); s.hist.append(s.cs)
        old = s.hist[-17] if len(s.hist) > 16 else torch.zeros_like(s.cs); s.hist = s.hist[-17:]
        rec = ((s.cs - old) / min(s.t, 16)).float(); mean = (s.cs / s.t).float()
        h = F.silu(s.n.mix(torch.cat([e, rec, rec - mean])))[None, None]; g, s.h = s.n.gru(h, s.h)
        return torch.cat([g, h, s.n.out(torch.cat([g, h], -1))], -1)[0, 0]
