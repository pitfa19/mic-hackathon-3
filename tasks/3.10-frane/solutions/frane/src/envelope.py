"""Strictly causal gap-immune quantile-envelope tracker for sustained tip degradation.

Shared by both offline training (`work/train_models.py`) and online streaming
(`src/detector.py`) to guarantee bit-for-bit identical causal features.
"""
from __future__ import annotations

from collections import deque
import numpy as np

N_ENVELOPE = 12
WINDOWS = (48, 84)
# Channels in sust_raw where a DROP indicates tip blunting / rounding:
# 1: open1 (6-8nm), 3: open3 (16-20nm), 9: dx2c (-d2z/dx2), 12: dy2c (-d2z/dy2), 13: fft_hm
DROP_COLS = (1, 3, 9, 12, 13)


class CausalEnvelopeTracker:
    """Computes 12 strictly causal one-sided quantile-envelope degradation shifts."""

    def __init__(self):
        self.sharp_bufs = [deque(maxlen=w) for w in WINDOWS]
        self.feat_bufs = [deque(maxlen=w) for w in WINDOWS]
        self.short_logr = [[] for _ in WINDOWS]
        self.hist_logr = [[] for _ in WINDOWS]
        self.short_drop = [[] for _ in WINDOWS]
        self.hist_drop = [[] for _ in WINDOWS]
        self._last_out = np.zeros(N_ENVELOPE, dtype=np.float32)
        self._y = 0

    def step(self, sr_y: np.ndarray) -> np.ndarray:
        """Update with sust_raw[y] (27,) and return 12-dim causal envelope shifts."""
        y = self._y
        self._y += 1
        has_sharp = sr_y[7] > 0.5
        has_feat = (sr_y[16] > 0.005) or has_sharp
        drop_vals = np.array([sr_y[c] for c in DROP_COLS], dtype=np.float64)

        for wi, w in enumerate(WINDOWS):
            if has_sharp:
                self.sharp_bufs[wi].append(float(sr_y[6]))
            if has_feat:
                self.feat_bufs[wi].append(drop_vals)

        # Refresh quantiles every 4 lines (still 100% causal and deterministic; <2ms/scan!)
        if y >= 24 and (y & 3) == 0:
            out = np.zeros(N_ENVELOPE, dtype=np.float32)
            for wi, w in enumerate(WINDOWS):
                base = wi * 6
                # 1. Masked apparent_log_radius rise (q25 recent vs lagged q90 history)
                if len(self.sharp_bufs[wi]) >= w // 2:
                    s_lr = float(np.quantile(self.sharp_bufs[wi], 0.25))
                else:
                    s_lr = float("nan")
                self.short_logr[wi].append(s_lr)
                lag_steps = w // 4
                if len(self.short_logr[wi]) > lag_steps:
                    old = self.short_logr[wi][-1 - lag_steps]
                    if np.isfinite(old):
                        self.hist_logr[wi].append(old)
                if len(self.hist_logr[wi]) >= max(6, lag_steps // 2) and np.isfinite(s_lr):
                    ref_lr = float(np.quantile(self.hist_logr[wi], 0.90))
                    out[base] = max(0.0, s_lr - ref_lr)

                # 2. Five sharpness/opening/curvature/FFT drop envelopes (q75 recent vs lagged q15 history)
                if len(self.feat_bufs[wi]) >= w // 2:
                    arr = np.asarray(self.feat_bufs[wi], dtype=np.float64)
                    s_dr = np.quantile(arr, 0.75, axis=0)
                else:
                    s_dr = None
                self.short_drop[wi].append(s_dr)
                if len(self.short_drop[wi]) > lag_steps:
                    old_d = self.short_drop[wi][-1 - lag_steps]
                    if old_d is not None:
                        self.hist_drop[wi].append(old_d)
                if len(self.hist_drop[wi]) >= max(6, lag_steps // 2) and s_dr is not None:
                    h_arr = np.asarray(self.hist_drop[wi], dtype=np.float64)
                    ref_dr = np.quantile(h_arr, 0.15, axis=0)
                    iqr_dr = np.maximum(np.quantile(h_arr, 0.75, axis=0) - np.quantile(h_arr, 0.25, axis=0), 0.15)
                    drop = np.clip(np.maximum(0.0, (ref_dr - s_dr) / iqr_dr), 0.0, 15.0)
                    out[base + 1:base + 6] = drop.astype(np.float32)
            self._last_out = out
        return self._last_out.copy()


def compute_envelope_batch(sr_batch: np.ndarray) -> np.ndarray:
    """Compute (N, ny, 12) causal envelope features for a batch of scans."""
    n, ny, _ = sr_batch.shape
    out = np.empty((n, ny, N_ENVELOPE), dtype=np.float32)
    for i in range(n):
        tr = CausalEnvelopeTracker()
        for y in range(ny):
            out[i, y] = tr.step(sr_batch[i, y])
    return out
