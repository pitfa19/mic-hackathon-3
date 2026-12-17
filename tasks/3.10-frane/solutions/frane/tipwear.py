"""Tip-wear alarm for AFM scans (challenge 3.10), alarm only, no organiser code needed.

The alarm is the frozen line network of the entry (src/linenet.py, weights in models/phystream_v2.npz).
It reads one scan line at a time (trace and retrace) and keeps a memory of the lines before it, so the score on
line y can only depend on lines 0..y and on the pixel size. It never sees a later line.

    alarm = TipWearAlarm(pixel_size_nm=1.0)
    for trace_row, retrace_row in scan:          # one line at a time, in scan order
        p = alarm.step(trace_row, retrace_row)   # probability that the tip has changed by now
        if alarm.fired:                          # p reached the threshold on this line or earlier
            print("alarm on line", alarm.alarm_line)

Thresholds (frozen before the validation scans were scored, FREEZE.json):
  TAU_OFFICIAL  the organisers' rule: at most 2 alarms on the 40 public clean scans
  TAU_STRICT    at most 38 alarms on 1,000 new simulated clean scans (upper 95 % limit 4.95 %)
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
if str(HERE / "src") not in sys.path:
    sys.path.insert(0, str(HERE / "src"))

import torch  # noqa: E402

from linenet import LineNet, Stream  # noqa: E402  (frozen file, see FREEZE.json)

TAU_OFFICIAL = 0.5036087936832458
TAU_STRICT = 0.4376822103164105
WARMUP_LINES = 48        # no alarm before this line: the network needs a few lines of context
WEIGHTS = HERE / "models/phystream_v2.npz"
torch.set_num_threads(1)

_NET_CACHE: dict = {}


def load_alarm_net(path: Path | str = WEIGHTS) -> LineNet:
    """The alarm network from plain arrays (no pickles). Weights of the type and radius models are not read."""
    key = str(path)
    if key not in _NET_CACHE:
        with np.load(path, allow_pickle=False) as z:
            w = {k[len("alarm."):]: torch.from_numpy(np.array(z[k])) for k in z.files if k.startswith("alarm.")}
        net = LineNet(w["conv.0.weight"].shape[0], w["emb.weight"].shape[0])
        net.load_state_dict(w)
        _NET_CACHE[key] = net.eval()
    return _NET_CACHE[key]


def probability(logit: float) -> float:
    """Network output to probability, as in the frozen detector (sigmoid of half the logit, clipped)."""
    return 1.0 / (1.0 + math.exp(-max(-60.0, min(60.0, float(logit))) / 2.0))


class TipWearAlarm:
    """Causal alarm for one scan. Create a new one for each scan."""

    def __init__(self, pixel_size_nm: float, tau: float = TAU_OFFICIAL, weights: Path | str = WEIGHTS):
        if not (pixel_size_nm > 0):
            raise ValueError("pixel_size_nm must be positive")
        self.tau = float(tau)
        self.pixel_size_nm = float(pixel_size_nm)
        self._stream = Stream(load_alarm_net(weights), self.pixel_size_nm)
        self.p: list[float] = []
        self.alarm_line = -1

    @property
    def fired(self) -> bool:
        return self.alarm_line >= 0

    @torch.no_grad()
    def step(self, trace_row, retrace_row) -> float:
        """Feed the next line (trace and retrace height rows, in nm). Returns the alarm probability for this line."""
        tr = np.array(trace_row, dtype=np.float32)
        rt = np.array(retrace_row, dtype=np.float32)
        if tr.ndim != 1 or tr.shape != rt.shape:
            raise ValueError("trace and retrace rows must be 1-D and of equal length")
        logit = float(self._stream.step(tr, rt)[0])      # every line is fed, also the warm-up ones
        line = len(self.p)
        p = 0.0 if line < WARMUP_LINES else probability(logit)
        self.p.append(p)
        if self.alarm_line < 0 and p >= self.tau:
            self.alarm_line = line
        return p


def run_scan(trace, retrace, pixel_size_nm: float, tau: float = TAU_OFFICIAL):
    """Stream a whole scan, line by line. Returns (p per line, first alarm line or -1)."""
    trace, retrace = np.asarray(trace), np.asarray(retrace)
    if trace.shape != retrace.shape or trace.ndim != 2:
        raise ValueError("trace and retrace must be 2-D arrays of the same shape")
    alarm = TipWearAlarm(pixel_size_nm, tau)
    for y in range(trace.shape[0]):
        alarm.step(trace[y], retrace[y])
    return np.array(alarm.p), alarm.alarm_line


def delay_and_outcome(alarm_line: int, onset_line: int, n_lines: int = 1024):
    """The organisers' rule: valid = alarm at or after the onset; early or missed pay the rest of the scan."""
    if onset_line < 0:
        raise ValueError("delay is defined for damaged scans only")
    if alarm_line < 0:
        return n_lines - onset_line, "missed"
    if alarm_line < onset_line:
        return n_lines - onset_line, "early"
    return alarm_line - onset_line, "valid"
