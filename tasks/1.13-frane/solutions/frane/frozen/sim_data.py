"""Physics-based synthetic AFM force-curve map simulator (WaveMode-like 150-pt curves).

Generates realistic 2D force-curve maps with:
- Mechanical phases differing in stiffness (E_eff), adhesion force, adhesion pull-off range,
  viscoelastic hysteresis/dissipation, and post-pull-off cantilever ringing
- Realistic topography (height steps + smooth hills/roughness) AND slope-coupled apparent shifts
- Edge/interface mixing at domain boundaries (tip-convolution transition pixels)
- Slow line-by-line scan drift (baseline offset + optional sensitivity/force drift)
- Single bad/corrupted curves (0.5-1% random glitches)
- Two passes (Forward + Backward shifted by +2 px with independent noise & peak asymmetry)
"""
import json
import pathlib
import numpy as np
from scipy.ndimage import gaussian_filter, binary_dilation, shift as ndi_shift


def _smooth_field(rng, ny, nx, sigma):
    z = rng.standard_normal((ny, nx))
    z = gaussian_filter(z, sigma=sigma, mode="reflect")
    z = (z - z.mean()) / (z.std() + 1e-12)
    return z


def _make_domains(rng, ny, nx, scenario):
    """Return integer ground-truth label map (ny, nx) with labels 0..k-1."""
    yy, xx = np.mgrid[0:ny, 0:nx]

    if scenario.startswith("null_"):
        return np.zeros((ny, nx), dtype=int), 1

    if scenario in ("k2_clean", "k2_low_snr", "k2_shuffled"):
        f = _smooth_field(rng, ny, nx, sigma=7.5)
        lab = (f > 0.15).astype(int)
        return lab, 2

    if scenario == "k2_imbalanced_85_15":
        f = _smooth_field(rng, ny, nx, sigma=6.5)
        thr = np.quantile(f, 0.85)
        lab = (f > thr).astype(int)
        return lab, 2

    if scenario in ("k2_minority_1p5", "k2_minority_3p5"):
        target_frac = 0.015 if scenario == "k2_minority_1p5" else 0.035
        lab = np.zeros((ny, nx), dtype=int)
        # Place 2-3 compact circular/elliptical islands well inside the frame
        n_isl = 2 if target_frac < 0.02 else 3
        area_each = target_frac * ny * nx / n_isl
        rad = np.sqrt(area_each / np.pi)
        centers = []
        for _ in range(n_isl):
            for _try in range(200):
                cy = rng.uniform(rad + 8, ny - rad - 8)
                cx = rng.uniform(rad + 8, nx - rad - 8)
                if all(np.hypot(cy - oy, cx - ox) > 2.8 * rad + 6 for oy, ox in centers):
                    centers.append((cy, cx))
                    break
        for cy, cx in centers:
            ey = rng.uniform(0.85, 1.15)
            ex = 1.0 / ey
            mask = (((yy - cy) / (rad * ey)) ** 2 + ((xx - cx) / (rad * ex)) ** 2) <= 1.0
            lab[mask] = 1
        return lab, 2

    if scenario == "k3_balanced":
        # 3 distinct materials (~45%, ~35%, ~20%) via smooth Voronoi + field warp
        f1 = _smooth_field(rng, ny, nx, sigma=9.0)
        f2 = _smooth_field(rng, ny, nx, sigma=8.0)
        lab = np.zeros((ny, nx), dtype=int)
        lab[f1 > 0.1] = 1
        lab[(f2 > 0.85) & (f1 <= 0.4)] = 2
        # Ensure cluster 2 has ~18-22% area
        if (lab == 2).mean() < 0.14:
            lab[f2 > np.quantile(f2, 0.82)] = 2
        return lab, 3

    if scenario == "k3_minority_3pct":
        f1 = _smooth_field(rng, ny, nx, sigma=8.5)
        lab = (f1 > 0.25).astype(int)  # ~60% / 40%
        # Add 2 compact islands of material 2 (~3% total)
        area_each = 0.03 * ny * nx / 2.0
        rad = np.sqrt(area_each / np.pi)
        centers = [(ny * 0.28, nx * 0.28), (ny * 0.72, nx * 0.72)]
        for cy, cx in centers:
            cy += rng.uniform(-5, 5)
            cx += rng.uniform(-5, 5)
            mask = ((yy - cy) ** 2 + (xx - cx) ** 2) <= rad ** 2
            lab[mask] = 2
        return lab, 3

    if scenario == "k4_distinct":
        # 4 materials via 2 orthogonal smooth fields (~35, 28, 22, 15%)
        f1 = _smooth_field(rng, ny, nx, sigma=9.0)
        f2 = _smooth_field(rng, ny, nx, sigma=9.0)
        lab = np.zeros((ny, nx), dtype=int)
        lab[(f1 >= 0.0) & (f2 < 0.15)] = 1
        lab[(f1 < 0.0) & (f2 >= 0.15)] = 2
        lab[(f1 >= 0.0) & (f2 >= 0.15)] = 3
        return lab, 4

    raise ValueError(f"Unknown scenario: {scenario}")


