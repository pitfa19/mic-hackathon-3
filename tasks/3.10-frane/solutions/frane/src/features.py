"""Strictly causal, streaming per-line AFM feature extractor for Challenge 3.10.

All computations at line y depend ONLY on lines 0..y (and scan_info).
Pure NumPy/SciPy, deterministic, fast (~0.9s per 1024x1024 scan on 1 CPU core).
"""
from __future__ import annotations

import math
from typing import Tuple

import numpy as np
from scipy.ndimage import grey_dilation, grey_erosion, maximum_filter1d

RADII_1NM = (3.0, 6.0, 10.0, 16.0, 26.0, 42.0)
RADII_5NM = (4.0, 8.0, 13.0, 20.0, 30.0, 45.0)

N_ABRUPT = 20
N_SUSTAINED_RAW = 27
N_SUSTAINED_SHIFT = N_SUSTAINED_RAW * 4


def _cap_profile(radius_nm: float, step_nm: float, fraction: float = 0.6) -> np.ndarray:
    half = max(1, int(fraction * radius_nm / step_nm))
    x = np.arange(-half, half + 1, dtype=np.float64) * float(step_nm)
    return -(radius_nm - np.sqrt(np.maximum(radius_nm * radius_nm - x * x, 0.0)))


def _upsample_2x(z: np.ndarray) -> np.ndarray:
    """Fast Catmull-Rom 2x upsampling for 5 nm/px lines (2.5 nm step)."""
    n = z.size
    out = np.empty(2 * n - 1, dtype=np.float64)
    out[0::2] = z
    p0 = np.empty(n - 1, dtype=np.float64)
    p3 = np.empty(n - 1, dtype=np.float64)
    p0[0] = 2.0 * z[0] - z[1]
    p0[1:] = z[:-2]
    p3[:-1] = z[2:]
    p3[-1] = 2.0 * z[-1] - z[-2]
    out[1::2] = (-p0 + 9.0 * z[:-1] + 9.0 * z[1:] - p3) * 0.0625
    return out


def _opening_1d_fast(z: np.ndarray, cap: np.ndarray) -> np.ndarray:
    eroded = grey_erosion(z, structure=cap, mode="constant", cval=np.inf)
    return grey_dilation(eroded, structure=cap[::-1], mode="constant", cval=-np.inf)


def _fast_q(arr: np.ndarray, q_frac: float) -> float:
    """Fast deterministic order statistic (avoids np.percentile Python overhead)."""
    n = arr.size
    k = min(n - 1, max(0, int(q_frac * (n - 1))))
    return float(np.partition(arr, k)[k])


