"""Only the paired Nanosurf silicon WaveMode layout. No pixel export."""
import hashlib
from pathlib import Path
import h5py
import numpy as np


def load(path):
    path = Path(path)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    result = {}
    with h5py.File(path, "r") as f:
        group = f["group_0000"]
        if not np.allclose(group.attrs["rect_axis_range"], [1e-6, 1e-6], atol=1e-12):
            raise ValueError("Requires 1 µm square scan")
        for key in group:
            if not key.startswith("subgroup_"):
                continue
            segment = group[key]
            name = segment.attrs["segment_name"]
            if name in result or tuple(segment.attrs["rect_axis_size"]) != (500,500):
                raise ValueError("Duplicate segment or wrong grid")
            topo, = [d for d in segment.values() if d.attrs.get("signal_name") == "Topography"]
            if (topo.attrs["signal_unit"] != "meter (m)" or
                    topo.attrs["signal_data_pattern"] != "uniform_bottom_left" or
                    topo.shape != (250000,) or topo.dtype.kind != "f" or
                    topo.is_virtual or topo.external):
                raise ValueError("Unsupported channel layout or units")
            z = topo[:].reshape(500,500) * 1e9
            if not np.isfinite(z).all():
                raise ValueError("Incomplete scan")
            result[name] = z
    if set(result) != {"Forward", "Backward"}:
        raise ValueError("Expected exactly one trace and retrace")
    return digest, result["Forward"], result["Backward"]


def panel(root, series):
    import re
    expected = list(range(1,9)) + (list(range(19,27)) if series == "Bob" else [])
    files = {}
    for p in Path(root).glob(series+"_*.nhf"):
        if not re.fullmatch(re.escape(series)+r"_[ABC]_\d+\.nhf", p.name):
            raise ValueError("Unexpected filename")
        index = int(p.stem.split("_")[-1])
        if index in files:
            raise ValueError("Duplicate index")
        files[index] = p
    if sorted(files) != expected:
        raise ValueError("Incomplete series")
    seen = set()
    for i in expected:
        digest, a, b = load(files[i])
        if digest in seen:
            raise ValueError("Duplicate scan")
        seen.add(digest)
        yield i, digest, a, b
