"""PhyStream-3.10: Strictly causal online AFM tip-degradation detector.

Implements the Challenge 3.10 streaming contract:
    detector = PhyStreamDetector(scan_info)
    p_deg, class_probs = detector.step(y, row_trace, row_retrace)
    outputs = detector.finalize()

Pure NumPy/SciPy inference from `.npz` weights (no pickles, no PyTorch at runtime).
Deterministic and strictly causal (passes `score.py` replay intervention audit).
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

_SRC_DIR = Path(__file__).resolve().parent
_ROOT = _SRC_DIR.parent
_PKG_CODE = _ROOT / "dl/pkg/code"
if str(_SRC_DIR) not in sys.path:
    sys.path.insert(0, str(_SRC_DIR))
if str(_PKG_CODE) not in sys.path:
    sys.path.insert(0, str(_PKG_CODE))

from envelope import CausalEnvelopeTracker
from evaluation.baseline import erode_rows, isotonic_increasing, level_image
from features import CausalFeatureStream, N_SUSTAINED_RAW

WARMUP = 48
IDX_D0 = (0, 1, 2, 3, 4, 5, 6, 7, 8, 15, 16, 19)
IDX_D1 = (9, 10, 11, 12, 13, 14, 15, 17, 18)
DEFAULT_WEIGHTS = _ROOT / "models/phystream_final.npz"

_WEIGHT_CACHE: dict[str, dict] = {}


def _load_weights(path: Path | str) -> dict:
    key = str(Path(path).resolve())
    if key not in _WEIGHT_CACHE:
        with np.load(key, allow_pickle=False) as z:
            _WEIGHT_CACHE[key] = {k: z[k].copy() for k in z.files}
    return _WEIGHT_CACHE[key]


def _mlp_forward_1d(x: np.ndarray, w: dict, prefix: str) -> np.ndarray:
    xn = (x.astype(np.float32) - w[f"{prefix}_mu"]) / w[f"{prefix}_sd"]
    h1 = xn @ w[f"{prefix}_W1"].T + w[f"{prefix}_b1"]
    h1 = h1 / (1.0 + np.exp(-np.clip(h1, -40.0, 40.0)))
    h2 = h1 @ w[f"{prefix}_W2"].T + w[f"{prefix}_b2"]
    h2 = h2 / (1.0 + np.exp(-np.clip(h2, -40.0, 40.0)))
    return h2 @ w[f"{prefix}_W3"].T + w[f"{prefix}_b3"]


def _build_class_features_causal(
    ab: np.ndarray,
    sr: np.ndarray,
    su_med_hist: np.ndarray,
    s_d0: np.ndarray,
    s_d1: np.ndarray,
    s_su_sm: np.ndarray,
    w: dict,
    y_end: int,
) -> np.ndarray:
    y1 = y_end + 1
    d0_m, d0_s = float(w["norm_d0_m"]), float(w["norm_d0_s"])
    d1_m, d1_s = float(w["norm_d1_m"]), float(w["norm_d1_s"])
    su_m, su_s = float(w["norm_su_m"]), float(w["norm_su_s"])

    z0 = (s_d0[WARMUP:y1] - d0_m) / d0_s
    z1 = (s_d1[WARMUP:y1] - d1_m) / d1_s
    zs = (s_su_sm[WARMUP:y1] - su_m) / su_s
    zab = np.maximum(z0, z1)

    pk_d0 = float(z0.max())
    pk_d1 = float(z1.max())
    pk_ab = float(zab.max())
    pk_su = float(zs.max())
    t_ab = WARMUP + int(np.argmax(zab))
    t_su_peak = WARMUP + int(np.argmax(zs))
    hits_su = np.flatnonzero(zs >= 0.0)
    t_su_first = WARMUP + int(hits_su[0]) if hits_su.size else y_end

    if pk_ab >= 0.5:
        t_est = t_ab
    elif hits_su.size:
        t_est = max(WARMUP, t_su_first - 16)
    else:
        t_est = max(WARMUP, y_end - 128)
    t_est = min(t_est, max(WARMUP, y_end - 16))

    w_lo, w_hi = max(WARMUP, t_ab - 2), min(y1, t_ab + 3)
    lip_max = float(ab[w_lo:w_hi, 0].max())
    seam_ex_z = float(ab[w_lo:w_hi, 10].max())
    seam_ex_frac = float(ab[w_lo:w_hi, 14].max())
    blk_diff = float(ab[w_lo:w_hi, 12].max())
    pitch5 = float(ab[0, 15])

    pre_end = max(WARMUP, min(t_est - 8, 96))
    pre_sr = np.median(sr[4:pre_end], axis=0)
    post_sr_slice = sr[t_est:y1]
    post_sr_med = np.median(post_sr_slice, axis=0)
    post_sr_q85 = np.quantile(post_sr_slice, 0.85, axis=0)
    delta_sr = post_sr_med - pre_sr

    n_post = post_sr_slice.shape[0]
    if n_post >= 24:
        first_q = np.median(post_sr_slice[:n_post // 3], axis=0)
        last_q = np.median(post_sr_slice[2 * n_post // 3:], axis=0)
        ramp_logr = float(last_q[6] - first_q[6])
        ramp_res1 = float(last_q[1] - first_q[1])
        ramp_res3 = float(last_q[3] - first_q[3])
        early_post = np.median(post_sr_slice[:min(24, n_post)], axis=0)
        step_logr = float(early_post[6] - pre_sr[6])
        step_res1 = float(early_post[1] - pre_sr[1])
    else:
        ramp_logr = ramp_res1 = ramp_res3 = step_logr = step_res1 = 0.0

    su_post_med = np.median(su_med_hist[t_est:y1], axis=0)

    vec = np.concatenate([
        np.array([
            pk_d0, pk_d1, pk_ab, pk_su,
            pk_ab - pk_su,
            (t_su_first - t_ab) / 200.0,
            (t_su_peak - t_est) / 200.0,
            lip_max, seam_ex_z, seam_ex_frac, blk_diff, pitch5,
            ramp_logr, ramp_res1, ramp_res3, step_logr, step_res1,
            abs(delta_sr[18]), abs(delta_sr[19]),
            float(np.max(np.abs(post_sr_slice[:, 18] - pre_sr[18]))),
            float(np.max(np.abs(post_sr_slice[:, 19] - pre_sr[19]))),
        ], dtype=np.float64),
        delta_sr[[0, 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]],
        post_sr_q85[[20, 21, 22, 23, 24, 25, 26]],
        su_post_med[[0, 2, 4, 6, 9, 13, 15, 18, 19, 20, 21, 24, 25]],
    ])
    return np.nan_to_num(vec, nan=0.0, posinf=15.0, neginf=-15.0).astype(np.float32)


def _build_radius_features_postscan(sr_scan: np.ndarray, pitch5: float, pre_end: int) -> np.ndarray:
    ny, d = sr_scan.shape
    kernel = np.ones(25, dtype=np.float64) / 25.0
    sm = np.empty_like(sr_scan, dtype=np.float64)
    for j in range(d):
        sm[:, j] = np.convolve(np.pad(sr_scan[:, j], 12, mode="edge"), kernel, mode="valid")
    pre = np.median(sr_scan[4:max(32, pre_end)], axis=0)
    diff = sm - pre[None, :]
    cols = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 24, 25]
    pitch_col = np.full((ny, 1), pitch5, dtype=np.float64)
    feats = np.concatenate([sm[:, cols], diff[:, cols], pitch_col], axis=1)
    return np.nan_to_num(feats, nan=0.0, posinf=15.0, neginf=-15.0).astype(np.float32)


class PhyStreamDetector:
    """Strictly causal streaming detector for Challenge 3.10."""

    def __init__(self, scan_info: dict, weights_path: Path | str = DEFAULT_WEIGHTS):
        self.w = _load_weights(weights_path)
        self.pitch = float(scan_info["pixel_size_nm"])
        self.r0 = float(scan_info.get("nominal_R0_nm", 2.0))
        self.alpha = float(scan_info.get("nominal_alpha_deg", 15.0))
        self.ny = int(scan_info.get("n_lines", 1024))
        self.nx = int(scan_info.get("n_columns", 1024))

        self.stream = CausalFeatureStream(scan_info)
        self.env_tracker = CausalEnvelopeTracker()
        self.use_cusum = bool(int(self.w["sust_mode_cusum"]))
        self.cusum_drift = float(self.w["norm_cusum_drift"])
        self.d0_m, self.d0_s = float(self.w["norm_d0_m"]), float(self.w["norm_d0_s"])
        self.d1_m, self.d1_s = float(self.w["norm_d1_m"]), float(self.w["norm_d1_s"])
        self.su_m, self.su_s = float(self.w["norm_su_m"]), float(self.w["norm_su_s"])
        self.tau_recon = float(self.w.get("tau_recon", 0.70))

        self.trace = []
        self.retrace = []
        self.s_d0 = np.full(self.ny, -20.0, dtype=np.float64)
        self.s_d1 = np.full(self.ny, -20.0, dtype=np.float64)
        self.s_su = np.full(self.ny, -20.0, dtype=np.float64)
        self.s_su_sm = np.zeros(self.ny, dtype=np.float64)
        self.p_deg_hist = np.zeros(self.ny, dtype=np.float64)
        self.su_med_hist = np.zeros((self.ny, N_SUSTAINED_RAW), dtype=np.float32)

        self._prev_ab = np.zeros(20, dtype=np.float64)
        self._cond_probs = np.full(4, 0.25, dtype=np.float64)
        self._last_y = -1

    def step(self, y: int, row_trace: np.ndarray, row_retrace: np.ndarray):
        if y != self._last_y + 1:
            raise ValueError("lines must arrive in order, starting at 0")
        self._last_y = y

        self.trace.append(np.array(row_trace, dtype=np.float32))
        self.retrace.append(np.array(row_retrace, dtype=np.float32))

        ab, su = self.stream.step(y, row_trace, row_retrace)
        self.su_med_hist[y] = su[N_SUSTAINED_RAW:2 * N_SUSTAINED_RAW].astype(np.float32)

        # Build Delay-0, Delay-1, and Sustained input vectors causally
        x_d0 = ab[list(IDX_D0)].astype(np.float32)
        x_d1 = np.empty(len(IDX_D1) + 2, dtype=np.float32)
        x_d1[:len(IDX_D1)] = ab[list(IDX_D1)]
        x_d1[len(IDX_D1)] = float(self._prev_ab[0]) if y >= 1 else 0.0
        x_d1[len(IDX_D1) + 1] = float(self._prev_ab[6]) if y >= 1 else 0.0

        sr_y = self.stream.sust_raw[y]
        env_y = self.env_tracker.step(sr_y)
        ctx = np.array([
            ab[15], sr_y[7], sr_y[16], sr_y[20],
            max(-5.0, min(10.0, sr_y[21] / 10.0)), sr_y[18], sr_y[19],
        ], dtype=np.float32)
        x_su = np.concatenate([su.astype(np.float32), env_y, ctx])

        sd0 = float(_mlp_forward_1d(x_d0, self.w, "d0")[0])
        sd1 = float(_mlp_forward_1d(x_d1, self.w, "d1")[0])
        ssu = float(_mlp_forward_1d(x_su, self.w, "su")[0])

        self.s_d0[y] = sd0
        self.s_d1[y] = sd1
        self.s_su[y] = ssu

        if self.use_cusum:
            if y < WARMUP:
                self.s_su_sm[y] = 0.0
            else:
                self.s_su_sm[y] = max(0.0, self.s_su_sm[y - 1] + (ssu - self.cusum_drift))
        else:
            if y == 0:
                self.s_su_sm[y] = ssu
            else:
                self.s_su_sm[y] = 0.75 * self.s_su_sm[y - 1] + 0.25 * ssu

        if y < WARMUP:
            p_deg = 0.0
        else:
            z0 = (sd0 - self.d0_m) / self.d0_s
            z1 = (sd1 - self.d1_m) / self.d1_s
            zs = (self.s_su_sm[y] - self.su_m) / self.su_s
            comb = max(z0, z1, zs)
            p_deg = 1.0 / (1.0 + math.exp(-max(-30.0, min(30.0, comb))))

        self.p_deg_hist[y] = p_deg

        # Update causal 4-class conditional probabilities periodically and on the last line
        if y >= WARMUP + 16 and ((y & 15) == 0 or y == self.ny - 1):
            cfeat = _build_class_features_causal(
                self.stream.abrupt_hist, self.stream.sust_raw, self.su_med_hist,
                self.s_d0, self.s_d1, self.s_su_sm, self.w, y,
            )
            logits = _mlp_forward_1d(cfeat, self.w, "cls").astype(np.float64)
            logits -= logits.max()
            ex = np.exp(logits)
            self._cond_probs = ex / ex.sum()

        class_probs = np.empty(5, dtype=np.float64)
        class_probs[0] = 1.0 - p_deg
        class_probs[1:] = p_deg * self._cond_probs

        self._prev_ab = ab.copy()
        return p_deg, class_probs

    def finalize(self):
        n = len(self.trace)
        radius = np.full(n, self.r0, dtype=np.float64)

        hits = np.flatnonzero(self.p_deg_hist[:n] >= self.tau_recon)
        if hits.size > 0:
            trig = int(hits[0])
            pred_cls = 1 + int(np.argmax(self._cond_probs))
            if pred_cls == 1:
                peak_su = float(self.s_su_sm[WARMUP:n].max())
                back = np.flatnonzero(self.s_su_sm[WARMUP:trig + 1] >= 0.2 * peak_su)
                y_hat = WARMUP + int(back[0]) if back.size else trig
            else:
                y_hat = trig
            rf = _build_radius_features_postscan(
                self.stream.sust_raw[:n], float(self.stream.abrupt_hist[0, 15]),
                pre_end=max(40, y_hat - 8),
            )
            log_r = _mlp_forward_1d(rf, self.w, "rad").squeeze(-1)
            r_raw = np.clip(self.r0 * np.exp(np.clip(log_r, 0.0, 3.2)), self.r0, 45.0)
            if pred_cls == 2:
                radius[y_hat:] = float(np.median(r_raw[y_hat:]))
            elif pred_cls in (1, 4):
                radius[y_hat:] = isotonic_increasing(r_raw[y_hat:])
            else:
                # Double tip keeps nominal main-apex radius
                radius[y_hat:] = self.r0

        image = level_image(np.array(self.trace), np.array(self.retrace))
        tip = self.r0 * 1.25 ** np.round(np.log(np.maximum(radius, self.r0) / self.r0) / math.log(1.25))
        depth = min(12.0, float(np.ptp(image)))
        surface = erode_rows(image, tip, self.pitch, depth, self.alpha) if depth > 0 else image
        return {
            "tip_radius_per_line": radius.astype(np.float32),
            "surface": surface.astype(np.float32),
        }