class CausalFeatureStream:
    """Line-by-line causal feature extractor for one AFM scan."""

    def __init__(self, scan_info: dict):
        self.pitch = float(scan_info["pixel_size_nm"])
        self.r0 = float(scan_info.get("nominal_R0_nm", 2.0))
        self.alpha = float(scan_info.get("nominal_alpha_deg", 15.0))
        self.ny = int(scan_info.get("n_lines", 1024))
        self.nx = int(scan_info.get("n_columns", 1024))
        self.lip_bound = self.pitch / math.tan(math.radians(self.alpha))

        # Precompute 1D spherical caps
        if self.pitch >= 3.0:
            self.up_2x = True
            self.work_step = self.pitch / 2.0
            self.radii = RADII_5NM
        else:
            self.up_2x = False
            self.work_step = self.pitch
            self.radii = RADII_1NM
        self.log_radii = np.log(np.array(self.radii, dtype=np.float64))
        self.caps = tuple(_cap_profile(r, self.work_step) for r in self.radii)

        # Precompute 1D FFT frequency band masks
        freqs = np.fft.rfftfreq(self.nx, d=self.pitch)
        self.fft_high = freqs >= (1.0 / 18.0)
        self.fft_mid = (freqs >= (1.0 / 120.0)) & (freqs < (1.0 / 18.0))
        self.fft_low = (freqs >= (1.0 / 450.0)) & (freqs < (1.0 / 120.0))
        if not self.fft_high.any():
            self.fft_high = freqs >= (1.0 / (4.0 * self.pitch))

        # Precompute 2D FFT autocorrelation annulus masks for (48, nx) strip padded to (64, nx)
        self.strip_h = 48
        self.fft_h = 64
        self.fft_w = self.nx
        max_lag_y = min(24, int(math.ceil(48.0 / self.pitch)))
        max_lag_x = min(64, int(math.ceil(48.0 / self.pitch)))
        self.y_idx = np.arange(-max_lag_y, max_lag_y + 1) % self.fft_h
        self.x_idx = np.arange(-max_lag_x, max_lag_x + 1) % self.fft_w
        yy = np.arange(-max_lag_y, max_lag_y + 1, dtype=np.float64)[:, None] * self.pitch
        xx = np.arange(-max_lag_x, max_lag_x + 1, dtype=np.float64)[None, :] * self.pitch
        rr = np.hypot(xx, yy)
        r_min = max(4.5, 1.4 * self.pitch)
        self.mask_annulus = (rr >= r_min) & (rr <= 48.0)
        self.mask_r_low = (rr >= max(3.0, self.pitch)) & (rr <= 16.0)
        self.mask_r_mid = (rr > 16.0) & (rr <= 48.0)

        # 1D echo lags
        self.lag1d_lo = max(2, int(round(4.5 / self.pitch)))
        self.lag1d_hi = min(80, int(round(48.0 / self.pitch)))

        # Existing-feature dilation radius (~18 nm half-width)
        self.exist_dil_size = max(5, 2 * int(round(18.0 / self.pitch)) + 1)

        # Rolling causal buffers
        self.y_count = 0
        self.prev_tr = None
        self.prev_rt = None
        self.prev_z = None
        self.prev_z_rel = None
        self.prev2_z_rel = None
        self.prev_sig = 0.05
        self.prev2_sig = 0.05
        self.prev_dz = None
        self.prev2_dz = None
        self.prev_dtr = None
        self.prev_drt = None
        self.prev_tr_rt_mean = 0.0

        # Circular buffers for 2D echo (raw height + gradient-edge magnitude)
        self.z_buf = np.zeros((self.strip_h, self.nx), dtype=np.float32)
        self.edge_buf = np.zeros((self.strip_h, self.nx), dtype=np.float32)

        # Causal histories for abrupt normalization
        self.hist_pos_e = []
        self.hist_neg_e = []
        self.hist_pos_ex = []
        self.hist_neg_ex = []
        self.hist_neg_q995 = []
        self.hist_sp_net = []
        self.hist_sn_sum = []
        self.hist_sp_ex_net = []
        self.hist_sn_ex_sum = []
        self.hist_seam_neg_max = []

        # 2D & 1D echo causal references
        self.ac2d_z_ref_sum = None
        self.ac2d_e_ref_sum = None
        self.ac2d_ref_cnt = 0
        self.ac2d_last = (0.0, 0.0, 0.0, 0.0, 0.0, 0.0)
        self.ac1d_ref_sum = None
        self.ac1d_ref_cnt = 0

        # History of raw sustained & abrupt features
        self.sust_raw = np.zeros((self.ny, N_SUSTAINED_RAW), dtype=np.float64)
        self.abrupt_hist = np.zeros((self.ny, N_ABRUPT), dtype=np.float64)
        self.sig_hist = np.zeros(self.ny, dtype=np.float64)

        # EWMA trackers for sustained features (spans 12, 32, 64)
        self.ewma12 = np.zeros(N_SUSTAINED_RAW, dtype=np.float64)
        self.ewma32 = np.zeros(N_SUSTAINED_RAW, dtype=np.float64)
        self.ewma64 = np.zeros(N_SUSTAINED_RAW, dtype=np.float64)

        # Cached causal reference statistics (recomputed every 8 lines for speed)
        self._ab_scales0 = (1.0, 1.0, 0.5)
        self._ab_scales1 = (1.0, 1.0, 0.5)
        self._ref_med = np.zeros(N_SUSTAINED_RAW, dtype=np.float64)
        self._lag_med = np.zeros(N_SUSTAINED_RAW, dtype=np.float64)
        self._ref_scale = np.ones(N_SUSTAINED_RAW, dtype=np.float64)

    def _ac2d_patch(self, buf: np.ndarray, idx: np.ndarray) -> np.ndarray | None:
        strip = buf[idx].astype(np.float64)
        s = strip - np.mean(strip, axis=1, keepdims=True)
        s -= np.mean(s, axis=0, keepdims=True)
        norm = float(np.sum(s * s))
        if norm < 1e-8:
            return None
        F = np.fft.rfft2(s, s=(self.fft_h, self.fft_w))
        ac_full = np.fft.irfft2(F * np.conj(F), s=(self.fft_h, self.fft_w)) / norm
        return ac_full[np.ix_(self.y_idx, self.x_idx)]

    def _compute_ac2d(self, y: int) -> Tuple[float, float, float, float, float, float]:
        idx = np.arange(y - self.strip_h + 1, y + 1) % self.strip_h
        pz = self._ac2d_patch(self.z_buf, idx)
        pe = self._ac2d_patch(self.edge_buf, idx)
        if pz is None or pe is None:
            return (0.0, 0.0, 0.0, 0.0, 0.0, 0.0)
        if self.ac2d_ref_cnt == 0:
            self.ac2d_z_ref_sum = pz.copy()
            self.ac2d_e_ref_sum = pe.copy()
            self.ac2d_ref_cnt = 1
            return (0.0, 0.0, 0.0, 0.0, 0.0, 0.0)

        diff_z = pz - (self.ac2d_z_ref_sum / self.ac2d_ref_cnt)
        diff_e = pe - (self.ac2d_e_ref_sum / self.ac2d_ref_cnt)

        # Edge-map ghost echo (razor-sharp for double tips at ANY angle!)
        ann_e = diff_e[self.mask_annulus]
        e_max = float(np.max(ann_e))
        e_med = float(np.median(ann_e))
        e_mad = float(np.median(np.abs(ann_e - e_med))) + 1e-3
        e_peak_z = (e_max - e_med) / (1.4826 * e_mad)

        # Height-map ghost echo + broadening
        ann_z = diff_z[self.mask_annulus]
        z_max = float(np.max(ann_z))
        z_med = float(np.median(ann_z))
        z_mad = float(np.median(np.abs(ann_z - z_med))) + 1e-3
        z_peak_z = (z_max - z_med) / (1.4826 * z_mad)

        r_low = float(np.mean(diff_z[self.mask_r_low]))
        r_mid = float(np.mean(diff_z[self.mask_r_mid]))

        if y <= 96:
            self.ac2d_z_ref_sum += pz
            self.ac2d_e_ref_sum += pe
            self.ac2d_ref_cnt += 1
        return (e_max, e_peak_z, z_max, z_peak_z, r_low, r_mid)

    def step(self, y: int, row_trace: np.ndarray, row_retrace: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        """Process line y causally; return (abrupt_vec[20], sustained_shift_vec[108])."""
        tr = np.asarray(row_trace, dtype=np.float64)
        rt = np.asarray(row_retrace, dtype=np.float64)
        diff_tr = tr - rt
        off = float(np.median(diff_tr))
        sig = max(1.4826 * float(np.median(np.abs(diff_tr - off))) / math.sqrt(2.0), 0.005)
        z = np.minimum(tr, rt + off)
        z_med = float(np.median(z))
        z_rel = z - z_med
        self.sig_hist[y] = sig
        self.z_buf[y % self.strip_h] = z_rel.astype(np.float32)

        tr_rt_mean = float(np.mean(np.abs(diff_tr - off)))

        # =====================================================================
        # 1. ABRUPT-ONSET FEATURES (delay 0 and delay 1)
        # =====================================================================
        ab = np.zeros(N_ABRUPT, dtype=np.float64)
        ab[15] = 1.0 if self.pitch >= 3.0 else 0.0

        dz = None
        dtr = None
        drt = None
        if y >= 1:
            dz = z - self.prev_z
            dz -= float(np.median(dz))
            dtr = tr - self.prev_tr
            dtr -= float(np.median(dtr))
            drt = rt - self.prev_rt
            drt -= float(np.median(drt))

            dz_pos = np.maximum(0.0, np.minimum(dtr, drt))
            dz_neg = np.maximum(0.0, np.minimum(-dtr, -drt))
            sig_p = math.hypot(sig, self.prev_sig)

            # Delay-0 Villarrubia Lipschitz excess
            lip_raw = dz_pos - self.lip_bound - 5.0 * sig_p
            ab[0] = max(-4.0, float(np.max(lip_raw)) / self.pitch)
            lip_ex = np.maximum(0.0, dz_pos - self.lip_bound - 4.5 * sig_p)
            ab[1] = math.log1p(float(np.sum(lip_ex)) / self.pitch)
            ab[2] = math.log1p(float(np.count_nonzero(lip_ex > 0.0)))
            q995_pos = _fast_q(dz_pos, 0.995)
            q995_neg = _fast_q(dz_neg, 0.995)
            ab[3] = max(-4.0, (q995_pos - self.lip_bound) / self.pitch)
            ab[4] = max(-20.0, min(100.0, (float(np.max(dz_pos)) - self.lip_bound) / max(sig_p, 0.02)))

            # Delay-0 One-sided asymmetry & existing-feature masked jump
            thr0 = max(0.12, 4.0 * sig_p)
            pos_e = float(np.sum(np.maximum(0.0, dz_pos - thr0)))
            neg_e = float(np.sum(np.maximum(0.0, dz_neg - thr0)))

            feat_prev = np.abs(self.prev_z_rel) > max(3.5 * self.prev_sig, 0.25)
            feat_mask_prev = maximum_filter1d(feat_prev, size=self.exist_dil_size)
            pos_ex = float(np.sum(np.maximum(0.0, dz_pos - thr0)[feat_mask_prev]))
            neg_ex = float(np.sum(np.maximum(0.0, dz_neg - thr0)[feat_mask_prev]))

            if len(self.hist_pos_e) >= 24:
                if len(self.hist_pos_e) == 24 or (y & 7) == 0:
                    null_e = np.array(self.hist_pos_e[4:] + self.hist_neg_e[4:], dtype=np.float64)
                    null_ex = np.array(self.hist_pos_ex[4:] + self.hist_neg_ex[4:], dtype=np.float64)
                    neg_q = np.array(self.hist_neg_q995[4:], dtype=np.float64)
                    self._ab_scales0 = (_fast_q(null_e, 0.98), _fast_q(null_ex, 0.98), _fast_q(neg_q, 0.98))
                sc_e = max(self._ab_scales0[0], 8.0 * sig_p, 0.5)
                ab[5] = math.log1p(max(0.0, pos_e - 1.5 * neg_e) / sc_e)

                sc_ex = max(self._ab_scales0[1], 8.0 * sig_p, 0.5)
                ab[6] = math.log1p(max(0.0, pos_ex - 1.5 * neg_ex) / sc_ex)

                sc_q = max(self._ab_scales0[2], 5.0 * sig_p, 0.2)
                ab[7] = max(0.0, (q995_pos - q995_neg) / sc_q)

            blk_thr = max(0.3, 6.0 * sig_p)
            n_bp = int(np.sum(dz_pos.reshape(16, -1).max(axis=1) > blk_thr))
            n_bn = int(np.sum(dz_neg.reshape(16, -1).max(axis=1) > blk_thr))
            ab[8] = (n_bp - n_bn) / 16.0
            ab[16] = min(20.0, abs(tr_rt_mean - self.prev_tr_rt_mean) / max(sig, 0.02))
            ab[19] = math.log1p(pos_ex / max(neg_ex + 8.0 * sig_p, 0.5))

            self.hist_pos_e.append(pos_e)
            self.hist_neg_e.append(neg_e)
            self.hist_pos_ex.append(pos_ex)
            self.hist_neg_ex.append(neg_ex)
            self.hist_neg_q995.append(q995_neg)

        # Delay-1 Causal 3-point step-seam (step at y-1, confirmed by line y)
        if y >= 3:
            d_prev = self.prev2_dz
            d_jump = self.prev_dz
            d_next = dz
            u1 = d_jump - d_prev
            u2 = d_jump - d_next
            persist_p = u1 + (d_next - d_prev)
            seam_pos = np.maximum(0.0, np.minimum(np.minimum(u1, u2), persist_p))
            agree_pos = (self.prev_dtr > 0.0) & (self.prev_drt > 0.0)
            seam_pos = np.where(agree_pos, seam_pos, 0.0)

            v1 = -d_jump + d_prev
            v2 = -d_jump + d_next
            persist_n = v1 + (-d_next + d_prev)
            seam_neg = np.maximum(0.0, np.minimum(np.minimum(v1, v2), persist_n))
            agree_neg = (self.prev_dtr < 0.0) & (self.prev_drt < 0.0)
            seam_neg = np.where(agree_neg, seam_neg, 0.0)

            sig_s = self.prev_sig
            thr_s = max(0.15, 4.5 * sig_s)
            sp_excess = np.maximum(0.0, seam_pos - thr_s)
            sn_excess = np.maximum(0.0, seam_neg - thr_s)
            sp_sum = float(np.sum(sp_excess))
            sn_sum = float(np.sum(sn_excess))
            sp_net = max(0.0, sp_sum - 1.5 * sn_sum)

            feat_prev2 = np.abs(self.prev2_z_rel) > max(3.5 * self.prev2_sig, 0.25)
            feat_mask_prev2 = maximum_filter1d(feat_prev2, size=self.exist_dil_size)
            sp_ex_sum = float(np.sum(sp_excess[feat_mask_prev2]))
            sn_ex_sum = float(np.sum(sn_excess[feat_mask_prev2]))
            sp_ex_net = max(0.0, sp_ex_sum - 1.5 * sn_ex_sum)

            sp_max = float(np.max(seam_pos))
            sn_max = float(np.max(seam_neg))

            if len(self.hist_sp_net) >= 24:
                if len(self.hist_sp_net) == 24 or (y & 7) == 0:
                    null_s = np.array(self.hist_sp_net[4:] + self.hist_sn_sum[4:], dtype=np.float64)
                    null_sx = np.array(self.hist_sp_ex_net[4:] + self.hist_sn_ex_sum[4:], dtype=np.float64)
                    neg_sm = np.array(self.hist_seam_neg_max[4:], dtype=np.float64)
                    self._ab_scales1 = (_fast_q(null_s, 0.98), _fast_q(null_sx, 0.98), _fast_q(neg_sm, 0.98))
                sc_s = max(self._ab_scales1[0], 8.0 * sig_s, 0.5)
                ab[9] = math.log1p(sp_net / sc_s)

                sc_sx = max(self._ab_scales1[1], 8.0 * sig_s, 0.5)
                ab[10] = math.log1p(sp_ex_net / sc_sx)

                sc_sm = max(self._ab_scales1[2], 6.0 * sig_s, 0.3)
                ab[11] = min(30.0, sp_max / sc_sm)

            blk_thr_s = max(0.3, 6.0 * sig_s)
            nb_sp = int(np.sum(seam_pos.reshape(16, -1).max(axis=1) > blk_thr_s))
            nb_sn = int(np.sum(seam_neg.reshape(16, -1).max(axis=1) > blk_thr_s))
            ab[12] = (nb_sp - nb_sn) / 16.0
            ab[13] = float(np.count_nonzero(sp_excess > 0.0)) / self.nx
            n_feat2 = max(int(np.count_nonzero(feat_mask_prev2)), 32)
            ab[14] = float(np.count_nonzero(sp_excess[feat_mask_prev2] > 0.0)) / n_feat2
            ab[17] = max(-4.0, (sp_max - self.lip_bound - 5.0 * sig_s) / self.pitch)
            ab[18] = math.log1p(sp_ex_sum / max(sn_ex_sum + 8.0 * sig_s, 0.5))

            self.hist_sp_net.append(sp_net)
            self.hist_sn_sum.append(sn_sum)
            self.hist_sp_ex_net.append(sp_ex_net)
            self.hist_sn_ex_sum.append(sn_ex_sum)
            self.hist_seam_neg_max.append(sn_max)

        self.abrupt_hist[y] = ab

        # =====================================================================
        # 2. SUSTAINED MORPHOLOGICAL, SPECTRAL, CURVATURE & 2D-ECHO FEATURES
        # =====================================================================
        sr = np.zeros(N_SUSTAINED_RAW, dtype=np.float64)

        # Multi-scale 1D grey opening residuals
        z_work = _upsample_2x(z) if self.up_2x else z
        kth = 3 * (2 if self.up_2x else 1)
        res_thr = max(5.0 * sig, 0.25)
        app_log_r = float(np.log(55.0))
        found_r = False
        prev_lvl = 0.0
        scale_res = max(4.0 * sig, 0.15)
        for i, cap in enumerate(self.caps):
            resid = z_work - _opening_1d_fast(z_work, cap)
            sr[i] = math.log1p(max(0.0, _fast_q(resid, 0.995)) / scale_res)
            lvl = float(np.partition(resid, -kth)[-kth])
            if not found_r and lvl > res_thr:
                found_r = True
                if i == 0:
                    app_log_r = float(self.log_radii[0])
                else:
                    part = (res_thr - prev_lvl) / max(lvl - prev_lvl, 1e-9)
                    app_log_r = float(self.log_radii[i - 1] + part * (self.log_radii[i] - self.log_radii[i - 1]))
            prev_lvl = max(lvl, 0.0)
        sr[6] = app_log_r
        sr[7] = 1.0 if found_r else 0.0

        # Fast-axis slope & curvature
        dx1 = np.diff(z) / self.pitch
        dx2 = np.diff(z, 2) / (self.pitch * self.pitch)
        sig_norm = max(sig / self.pitch, 0.01)
        sr[8] = math.log1p(_fast_q(np.abs(dx1), 0.99) / sig_norm)
        sr[9] = math.log1p(max(0.0, _fast_q(-dx2, 0.995)) / (sig_norm / self.pitch + 0.01))
        sr[10] = math.log1p(max(0.0, _fast_q(dx2, 0.995)) / (sig_norm / self.pitch + 0.01))

        # Edge-magnitude row for 2D ghost-echo buffer
        dx_pad = np.empty(self.nx, dtype=np.float64)
        dx_pad[:-1] = dx1
        dx_pad[-1] = dx1[-1]
        if y >= 1:
            dy_row = dz / self.pitch
            self.edge_buf[y % self.strip_h] = np.hypot(dx_pad, dy_row).astype(np.float32)
            sr[11] = math.log1p(_fast_q(np.abs(dy_row), 0.99) / sig_norm)
        else:
            self.edge_buf[y % self.strip_h] = np.abs(dx_pad).astype(np.float32)
        if y >= 2:
            d2y = (dz - self.prev_dz) / (self.pitch * self.pitch)
            sr[12] = math.log1p(max(0.0, _fast_q(-d2y, 0.995)) / (sig_norm / self.pitch + 0.01))

        # 1D FFT spectral power ratios
        z_det = z_rel - np.linspace(z_rel[0], z_rel[-1], self.nx)
        pwr = np.abs(np.fft.rfft(z_det)) ** 2
        p_hi = float(np.mean(pwr[self.fft_high])) + 1e-9
        p_md = float(np.mean(pwr[self.fft_mid])) + 1e-9
        p_lo = float(np.mean(pwr[self.fft_low])) + 1e-9
        sr[13] = math.log(p_hi / p_md)
        sr[14] = math.log(p_md / p_lo)

        # Plateau / chisel flatness & feature width
        elev = z_rel > max(4.0 * sig, 0.4)
        n_elev = int(np.count_nonzero(elev))
        if n_elev >= 8:
            sr[15] = float(np.mean(np.abs(dx_pad[elev]) < 0.08))
            transitions = int(np.count_nonzero(elev[1:] & ~elev[:-1])) + (1 if elev[0] else 0)
            sr[17] = math.log1p((n_elev * self.pitch) / max(transitions, 1))
        sr[16] = float(np.count_nonzero(np.abs(z_rel) > max(4.0 * sig, 0.4))) / self.nx

        # Directional slope asymmetry (x and y)
        p99_dx_pos = _fast_q(dx1, 0.99)
        p99_dx_neg = _fast_q(-dx1, 0.99)
        sr[18] = (p99_dx_pos - p99_dx_neg) / (max(p99_dx_pos, p99_dx_neg, 0.05))
        if y >= 1:
            p99_dy_pos = _fast_q(dz / self.pitch, 0.99)
            p99_dy_neg = _fast_q(-dz / self.pitch, 0.99)
            sr[19] = (p99_dy_pos - p99_dy_neg) / (max(p99_dy_pos, p99_dy_neg, 0.05))

        # 2D Causal Ghost-Echo (every 8 lines once 48-line strip is full)
        if y >= self.strip_h - 1 and (y % 8 == 7 or y == self.strip_h - 1):
            self.ac2d_last = self._compute_ac2d(y)
        sr[20], sr[21], sr[22], sr[23], sr[24], sr[25] = self.ac2d_last

        # 1D horizontal echo autocorrelation of convex-peak signal
        pk = np.maximum(0.0, -dx2)
        pk_norm = float(np.dot(pk, pk))
        if pk_norm > 1e-8:
            f1 = np.fft.rfft(pk, n=2048)
            ac1 = np.fft.irfft(f1 * np.conj(f1), n=2048)[self.lag1d_lo:self.lag1d_hi] / pk_norm
            if self.ac1d_ref_cnt == 0:
                self.ac1d_ref_sum = ac1.copy()
                self.ac1d_ref_cnt = 1
            else:
                sr[26] = float(np.max(ac1 - self.ac1d_ref_sum / self.ac1d_ref_cnt))
                if y <= 96:
                    self.ac1d_ref_sum += ac1
                    self.ac1d_ref_cnt += 1

        self.sust_raw[y] = sr

        # Update EWMAs causally
        if y == 0:
            self.ewma12[:] = sr
            self.ewma32[:] = sr
            self.ewma64[:] = sr
        else:
            self.ewma12 += (2.0 / 13.0) * (sr - self.ewma12)
            self.ewma32 += (2.0 / 33.0) * (sr - self.ewma32)
            self.ewma64 += (2.0 / 65.0) * (sr - self.ewma64)

        # Compute causal standardized shifts against early baseline (4..min(y-20, 96))
        # and lagged baseline (4..y-48), refreshing reference quantiles every 8 lines
        sust_shift = np.zeros(N_SUSTAINED_SHIFT, dtype=np.float64)
        if y >= 48:
            if y == 48 or (y & 7) == 0:
                ref_end_early = min(y - 20, 96)
                ref_block = self.sust_raw[4:ref_end_early]
                q25, q50, q75 = np.quantile(ref_block, (0.25, 0.5, 0.75), axis=0)
                self._ref_med = q50
                ref_iqr = q75 - q25
                if y >= 112:
                    lag_block = self.sust_raw[4:y - 48]
                    lq25, lq50, lq75 = np.quantile(lag_block, (0.25, 0.5, 0.75), axis=0)
                    self._lag_med = lq50
                    self._ref_scale = np.maximum(np.maximum(ref_iqr, lq75 - lq25), 0.15)
                else:
                    self._lag_med = q50
                    self._ref_scale = np.maximum(ref_iqr, 0.15)
            d = N_SUSTAINED_RAW
            sust_shift[0:d] = np.clip((self.ewma12 - self._ref_med) / self._ref_scale, -15.0, 15.0)
            sust_shift[d:2 * d] = np.clip((self.ewma32 - self._ref_med) / self._ref_scale, -15.0, 15.0)
            sust_shift[2 * d:3 * d] = np.clip((self.ewma64 - self._ref_med) / self._ref_scale, -15.0, 15.0)
            sust_shift[3 * d:4 * d] = np.clip((self.ewma32 - self._lag_med) / self._ref_scale, -15.0, 15.0)

        # Shift rolling pointers
        self.prev2_z_rel = self.prev_z_rel
        self.prev_z_rel = z_rel
        self.prev2_sig = self.prev_sig
        self.prev_sig = sig
        self.prev2_dz = self.prev_dz
        self.prev_dz = dz
        self.prev_dtr = dtr
        self.prev_drt = drt
        self.prev_tr = tr
        self.prev_rt = rt
        self.prev_z = z
        self.prev_tr_rt_mean = tr_rt_mean
        self.y_count += 1

        return ab, sust_shift
