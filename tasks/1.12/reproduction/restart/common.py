"""Load the original scorer from the sibling solution package."""
import hashlib
import importlib.util
import sys
from pathlib import Path

sys.dont_write_bytecode = True      # importing the prior package must not add files to it

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parents[1] / "solutions" / "silicon"

PRIOR_SHA = {}


def frozen():
    """The unchanged prior scorer (solutions/silicon/quality.py, `guarded`)."""
    path = PRIOR / "quality.py"
    PRIOR_SHA["quality.py"] = hashlib.sha256(path.read_bytes()).hexdigest()
    spec = importlib.util.spec_from_file_location("frozen_quality", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.guarded
