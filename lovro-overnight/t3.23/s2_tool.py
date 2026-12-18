"""Challenge 3.23 S2 (GeminiSEM): in focus everywhere + height map, from images and read-backs only.

tin balls (S2-a, S2-b): the field is a flat carbon substrate carrying solid tin spheres. Depth from focus alone is
either noisy (small windows) or blurs the balls into the substrate (large windows): 700 nm RMS for the example's stack.
We use the geometry instead:
  1. coarse through-focus sweep (fast 512x384 frames) -> WD of the substrate (most of the field);
  2. a short full-resolution stack around it (step ~ DOF / 2.5), extended upwards until the largest ball's top
     (2 R) is covered;
  3. all-in-focus fusion (per-pixel sharpest frame), segmentation of the tin (Otsu x 0.85 on the fused image),
     inscribed disks from the distance transform (radius R, centre) -> spheres resting on the substrate:
     height = plane + R + sqrt(R^2 - r^2);
  4. the substrate plane from depth-from-focus: robust plane fit to (DFF height - window-averaged sphere relief);
  5. every pixel's WD = the recorded frame nearest its height (all within the depth of field).
silk paper (S2-c, S2-d): depth from focus with sub-frame (Gaussian) peak interpolation, confidence-weighted
smoothing, and a stack that covers the measured relief.
"""
import time
import numpy as np
import cv2
from scipy import ndimage as ndi
from mlm3.sem import grab, image_angle_deg
from dff import focus_measure, depth
from spheres import fuse, segment, disks, render

FIELD_MM = 1003.4


def global_sharp(im):
    im = im.astype(float); m = im.mean()
    a = (im - m) / max(m, 1e-9)
    g = np.abs(np.fft.rfft2(a * np.hanning(a.shape[0])[:, None] * np.hanning(a.shape[1])[None, :])) ** 2
    ky = np.fft.fftfreq(im.shape[0])[:, None]; kx = np.fft.rfftfreq(im.shape[1])[None, :]; k = np.hypot(kx, ky)
    floor = np.median(g[k > 0.42])
    return float(np.clip(g[(k > 0.08) & (k < 0.35)] - floor, 0, None).sum() / max(g[(k > 0.01) & (k < 0.06)].sum(), 1e-12))


