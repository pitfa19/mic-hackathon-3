"""Plug the full frozen detector (alarm, damage type, tip radius, surface) into the organisers' own harness.

The harness is the organisers' code, so it is not copied here. Run it from their package folder, e.g.

    PYTHONPATH=<this folder>:<this folder>/src python3 code/evaluation/score.py run \\
        --detector organiser_adapter:TipWearDetector --manifest data/gated/val/manifest.json \\
        --scans data/gated/val --out runs/pred_val

Needs the organisers' `evaluation` package on the path (their own run does that), because the type, radius and surface
models of the frozen detector use some of its helper functions. The alarm alone (tipwear.py, run_alarm.py) does not.
The alarm output of this class equals tipwear.TipWearAlarm line for line (same network, same threshold-free probability).

NOTE: do not rerun the final validation scoring of this entry: it was done once, after the freeze.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE / "src") not in sys.path:
    sys.path.insert(0, str(HERE / "src"))

from detector import PhyStreamDetector as TipWearDetector  # noqa: E402,F401  (frozen file)
