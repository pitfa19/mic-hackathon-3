"""Unified read-only loaders for AFM force-curve maps:
- Nanosurf WaveMode NMA (.nhf)
- Bruker PeakForce Capture (4TU cache .npz + header .pfc/.spm, or direct .pfc)
- Bruker Force Volume (.spm, NanoScope 10)
- Simulated maps (.npz)

Returns a standardized dict (MapData):
  name: str
  kind: 'wavemode' | 'peakforce' | 'forcevolume'
  ny, nx: int
  F_a: (ny, nx, n) float64 force curves in nN (Pass A)
  d_a: (ny, nx, n) float64 tip-sample distance/separation in nm (Pass A)
  topo_a: (ny, nx) float64 topography in nm (or None)
  F_b, d_b, topo_b: optional second pass (same shape as A, or None if single-pass)
  pass_mode: 'fb' (Forward/Backward), 'nb' (adjacent pixel), 'evenodd' (even/odd rows)
  meta: dict (units, spring constant, na/nr for forcevolume, scan_nm, etc.)
  labels_true: optional (ny, nx) int array (simulated only)
  k_true: optional int
"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "2")

import re
import json
import pathlib
import numpy as np

# Folders with the real Bruker files (not shipped). Set MIC113_E and MIC113_F, see the README. Only needed for real Zenodo/4TU maps.
SWARM114_E = pathlib.Path(os.environ.get("MIC113_E", "data_e"))
SWARM114_F = pathlib.Path(os.environ.get("MIC113_F", "data_f"))

PF_MAPS = {
    "S0":  ("Surface", "PPP-FMR-4_IW-0.0_00166"),
    "S2":  ("Surface", "PPP-FMR-4_IW-2_B3535.0_00000"),
    "S5":  ("Surface", "PPP-FMR-4_IW-5_B3535.0_00082"),
    "S10": ("Surface", "PPP-FMR-4_IW-10_B3535.0_00000"),
    "S15": ("Surface", "PPP-FMR-19_IW-15_B3535.0_00000"),
    "X0":  ("X-AFM",   "PPP-FMR-1_X-AFM_IW-0.0_00002"),
    "X1":  ("X-AFM",   "PPP-FMR-4_X-AFM_IW-1_B3535.0_00002"),
    "X1b": ("X-AFM",   "PPP-FMR-4_X-AFM_IW-1_B333.0_00011"),
    "X2":  ("X-AFM",   "PPP-FMR-2_X-AFM_IW-2_B3535.0_00001"),
    "X5":  ("X-AFM",   "PPP-FMR-4_X-AFM_IW-5_B3535.0_00002"),
    "X10": ("X-AFM",   "PPP-FMR-4_X-AFM_IW-10_B3535.0_00001"),
    "X15": ("X-AFM",   "PPP-FMR-19_X-AFM_IW-15_B3535.0_00002"),
}

FV_FILES = {
    "FV_ZeroScan":  "Fig1 dPS-b-PMMA 98Hz 140nm 1730cm 5ms sweep 1660-1720kHz PMMA zeroscan.0_00024.spm",
    "FV_Fig1_dPS":  "Fig1 dPS-b-PMMA 98Hz 140nm 1730cm.0_00030.spm",
    "FV_Fig2_1492": "Fig2 PS-b-PMMA 80nm 156Hz 5ms 1492cm - flipped horizontally.0_00097.spm",
    "FV_Fig2_1730": "Fig2 PS-b-PMMA 80nm 156Hz 5ms 1730cm - flipped horizontally.0_00096.spm",
    "FV_Fig4_1472": "Fig4 PS-LDPE 98Hz 40nm 1472cm - flipped horizontally.0_00015.spm",
    "FV_Fig4_1493": "Fig4 PS-LDPE 98Hz 40nm 1493cm - flipped horizontally.0_00014.spm",
    "FV_Fig5_dPS":  "Fig5 dPS-b-PMMA 98Hz 120nm 1730cm-1 25ms sweep 1720-1780kHz.0_00029.spm",
    "FV_FigS5_p01": "FigS5 PS-LDPE 50nm 49Hz setpt=+0.1nm.0_00032.spm",
    "FV_FigS5_m01": "FigS5 PS-LDPE 50nm 49Hz setpt=-0.1nm.0_00031.spm",
}

DEV_REAL_IDS = [
    "SBS-PS",
    "FV_FigS5_m01", "FV_FigS5_p01",
    "FV_Fig2_1730", "FV_Fig2_1492",
    "PF_S0", "PF_S2", "PF_S5", "PF_S10",
    "PF_X0", "PF_X1", "PF_X2", "PF_X5", "PF_X10",
]

FINAL_REAL_IDS = [
    "FV_ZeroScan",
    "FV_Fig4_1493", "FV_Fig4_1472",
    "FV_Fig1_dPS", "FV_Fig5_dPS",
    "PF_S15", "PF_X15", "PF_X1b",
]


def _bruker_header(path):
    with open(path, "rb") as f:
        raw = f.read(1 << 20)
    end = raw.index(b"\\*File list end")
    txt = raw[:end].decode("latin1")
    secs = []
    for line in txt.splitlines():
        line = line.strip()
        if line.startswith("\\*"):
            secs.append((line[2:], {}))
        elif line.startswith("\\") and secs and ":" in line:
            k, v = (line[1:].split(": ", 1) + [""])[:2]
            secs[-1][1].setdefault(k.strip(), v.strip())
    return secs


def _sec(secs, name):
    return [d for k, d in secs if k == name]


def _num(s):
    return float(re.findall(r"[-+]?\d[\d.]*(?:[eE][-+]?\d+)?", str(s))[-1])


def _read_bruker_height_image(spm_path):
    """Read Height Sensor / Height 2D image (nm) from a Bruker .spm file."""
    secs = _bruker_header(spm_path)
    sens_map = {k: v for _, d in secs for k, v in d.items() if k.startswith("@Sens.")}
    for d in _sec(secs, "Ciao image list"):
        nm = d.get("@2:Image Data", "")
        if "Height" in nm:
            ny = int(d["Number of lines"])
            nx = int(d["Samps/line"])
            off = int(d["Data offset"])
            bpp = int(d.get("Bytes/pixel", 4))
            dtype = "<i4" if bpp == 4 else "<i2"
            zscale = d["@2:Z scale"]
            lsb = float(re.search(r"\(([\d.eE-]+)", zscale).group(1))
            m = re.search(r"\[(.*?)\]", zscale)
            sens = _num(sens_map["@" + m.group(1)]) if (m and ("@" + m.group(1)) in sens_map) else 1.0
            arr = np.memmap(spm_path, dtype, "r", off, (ny, nx))
            return np.array(arr, dtype=np.float64) * lsb * sens
    return None


def default_sbs_nhf():
    import nanosurf
    return pathlib.Path(nanosurf.__file__).parent / "apps/wavemode_nma_analysis/example_data/SBS-PS_example_data.nhf"


def load_nhf(path=None, name=None):
    """Load Nanosurf WaveMode NMA .nhf file (Forward + optional Backward)."""
    from nanosurf.utils.io import nhf_reader
    p = pathlib.Path(path) if path is not None else default_sbs_nhf()
    reader = nhf_reader.NHFFileReader(verbose=False)
    if not reader.read(p):
        raise IOError(f"Cannot read NHF file: {p}")
    meas = reader.measurement[reader.measurement_name(0)]
    nx, ny = int(meas.dataset_size_x), int(meas.dataset_size_y)
    sens = float(meas.attribute["spm_probe_calibration_deflection_sensitivity"])
    k = float(meas.attribute["spm_probe_calibration_spring_constant"])
    size_nm = float(meas.dataset_range_x) * 1e9

    def _read_seg(seg_name):
        seg = meas.segment[seg_name]
        defl = seg.read_channel("NMA Deflection")
        inter = seg.read_channel("NMA Interaction")
        d = np.array(defl.dataset, dtype=np.float64) * sens * 1e9
        F = np.array(inter.dataset, dtype=np.float64) * sens * k * 1e9
        n = d.size // (nx * ny)
        topo = np.array(seg.read_channel("Topography").dataset, dtype=np.float64).reshape(ny, nx) * 1e9
        return F.reshape(ny, nx, n), d.reshape(ny, nx, n), topo

    seg_names = list(meas.segment.keys())
    F_a, d_a, topo_a = _read_seg("Forward" if "Forward" in seg_names else seg_names[0])
    if "Backward" in seg_names:
        F_b, d_b, topo_b = _read_seg("Backward")
        pass_mode = "fb"
    else:
        F_b, d_b, topo_b = None, None, None
        pass_mode = "evenodd"

    return dict(
        name=name or p.stem,
        kind="wavemode",
        ny=ny, nx=nx,
        F_a=F_a, d_a=d_a, topo_a=topo_a,
        F_b=F_b, d_b=d_b, topo_b=topo_b,
        pass_mode=pass_mode,
        meta=dict(path=str(p), k_N_m=k, sens_nm_V=sens * 1e9, scan_nm=size_nm, n=F_a.shape[2]),
    )


def load_peakforce(code_or_path, max_grid=128):
    """Load Bruker PeakForce map from 4TU cache (e.g. 'PF_S0' or 'S0') or a direct .pfc path."""
    code = str(code_or_path)
    if code.startswith("PF_"):
        code = code[3:]
    if code in PF_MAPS:
        folder, stem = PF_MAPS[code]
        pfc_path = SWARM114_E / "unpacked" / folder / folder / "RAW AFM" / f"{stem}.pfc"
        spm_path = SWARM114_E / "unpacked" / folder / folder / "RAW AFM" / f"{stem}.spm"
        cache_path = SWARM114_E / "cache" / f"{code}.npz"
        name = f"PF_{code}"
    else:
        pfc_path = pathlib.Path(code_or_path)
        spm_path = pfc_path.with_suffix(".spm")
        cache_path = None
        name = pfc_path.stem

    secs = _bruker_header(pfc_path)
    fsec = _sec(secs, "Ciao force image list")[0]
    asec = _sec(secs, "Ciao scan list")[0]
    allk = {k: v for _, d in secs for k, v in d.items()}
    ny_full = int(_sec(secs, "Ciao image list")[0]["Number of lines"])
    nx_full = int(_sec(secs, "Ciao image list")[0]["Samps/line"])
    k = _num(fsec["Spring Constant"])
    sens = _num(allk["@Sens. DeflSens"])
    lsb = float(re.search(r"\(([\d.eE-]+) V/LSB", fsec["@4:Z scale"]).group(1))
    amp = float(allk["Peak Force Amplitude"])
    syncq = float(allk["Sync Distance QNM"])
    setpoint_nN = _num(allk["@2:SoftHarmoniXSetpoint"]) * _num(allk["@Sens. ForceDeflSens"])
    scan_nm = _num(asec.get("Scan Size", 0.0))

    T = np.arange(1, 256, dtype=np.float64)
    piezo = -amp * np.cos(2.0 * np.pi * (T - (syncq + 1.4)) / 256.0)

    if cache_path is not None and cache_path.exists():
        z = np.load(cache_path)
        ny, nx = 128, 128
        F_a = z["F"].astype(np.float64).reshape(ny, nx, 255)
        F_b = z["Nb"].astype(np.float64).reshape(ny, nx, 255)
        r_slice, c_slice_a, c_slice_b = slice(2, 512, 4), slice(1, 512, 4), slice(2, 512, 4)
        pass_mode = "nb"
    else:
        off, ln = int(fsec["Data offset"]), int(fsec["Data length"])
        n_raw = ln // 4 // (nx_full * ny_full)
        arr = np.memmap(pfc_path, "<i4", "r", off, (ny_full, nx_full, n_raw))
        step = max(1, nx_full // max_grid)
        r_slice = slice(step // 2, ny_full, step)
        c_slice_a = slice(max(0, step // 2 - 1), nx_full, step)
        c_slice_b = slice(min(nx_full - 1, step // 2), nx_full, step)
        def _extract(rs, cs):
            B = np.asarray(arr[rs, cs])
            S = np.concatenate([B[..., 126::-1], B[..., 128:]], axis=-1)
            return S.astype(np.float64) * (lsb * sens * k)
        F_a = _extract(r_slice, c_slice_a)
        ny, nx = F_a.shape[:2]
        if step >= 2 and c_slice_b != c_slice_a:
            F_b = _extract(r_slice, c_slice_b)
            if F_b.shape != F_a.shape:
                F_b = None
                pass_mode = "evenodd"
            else:
                pass_mode = "nb"
        else:
            F_b = None
            pass_mode = "evenodd"

    d_a = piezo[None, None, :] + F_a / k
    d_b = (piezo[None, None, :] + F_b / k) if F_b is not None else None

    topo_a, topo_b = None, None
    if spm_path.exists():
        h = _read_bruker_height_image(spm_path)
        if h is not None and h.shape == (ny_full, nx_full):
            topo_a = h[r_slice, c_slice_a]
            if F_b is not None:
                topo_b = h[r_slice, c_slice_b]

    return dict(
        name=name,
        kind="peakforce",
        ny=ny, nx=nx,
        F_a=F_a, d_a=d_a, topo_a=topo_a,
        F_b=F_b, d_b=d_b, topo_b=topo_b,
        pass_mode=pass_mode,
        meta=dict(path=str(pfc_path), k_N_m=k, sens_nm_V=sens, setpoint_nN=setpoint_nN,
                  scan_nm=scan_nm, amp_nm=amp, syncq=syncq, n=255),
    )


def load_forcevolume(id_or_path, max_grid=128):
    """Load Bruker Force Volume .spm (NanoScope 10)."""
    key = str(id_or_path)
    if key in FV_FILES:
        path = SWARM114_F / FV_FILES[key]
        name = key
    else:
        path = pathlib.Path(id_or_path)
        name = path.stem

    secs = _bruker_header(path)
    ch = _sec(secs, "Ciao force image list")
    if not ch:
        raise ValueError(f"No force curves found in {path}")
    fsec = _sec(secs, "Ciao force list")[0]
    asec = _sec(secs, "Ciao scan list")[0]
    imsec = _sec(secs, "Ciao image list")[0]
    allk = {k: v for _, d in secs for k, v in d.items()}

    nx_full = int(asec["Samps/line"])
    ny_full = int(imsec["Number of lines"])
    na, nr = map(int, ch[0]["Samps/line"].split())
    nh = int(fsec["Hold Samples"])
    cmap = {re.search(r'"(.*?)"', d["@4:Image Data"]).group(1): d for d in ch}
    dsec = cmap["Deflection Error"]
    bpp = int(dsec["Bytes/pixel"])
    n_tot = int(dsec["Data length"]) // bpp // (nx_full * ny_full)
    off = int(dsec["Data offset"])
    lsb = float(re.search(r"\(([\d.eE-]+)", dsec["@4:Z scale"]).group(1))
    sens = _num(allk["@Sens. DeflSens"])
    k = float(dsec["Spring Constant"])
    ramp_nm = _num(dsec["@4:Ramp Size"]) * _num(allk["@Sens. Zsens"])
    scan_nm = _num(asec["Scan Size"])

    step = max(1, nx_full // max_grid)
    s0 = step // 2
    mm = np.memmap(path, "<i4", "r", off, (ny_full, nx_full, n_tot))
    raw = np.array(mm[s0::step, s0::step])
    BAD = -2**31
    F_all = raw.astype(np.float64) * (lsb * sens * k)
    F_all[raw == BAD] = np.nan

    # Approach is stored reversed (contact at index 0, far at index na-1); flip to chronological (far -> contact)
    A = F_all[..., :na][..., ::-1]
    R = F_all[..., na:na + nr]
    ny, nx = A.shape[:2]

    # Trim universally missing prefix in approach if any (e.g. FigS5_m01)
    ms_per_curve = np.isnan(A).sum(axis=-1)
    cut = int(np.percentile(ms_per_curve, 95))
    if cut > 0 and cut < na - 16:
        A = A[..., cut:]
    na_eff = A.shape[-1]

    # Concatenate chronological approach + retract (leave out IR hold segment)
    F_a = np.concatenate([A, R], axis=-1)
    # Piezo distance profile: approach ramps ramp_nm -> 0, retract ramps 0 -> ramp_nm
    z_app = np.linspace(ramp_nm * (na_eff / na), 0.0, na_eff)
    z_ret = np.linspace(0.0, ramp_nm, nr)
    z_prof = np.concatenate([z_app, z_ret])
    d_a = z_prof[None, None, :] + np.nan_to_num(F_a, nan=0.0) / max(k, 1e-6)

    topo_a = None
    h = _read_bruker_height_image(path)
    if h is not None and h.shape == (ny_full, nx_full):
        topo_a = h[s0::step, s0::step]

    return dict(
        name=name,
        kind="forcevolume",
        ny=ny, nx=nx,
        F_a=F_a, d_a=d_a, topo_a=topo_a,
        F_b=None, d_b=None, topo_b=None,
        pass_mode="evenodd",
        meta=dict(path=str(path), k_N_m=k, sens_nm_V=sens, ramp_nm=ramp_nm,
                  scan_nm=scan_nm, na=na_eff, nr=nr, nh=nh, n=na_eff + nr,
                  step=step, missing_curves=int(np.isnan(F_a).any(axis=-1).sum())),
    )


def load_sim_npz(path):
    z = np.load(path, allow_pickle=False)
    meta = json.loads(str(z["meta"]))
    return dict(
        name=meta["name"],
        kind=meta.get("kind", "wavemode"),
        ny=int(z["F_a"].shape[0]),
        nx=int(z["F_a"].shape[1]),
        F_a=z["F_a"].astype(np.float64),
        d_a=z["d_a"].astype(np.float64),
        topo_a=z["topo_a"].astype(np.float64) if "topo_a" in z.files else None,
        F_b=z["F_b"].astype(np.float64) if "F_b" in z.files else None,
        d_b=z["d_b"].astype(np.float64) if "d_b" in z.files else None,
        topo_b=z["topo_b"].astype(np.float64) if "topo_b" in z.files else None,
        pass_mode=meta.get("pass_mode", "fb" if "F_b" in z.files else "evenodd"),
        meta=meta,
        labels_true=z["labels_true"].astype(int) if "labels_true" in z.files else None,
        k_true=int(meta["k_true"]) if "k_true" in meta else None,
    )


def load_any(target, max_grid=128):
    """Load any supported map by ID or file path."""
    s = str(target)
    if s == "SBS-PS":
        return load_nhf(None, name="SBS-PS")
    if s in FV_FILES:
        return load_forcevolume(s, max_grid=max_grid)
    if s in PF_MAPS or (s.startswith("PF_") and s[3:] in PF_MAPS):
        return load_peakforce(s, max_grid=max_grid)
    p = pathlib.Path(s)
    suf = p.suffix.lower()
    if suf == ".nhf":
        return load_nhf(p)
    if suf == ".pfc":
        return load_peakforce(p, max_grid=max_grid)
    if suf == ".spm":
        return load_forcevolume(p, max_grid=max_grid)
    if suf == ".npz":
        return load_sim_npz(p)
    raise ValueError(f"Unsupported map target: {target}")