def _synthesize_curves(rng, params_grid, topo, noise_nN, row_drift_adh=0.0,
                       row_drift_off=0.6, slope_coupling=0.0, bad_frac=0.005,
                       pass_asym=0.0, shift_x=0):
    """Vectorized synthesis of (ny, nx, 150) force curves F (nN) and distance d (nm)."""
    ny, nx = topo.shape
    N = 150
    t = np.arange(N, dtype=np.float64)
    k_spring = 4.0  # N/m
    # Free sinusoidal drive (nm): far away near t=0 and t=149, minimum (closest) at t=74
    free_z = 16.0 * (1.0 + np.cos(2.0 * np.pi * (t - 74.0) / N)) - 1.5  # range ~ [-1.5, 30.5] nm
    # Shift params & topo if Backward pass
    if shift_x != 0:
        P = {k: ndi_shift(v, (0, shift_x), order=1, mode="nearest") for k, v in params_grid.items()}
        tp = ndi_shift(topo, (0, shift_x), order=1, mode="nearest")
    else:
        P = {k: v.copy() for k, v in params_grid.items()}
        tp = topo.copy()

    # Local topographic slope magnitude (nm / pixel)
    gy, gx = np.gradient(tp)
    slope_mag = np.hypot(gy, gx)
    slope_norm = slope_mag / (np.percentile(slope_mag, 90) + 1e-6)

    # Apply topography slope coupling to apparent adhesion & stiffness
    E_eff = P["E"] * np.clip(1.0 + slope_coupling * 0.25 * (slope_norm - 0.5), 0.4, 2.5)
    adh = P["adh"] * np.clip(1.0 + slope_coupling * 0.45 * (slope_norm - 0.5), 0.2, 3.0)
    adh_w = P["adh_w"]
    diss = P["diss"]
    ring_amp = P["ring"]
    d0 = P["d0"]

    # Slow monotonic drift along scan rows (0..ny-1)
    row_ramp = np.linspace(-0.5, 0.5, ny)[:, None]
    adh = np.clip(adh + row_drift_adh * row_ramp, 0.2, None)
    E_eff = np.clip(E_eff * (1.0 + 0.08 * row_drift_adh * row_ramp), 0.1, None)

    # Flatten for vectorized curve generation
    M = ny * nx
    e_f = E_eff.ravel()[:, None]
    a_f = adh.ravel()[:, None]
    aw_f = adh_w.ravel()[:, None]
    ds_f = diss.ravel()[:, None]
    rg_f = ring_amp.ravel()[:, None]
    d0_f = d0.ravel()[:, None]

    # Indentation depth relative to contact point d0
    z = free_z[None, :]  # (1, N)
    indent = np.clip(d0_f - z, 0.0, None)
    is_app = (t < 74)[None, :]
    is_ret = (t >= 74)[None, :]

    # Repulsive Hertz/DMT contact with viscoelastic hysteresis (approach stiffer than retract)
    F_rep = e_f * (indent ** 1.5) * np.where(is_app, 1.0 + 0.35 * ds_f, 1.0 - 0.25 * ds_f)
    # Direction-dependent peak asymmetry (as seen in real WaveMode Forward vs Backward)
    F_rep = F_rep * (1.0 + pass_asym * 0.08 * np.where(is_app, 1.0, -0.5))

    # Adhesive pull-off trough on retract (centered slightly past contact exit)
    # Peak pull-off around t ~ 92..104 depending on adh_w
    z_pull = d0_f + aw_f
    F_adh_ret = -a_f * np.exp(-0.5 * ((z - z_pull) / (0.65 * aw_f + 0.4)) ** 2) * is_ret
    # Small snap-in dip on approach
    F_adh_app = -0.18 * a_f * np.exp(-0.5 * ((z - (d0_f + 0.6)) / 0.8) ** 2) * is_app

    # Cantilever ringing after pull-off (excited around t=105, wraps weakly into baseline t=0..36)
    omega = 2.0 * np.pi * 17.3 / N
    phase = rng.uniform(0, 2 * np.pi, size=(M, 1)) * 0.05  # mostly phase-locked to drive
    env_post = np.where(t >= 100, np.exp(-(t - 100.0) / 38.0), 0.0)[None, :]
    env_pre = np.where(t < 45, 0.35 * np.exp(-t / 35.0), 0.0)[None, :]
    F_ring = rg_f * (env_post + env_pre) * np.sin(omega * t[None, :] + phase)

    # Baseline offset (with row drift) + slight linear baseline tilt
    off = (row_drift_off * row_ramp + rng.normal(0.0, 0.15, size=(ny, nx))).ravel()[:, None]
    tilt = rng.normal(0.0, 0.012, size=(M, 1)) * (z - z.mean())

    # Sensor noise
    noise = rng.normal(0.0, noise_nN, size=(M, N))

    F = F_rep + F_adh_ret + F_adh_app + F_ring + off + tilt + noise
    d = free_z[None, :] + F / k_spring

    # Inject single bad/corrupted curves (0.5-1% isolated glitches)
    n_bad = int(round(bad_frac * M))
    if n_bad > 0:
        bad_idx = rng.choice(M, size=n_bad, replace=False)
        for bi in bad_idx:
            mode = rng.integers(0, 3)
            if mode == 0:
                F[bi] += rng.normal(0.0, 12.0 * max(noise_nN, 0.3), size=N)  # noisy spike
            elif mode == 1:
                F[bi] = rng.normal(0.0, 0.2, size=N)  # missed contact / flatline
            else:
                sp = rng.integers(20, 130)
                F[bi, sp:sp + 5] += rng.choice([-1, 1]) * 45.0  # sharp glitch
        d = free_z[None, :] + F / k_spring

    return F.reshape(ny, nx, N), d.reshape(ny, nx, N), tp