def sharp_offset(st, hs, z, lo=-12.0, hi=12.0, step=0.25):
    """Offset c (um) between a height map z and the WD scale of a focus stack (frames st at heights hs): the c that
    makes the frame nearest z + c the sharpest on average (local Laplacian energy, log), on a 2x-binned grid."""
    F = []
    for f in st:
        g = f.astype(np.float32).reshape(f.shape[0] // 2, 2, f.shape[1] // 2, 2).mean((1, 3))
        g = cv2.GaussianBlur(g, (0, 0), 1.0)
        F.append(np.log(cv2.blur(cv2.Laplacian(g, cv2.CV_32F) ** 2, (15, 15)) + 1e-3))
    F = np.array(F); F -= F.max(0, keepdims=True)
    zz = z.reshape(z.shape[0] // 2, 2, z.shape[1] // 2, 2).mean((1, 3))
    cs = np.arange(lo, hi + 1e-9, step); sc = []
    for c in cs:
        k = np.abs((zz + c)[None] - np.asarray(hs)[:, None, None]).argmin(0)
        sc.append(float(np.take_along_axis(F, k[None], 0).mean()))
    return float(cs[int(np.argmax(sc))])


class S2Tool:
    def __init__(self, twin, task_cfg, dof_um, log=print, rate=3, step_frac=0.4):
        self.tw, self.T, self.dof, self.log, self.rate, self.step_frac = twin, task_cfg, dof_um, log, rate, step_frac
        self.px_um = FIELD_MM * 1e-3 / task_cfg["mag"] / 2048 * 1e6
        self.phi = image_angle_deg(twin)                   # image axes -> stage axes (deg), for the tilt stereo

    def frame(self, wd, store="2048 * 1536", rate=None):
        self.tw.Set("DP_IMAGE_STORE", store); self.tw.Execute("CMD_SCANRATE%d" % (self.rate if rate is None else rate))
        self.tw.Set("AP_WD", float(wd))
        return grab(self.tw).astype(np.float32)

    def coarse(self, WD0, lo_um, hi_um, step_um):
        hs = np.arange(lo_um, hi_um + 1e-9, step_um)
        sh = [global_sharp(self.frame(WD0 - h * 1e-6, "512 * 384", 0)) for h in hs]
        k = int(np.argmax(sh))
        if 0 < k < len(hs) - 1:
            y0, y1, y2 = np.log(sh[k - 1:k + 2]); den = y0 - 2 * y1 + y2
            off = 0.5 * (y0 - y2) / den if den < 0 else 0.0
        else:
            off = 0.0
        return float(hs[k] + np.clip(off, -0.5, 0.5) * step_um), hs, sh

    def run_tin(self, WD0):
        T = self.T
        self.tw.Set("AP_MAG", T["mag"])
        h_sub, _, _ = self.coarse(WD0, -12.0, 20.0, max(1.0, self.dof / 1.5))
        self.log("substrate (coarse) at %.2f um" % h_sub)
        step = max(0.4, self.step_frac * self.dof)
        hs = [h_sub - step, h_sub, h_sub + step]
        frames = [self.frame(WD0 - h * 1e-6) for h in hs]
        # how high do the balls go? segment the frame focused on the substrate
        m, t = segment(frames[1]); ds = disks(segment(frames[1], thr=0.85 * t)[0])
        rmax_um = max([R for _, R in ds] + [0]) * self.px_um
        top = h_sub + 1.05 * float(render(frames[1].shape, ds, self.px_um, lambda y, x: 0 * y).max())   # highest visible point
        while hs[-1] < top - 0.5 * step:
            hs.append(hs[-1] + step); frames.append(self.frame(WD0 - hs[-1] * 1e-6))
        hs = np.array(hs); st = np.array(frames)
        self.log("stack %d frames %.2f..%.2f um (largest ball R %.2f um)" % (len(hs), hs[0], hs[-1], rmax_um))
        wds = WD0 - hs * 1e-6
        # order by WD ascending for depth()
        o = np.argsort(wds); wds_s, st_s = wds[o], st[o]
        img, kf = fuse(st_s)
        m, t = segment(img); m, _ = segment(img, thr=0.85 * t); ds = disks(m)
        S = render(img.shape, ds, self.px_um, lambda y, x: 0 * y)
        wd, _, _ = depth(st_s, wds_s, 1.0, 31, "gauss")
        hdff = -(wd - WD0) * 1e6
        r0 = hdff - ndi.uniform_filter(S, 31)
        yy, xx = np.mgrid[:img.shape[0], :img.shape[1]]; sub = (slice(None, None, 4), slice(None, None, 4))
        A = np.c_[np.ones(r0[sub].size), xx[sub].ravel(), yy[sub].ravel()]; b = r0[sub].ravel()
        c, *_ = np.linalg.lstsq(A, b, rcond=None)
        for _ in range(4):
            r = b - A @ c; s = 1.4826 * np.median(np.abs(r)); ok = np.abs(r) < 2.5 * s
            c, *_ = np.linalg.lstsq(A[ok], b[ok], rcond=None)
        height = S + c[0] + c[1] * xx + c[2] * yy
        idx = np.abs(height[..., None] - hs[None, None, :]).argmin(-1)
        focus_wd = wds[idx]
        fused = np.take_along_axis(st, idx[None], 0)[0]
        # the scored field must be the last grab: re-grab nothing; the last stack frame is the task field
        return dict(height_um=height, focus_wd_m=focus_wd, image=fused, n_frames=len(hs), plane=c, n_balls=len(ds))

    def run_paper(self, WD0):
        T = self.T
        self.tw.Set("AP_MAG", T["mag"])
        step = max(0.5, self.step_frac * self.dof)
        # coarse sweep of the global sharpness over the whole relief range: where is there surface at all?
        _, hc, sc = self.coarse(WD0, -40.0, 110.0, max(2.0, self.dof / 1.5))
        sc = np.array(sc); good = hc[sc > 0.15 * sc.max()]
        lo, hi = good.min() - 1.5 * step, good.max() + 1.5 * step
        hs = np.arange(lo, hi + 1e-9, step)
        st = np.array([self.frame(WD0 - h * 1e-6) for h in hs])
        wds = WD0 - hs * 1e-6
        o = np.argsort(wds); wds_s, st_s = wds[o], st[o]
        wd, k, conf = depth(st_s, wds_s, 1.0, 31, "gauss")
        h = -(wd - WD0) * 1e6
        # confidence-weighted smoothing (normalised convolution), then a median for outliers
        w = np.clip(conf - 1, 0, None)
        hs_ = ndi.gaussian_filter(h * w, 6) / (ndi.gaussian_filter(w, 6) + 1e-9)
        height = ndi.median_filter(hs_, 9)
        idx = np.abs(height[..., None] - hs[None, None, :]).argmin(-1)
        return dict(height_um=height, focus_wd_m=wds[idx], image=np.take_along_axis(st, idx[None], 0)[0], n_frames=len(hs))

    # ------------------------------------------------------------------ paper, second method: tilt stereo + network
    def run_paper_stereo(self, WD0, task, tilts=(8.0, -4.0), model=None, offset="dff", refine=True, step_dof=0.8):
        """Silk paper from a stage-tilt stereo pair, not from focus. The field of S2 sits at the tilt pivot, so a
        point at height z moves by z tan T on the rectified pair (stereo.py): semi-global matching gives the heights
        of the fibre edges; a small U-Net trained on practice seeds (paper_net.py, seeds 101+) fills the smooth fibre
        tops (cylinders) and the textureless tape; a second, shallow U-Net at full resolution (paper_refine.py)
        sharpens the steps at the fibre silhouettes. Then frames at tilt 0 every ``step_dof`` DOF over the relief
        (the last grab is the task field); every pixel takes the frame nearest its height. The read-back offset of
        the WD is measured by depth from focus on those frames (a median over the field)."""
        import torch
        from paper_feat import task_features, PREP, ZSCALE
        from paper_net import UNet, predict
        T = self.T
        self.tw.Set("AP_MAG", T["mag"]); self.tw.Execute("CMD_SCANRATE%d" % self.rate)
        _, sx, sy, sz, _, _, _ = self.tw.GetStagePosition()
        P = PREP[task]
        hts_t = (30.0,) if not P["fuse"] else (10.0, 30.0, 50.0)
        tstore = "2048 * 1536" if P["pre_t"] == 1 else "1024 * 768"
        tilted = {}
        for tl in tilts:
            self.tw.MoveStage(sx, sy, sz, tl, 0.0)
            tilted[tl] = [self.frame(WD0 - h * 1e-6, tstore) for h in hts_t]
        self.tw.MoveStage(sx, sy, sz, 0.0, 0.0)
        frames, hs = {}, []
        for h in hts_t:
            frames[h] = self.frame(WD0 - h * 1e-6)
        hl = sorted(frames)
        extra = {}
        feat = task_features(task, [frames[h] for h in hl], hl, tilted, hts_t, self.phi, self.px_um, extra=extra)
        dev = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
        if model is None:
            from pathlib import Path
            model = UNet(feat.shape[0]).to(dev)
            model.load_state_dict(torch.load(Path(__file__).resolve().parent / f"paper_unet_{task}.pt", map_location=dev))
        z = predict(model, feat, dev) * ZSCALE
        # absolute level from the stereo heights (z from the stub surface): median over the matched pixels
        zs = np.concatenate([feat[1 + 2 * k][feat[2 + 2 * k] > 0.9] for k in range(len(tilts))]) * ZSCALE
        zn = np.concatenate([z[feat[2 + 2 * k] > 0.9] for k in range(len(tilts))])
        z = z + float(np.median(zs - zn))
        H, W = frames[hl[0]].shape
        zf = cv2.resize(z.astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
        from pathlib import Path
        fr = Path(__file__).resolve().parent / f"paper_refine_{task}.pt"
        if refine and fr.exists():                     # second stage at full resolution (fibre silhouettes)
            from paper_feat import refine_inputs
            from paper_refine import Refine
            r_in = refine_inputs(extra["image"], z, extra["stereo"])
            rm = Refine(r_in.shape[0]).to(dev); rm.load_state_dict(torch.load(fr, map_location=dev))
            zf = (predict(rm, r_in, dev) * ZSCALE).astype(np.float32)
            zf += float(np.median(zs - np.concatenate([cv2.resize(zf, (z.shape[1], z.shape[0]), interpolation=cv2.INTER_AREA)[feat[2 + 2 * k] > 0.9] for k in range(len(tilts))])))
        # frames over the relief, step ~0.8 DOF (the read-back offset is a few um: margin)
        step = step_dof * self.dof
        lo, hi = np.percentile(zf, 0.2) - 4.0, np.percentile(zf, 99.8) + 4.0
        need = list(np.arange(lo + 0.5 * step, hi - 0.5 * step + 1e-9, step)) or [0.5 * (lo + hi)]
        if hi - (need[-1] + 0.5 * step) > 0: need.append(need[-1] + step)
        for h in need:
            if min(abs(h - g) for g in frames) > 0.3 * step:
                frames[float(h)] = self.frame(WD0 - h * 1e-6)
        # every grab since the stage came back to tilt 0 is of the task field: the last one is scored
        hs = np.array(sorted(frames)); st = np.array([frames[h] for h in hs])
        cs = dict(none=0.0)
        if len(hs) >= 3:
            cs["sharp"] = sharp_offset(st, hs, zf)
            wds = WD0 - hs * 1e-6; o = np.argsort(wds)
            wd, k, conf = depth(st[o], wds[o], 1.0, 31, "gauss")
            hd = -(wd - WD0) * 1e6
            inside = (k > 0) & (k < len(hs) - 1) & (conf > np.percentile(conf, 50))
            if inside.sum() > 1000:
                cs["dff"] = float(np.median((hd - zf)[inside]))
        c = cs.get(offset, 0.0)
        wds = WD0 - hs * 1e-6
        alt = {n: wds[np.abs((zf + v)[..., None] - hs[None, None, :]).argmin(-1)] for n, v in cs.items()}
        idx = np.abs((zf + c)[..., None] - hs[None, None, :]).argmin(-1)
        self.log("paper stereo: %d tilt-0 frames %.1f..%.1f um, offsets %s (used %s)" % (
            len(hs), hs[0], hs[-1], " ".join("%s %.2f" % kv for kv in cs.items()), offset))
        return dict(height_um=zf, focus_wd_m=wds[idx], image=np.take_along_axis(st, idx[None], 0)[0],
                    n_frames=len(hs) + sum(len(v) for v in tilted.values()), offset_um=c, focus_alt=alt)
