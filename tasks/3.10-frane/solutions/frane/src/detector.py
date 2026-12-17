"""Version 2 of the streaming detector (Challenge 3.10). Strictly causal: step(y) uses lines 0..y only.

Alarm score: causal line network on the raw lines (linenet.py, weights "alarm.").
Damage type and tip radius: mean of three recurrent models (fusion_model.py) that see a second line network ("net.") and
version 1's line numbers (features.py, envelope.py, detector_v1.py). Weights: models/phystream_v2.npz (plain arrays, no pickles).
Trained on simulated scans only.
"""
from __future__ import annotations
import math, sys
from pathlib import Path
import numpy as np
_SRC = Path(__file__).resolve().parent; _ROOT = _SRC.parent
for _p in (str(_SRC), str(_ROOT / "dl/pkg/code")):
    if _p not in sys.path: sys.path.insert(0, _p)
import torch
from detector_v1 import PhyStreamDetector as _V1
from evaluation.baseline import erode_rows, isotonic_increasing, level_image
from fusion_model import Fuse
from linenet import LineNet, Stream

torch.set_num_threads(1)
WARMUP = 48
_CACHE = {}


def _models(path):
    if path not in _CACHE:
        with np.load(path, allow_pickle=False) as z: w = {k: z[k] for k in z.files}
        part = lambda p: {k[len(p):]: torch.from_numpy(np.array(v)) for k, v in w.items() if k.startswith(p)}
        def line(a): n = LineNet(a["conv.0.weight"].shape[0], a["emb.weight"].shape[0]); n.load_state_dict(a); return n.eval()
        fs = []
        for i in range(int(w["n_fuse"])):
            c = part(f"fuse{i}."); f = Fuse(len(c["mu"]), c["inp.weight"].shape[0]); f.load_state_dict(c); fs.append(f.eval())
        _CACHE[path] = line(part("alarm.")), line(part("net.")), fs, {"tau_recon": float(w["tau_recon"])}
    return _CACHE[path]


class PhyStreamDetector:
    def __init__(self, scan_info, weights_path=_ROOT / "models/phystream_v2.npz"):
        self.alarm, self.net, self.fuse, self.k = _models(str(weights_path))
        self.v1 = _V1(scan_info, _ROOT / "models/phystream_v1.npz"); self.pitch, self.r0, self.alpha = self.v1.pitch, self.v1.r0, self.v1.alpha
        env = self.v1.env_tracker.step; st = self.v1.stream.step
        self.v1.env_tracker.step = lambda s: self._set("env", env(s)); self.v1.stream.step = lambda *a: self._set("su", st(*a))
        self.s = Stream(self.net, self.pitch); self.a = Stream(self.alarm, self.pitch); self.h = [None] * len(self.fuse); self.p, self.o = [], []

    def _set(self, k, v): setattr(self, k, v); return v

    @torch.no_grad()
    def step(self, y, row_trace, row_retrace):
        v = self.v1; tr, rt = np.array(row_trace, np.float32), np.array(row_retrace, np.float32)
        v.step(y, tr, rt)
        z0, z1, zs = (v.s_d0[y] - v.d0_m) / v.d0_s, (v.s_d1[y] - v.d1_m) / v.d1_s, (v.s_su_sm[y] - v.su_m) / v.su_s
        f = np.concatenate([self.su[0], v.stream.sust_raw[y], self.su[1], self.env, [z0, z1, zs]]).astype(np.float32)
        e = self.s.feat(tr, rt); x = torch.cat([torch.from_numpy(f), e])[None, None]; o = []
        for i, m in enumerate(self.fuse): a, self.h[i] = m(x, self.h[i], True); o.append(a[0, 0].numpy().astype(np.float64))
        o = np.mean(o, 0); self.o.append(o)
        s = float(self.a.step(tr, rt)[0])
        p = 0.0 if y < WARMUP else 1 / (1 + math.exp(-max(-60.0, min(60.0, s)) / 2)); self.p.append(p)
        e = np.exp(o[1:5] - o[1:5].max()); return p, np.concatenate([[1 - p], p * e / e.sum()])

    def finalize(self):
        n = len(self.p); radius = np.full(n, self.r0); hit = np.flatnonzero(np.array(self.p) >= self.k["tau_recon"])
        if hit.size:
            t = int(hit[0]); o = np.array(self.o); c = 1 + int(np.argmax(o[-1, 1:5])); r = self.r0 * np.exp(np.clip(o[t:, 5], 0, 3.2))
            radius[t:] = np.median(r) if c == 2 else isotonic_increasing(r) if c in (1, 4) else self.r0
        img = level_image(np.array(self.v1.trace), np.array(self.v1.retrace)); depth = min(12.0, float(np.ptp(img)))
        tip = self.r0 * 1.25 ** np.round(np.log(np.maximum(radius, self.r0) / self.r0) / math.log(1.25))
        return {"tip_radius_per_line": radius.astype(np.float32), "surface": (erode_rows(img, tip, self.pitch, depth, self.alpha) if depth > 0 else img).astype(np.float32)}