SCENARIOS = [
    "null_flat",
    "null_slope_artifact",
    "null_row_drift",
    "k2_clean",
    "k2_low_snr",
    "k2_imbalanced_85_15",
    "k2_minority_1p5",
    "k2_minority_3p5",
    "k3_balanced",
    "k3_minority_3pct",
    "k4_distinct",
    "k2_shuffled",
]


def generate_scenario(scenario, seed, ny=80, nx=80):
    """Generate a single simulated MapData dict."""
    rng = np.random.default_rng(seed)
    lab, k_true = _make_domains(rng, ny, nx, scenario)

    # Material mechanical recipes: (E, adh, adh_w, diss, ring, d0, height_nm)
    # Designed to cover realistic polymer-blend mechanics (stiff/low-adh vs soft/high-adh etc.)
    if scenario == "k2_low_snr":
        mats = [
            dict(E=1.35, adh=6.2, adh_w=2.4, diss=0.35, ring=0.45, d0=3.2, h=0.0),
            dict(E=1.05, adh=7.9, adh_w=2.8, diss=0.48, ring=0.52, d0=3.4, h=3.0),
        ]
        noise_nN = 0.75
        slope_coupling = 0.15
        row_drift_adh = 0.25
    elif scenario.startswith("null_"):
        mats = [
            dict(E=1.40, adh=7.5, adh_w=2.6, diss=0.40, ring=0.50, d0=3.3, h=0.0),
        ]
        noise_nN = 0.30
        slope_coupling = 0.85 if scenario == "null_slope_artifact" else 0.08
        row_drift_adh = 2.8 if scenario == "null_row_drift" else 0.20
    elif k_true == 2:
        mats = [
            dict(E=1.70, adh=4.8, adh_w=2.0, diss=0.28, ring=0.38, d0=3.1, h=0.0),
            dict(E=0.85, adh=10.5, adh_w=3.2, diss=0.62, ring=0.65, d0=3.7, h=12.0),
        ]
        noise_nN = 0.32
        slope_coupling = 0.25
        row_drift_adh = 0.25
    elif k_true == 3:
        mats = [
            dict(E=1.90, adh=4.2, adh_w=1.9, diss=0.22, ring=0.35, d0=3.0, h=0.0),
            dict(E=0.80, adh=10.8, adh_w=3.3, diss=0.65, ring=0.68, d0=3.8, h=10.0),
            dict(E=1.35, adh=9.2, adh_w=2.5, diss=0.18, ring=0.95, d0=3.3, h=5.0),
        ]
        noise_nN = 0.30
        slope_coupling = 0.20
        row_drift_adh = 0.20
    elif k_true == 4:
        mats = [
            dict(E=2.10, adh=3.8, adh_w=1.8, diss=0.20, ring=0.30, d0=3.0, h=0.0),   # stiff, low adh
            dict(E=0.75, adh=11.2, adh_w=3.4, diss=0.68, ring=0.72, d0=3.9, h=12.0), # soft, high adh
            dict(E=1.85, adh=9.8, adh_w=2.6, diss=0.25, ring=0.45, d0=3.2, h=6.0),   # stiff, high adh
            dict(E=0.85, adh=4.5, adh_w=2.1, diss=0.58, ring=0.95, d0=3.6, h=3.0),   # soft, low adh, high diss/ring
        ]
        noise_nN = 0.28
        slope_coupling = 0.18
        row_drift_adh = 0.18
    else:
        raise ValueError(k_true)

    # Build per-pixel parameter grids with subtle intra-phase natural texture
    keys = ("E", "adh", "adh_w", "diss", "ring", "d0")
    params = {k: np.zeros((ny, nx), dtype=np.float64) for k in keys}
    topo = np.zeros((ny, nx), dtype=np.float64)
    for ci, m in enumerate(mats):
        mask = (lab == ci)
        for k in keys:
            params[k][mask] = m[k]
        topo[mask] = m["h"]

    # Add realistic smooth topography (hills/steps)
    if scenario == "null_slope_artifact":
        # Strong hills & ridges on a single material
        yy, xx = np.mgrid[0:ny, 0:nx]
        topo += 35.0 * np.sin(2.0 * np.pi * xx / 45.0) * np.cos(2.0 * np.pi * yy / 55.0)
        topo += 18.0 * _smooth_field(rng, ny, nx, sigma=5.0)
    else:
        topo += 8.0 * _smooth_field(rng, ny, nx, sigma=10.0) + rng.normal(0.0, 0.5, size=(ny, nx))

    # Tip-convolution boundary mixing: blend parameters slightly on 1-px domain borders
    if k_true >= 2:
        edge = np.zeros((ny, nx), dtype=bool)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            s_lab = np.roll(np.roll(lab, dy, axis=0), dx, axis=1)
            edge |= (s_lab != lab)
        for k in keys:
            blurred = gaussian_filter(params[k], sigma=0.9, mode="nearest")
            params[k] = np.where(edge, 0.55 * params[k] + 0.45 * blurred, params[k])
        topo = gaussian_filter(topo, sigma=0.8, mode="nearest")

    # Subtle within-material natural heterogeneity (so phases aren't zero-variance delta functions)
    for k in keys:
        rel_std = 0.04 if k != "adh" else 0.05
        params[k] = np.clip(params[k] * (1.0 + rng.normal(0.0, rel_std, size=(ny, nx))), 0.05, None)

    F_a, d_a, topo_a = _synthesize_curves(
        rng, params, topo, noise_nN=noise_nN,
        row_drift_adh=row_drift_adh, slope_coupling=slope_coupling,
        bad_frac=0.006, pass_asym=1.0, shift_x=0,
    )
    F_b, d_b, topo_b = _synthesize_curves(
        rng, params, topo, noise_nN=noise_nN,
        row_drift_adh=row_drift_adh, slope_coupling=slope_coupling,
        bad_frac=0.006, pass_asym=-1.0, shift_x=2,
    )

    # Shuffled-pixel control: destroy spatial layout with the same random permutation on A & B
    if scenario == "k2_shuffled":
        perm = rng.permutation(ny * nx)
        F_a = F_a.reshape(-1, 150)[perm].reshape(ny, nx, 150)
        d_a = d_a.reshape(-1, 150)[perm].reshape(ny, nx, 150)
        topo_a = topo_a.ravel()[perm].reshape(ny, nx)
        # Apply same permutation to aligned B (unshifted first so pixels still correspond)
        F_b_al = ndi_shift(F_b, (0, -2, 0), order=0, mode="nearest")
        d_b_al = ndi_shift(d_b, (0, -2, 0), order=0, mode="nearest")
        topo_b_al = ndi_shift(topo_b, (0, -2), order=0, mode="nearest")
        F_b = F_b_al.reshape(-1, 150)[perm].reshape(ny, nx, 150)
        d_b = d_b_al.reshape(-1, 150)[perm].reshape(ny, nx, 150)
        topo_b = topo_b_al.ravel()[perm].reshape(ny, nx)
        lab = lab.ravel()[perm].reshape(ny, nx)

    meta = dict(
        name=f"SIM_{scenario}",
        scenario=scenario,
        seed=int(seed),
        kind="wavemode",
        pass_mode="fb",
        k_true=int(k_true),
        is_shuffled=(scenario == "k2_shuffled"),
        k_N_m=4.0,
        scan_nm=5000.0,
        n=150,
    )
    return dict(
        name=meta["name"], kind="wavemode", ny=ny, nx=nx,
        F_a=F_a, d_a=d_a, topo_a=topo_a,
        F_b=F_b, d_b=d_b, topo_b=topo_b,
        pass_mode="fb", meta=meta,
        labels_true=lab, k_true=int(k_true),
    )


def save_suite(out_dir, prefix, base_seed):
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    paths = []
    for idx, sc in enumerate(SCENARIOS):
        M = generate_scenario(sc, seed=base_seed + idx)
        M["name"] = f"{prefix}_{sc}"
        M["meta"]["name"] = M["name"]
        p = out / f"{M['name']}.npz"
        np.savez_compressed(
            p,
            F_a=M["F_a"].astype(np.float32),
            d_a=M["d_a"].astype(np.float32),
            topo_a=M["topo_a"].astype(np.float32),
            F_b=M["F_b"].astype(np.float32),
            d_b=M["d_b"].astype(np.float32),
            topo_b=M["topo_b"].astype(np.float32),
            labels_true=M["labels_true"].astype(np.int16),
            meta=json.dumps(M["meta"]),
        )
        paths.append(p)
    return paths


if __name__ == "__main__":
    import sys
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "sim_dev"
    prefix = sys.argv[2] if len(sys.argv) > 2 else "SIM_DEV"
    base_seed = int(sys.argv[3]) if len(sys.argv) > 3 else 100
    ps = save_suite(out_dir, prefix, base_seed)
    print(f"Generated {len(ps)} simulated maps in {out_dir}")
