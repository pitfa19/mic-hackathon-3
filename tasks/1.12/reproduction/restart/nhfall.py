"""Read every recorded channel of a Nanosurf NHF line image, both directions.

Read-only. Values are converted to SI with the calibration stored beside each
dataset. Nothing is written next to the input.
"""
import hashlib
import json
from pathlib import Path

import h5py
import numpy as np

SEGMENTS = ("Forward", "Backward")
IMAGE_CHANNELS = (
    "Topography", "Deflection", "Position X", "Position Y", "Position Z",
    "X-Controller Out", "Y-Controller Out", "Z-Controller In",
    "Z-Controller PID Out", "WaveMode Baseline",
)


def _text(v):
    return v.decode() if isinstance(v, bytes) else v


def _calibrate(ds):
    """Return (float array in calibrated unit, unit, info)."""
    a = ds.attrs
    raw = ds[()]
    unit = _text(a.get("signal_calibration_unit", a.get("signal_unit", "")))
    info = dict(dtype=str(ds.dtype), n=int(raw.size), source=_text(a.get("signal_data_source", "")),
                selected=_text(a.get("signal_selected", "")), pattern=_text(a.get("signal_data_pattern", "")))
    if ds.dtype.kind == "f":
        return raw.astype(float), _text(a.get("signal_unit", unit)), info
    lo, hi = (float(x) for x in a["signal_minmax"])
    cmin, cmax = float(a["signal_calibration_min"]), float(a["signal_calibration_max"])
    info.update(raw_min=int(raw.min()) if raw.size else None, raw_max=int(raw.max()) if raw.size else None,
                full_scale=[lo, hi], lsb=(cmax - cmin) / (hi - lo))
    return cmin + (raw.astype(float) - lo) * (cmax - cmin) / (hi - lo), unit, info


def load(path, digest=True):
    path = Path(path)
    out = dict(path=str(path), name=path.name, channels={}, info={}, units={}, extra={})
    if digest:
        out["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    with h5py.File(path, "r") as f:
        out["file_attrs"] = {k: _text(v) if not hasattr(v, "tolist") else v.tolist() for k, v in f.attrs.items()}
        images = [k for k in f if _text(f[k].attrs.get("group_type", "")) == "image_line_based"]
        others = {k: _text(f[k].attrs.get("group_type", "")) for k in f if k not in images}
        if len(images) != 1:
            raise ValueError(f"expected one image group, found {images}")
        # The calibration group holds linear mappings only (every dataset is empty).
        out["other_groups"] = {k: dict(type=t, datasets=len(f[k]), samples=int(sum(d.size for d in f[k].values())))
                               for k, t in others.items()}
        g = f[images[0]]
        out["attrs"] = {k: (_text(v) if not hasattr(v, "tolist") else v.tolist()) for k, v in g.attrs.items()}
        for key, ds in g.items():
            if isinstance(ds, h5py.Dataset) and "signal_name" in ds.attrs:
                v, unit, info = _calibrate(ds)
                name = _text(ds.attrs["signal_name"])
                out["extra"][name] = v
                out["units"][name] = unit
                out["info"][name] = info
        for key, seg in g.items():
            if not isinstance(seg, h5py.Group):
                continue
            sname = _text(seg.attrs["segment_name"])
            shape = tuple(int(x) for x in seg.attrs["rect_axis_size"])
            for dk, ds in seg.items():
                if "signal_name" not in ds.attrs:
                    continue
                v, unit, info = _calibrate(ds)
                name = _text(ds.attrs["signal_name"])
                info["shape"] = shape
                # rect_axis_size is (points per line, lines); data are stored
                # line by line starting at the bottom-left corner.
                usable = v.size == shape[0] * shape[1] and np.isfinite(v).all()
                info["usable"] = bool(usable)
                out["channels"][(sname, name)] = v.reshape(shape[1], shape[0]) if v.size == shape[0] * shape[1] else v
                out["units"][name] = unit
                out["info"][(sname, name)] = info
    return out


def topo_nm(scan):
    return tuple(scan["channels"][(s, "Topography")] * 1e9 for s in SEGMENTS)


def find_scans(*roots):
    """Map (series, index) -> path over the input folders; names only group files."""
    import re
    found = {}
    for root in roots:
        for p in sorted(Path(root).glob("*.nhf")):
            m = re.fullmatch(r"([A-Za-z]+)_([A-Z])_(\d+)\.nhf", p.name)
            if not m:
                raise ValueError(f"unexpected file name {p.name}")
            key = (m[1], int(m[3]))
            if key in found:
                raise ValueError(f"duplicate {key}")
            found[key] = p
    return dict(sorted(found.items()))
