"""Lets the frozen `safe_scope.SafeScope` read recipes from any folder.

The frozen file looks for `src/tem_cnt_data/<split>/<stem>.toml` next to itself. Here the folder comes from the environment variable
TEM36_RECIPE_DIR (set by `use_recipes`), and the rest of `_serve` is the frozen one, line for line. The simulator still runs in its own
process and still refuses every request that is not in `ALLOWED`. Whoever calls this loads the recipe INSIDE that process; the
agent's side holds only a pipe.
"""
import json
import os
import pathlib
import tomllib

import numpy as np

from . import FROZEN  # noqa: F401  (puts frozen/ on sys.path)
import safe_scope as S


def _serve(pipe, name, seed, n):
    import temtwin
    split, stem = name.split("-")
    root = pathlib.Path(os.environ["TEM36_RECIPE_DIR"])
    fname = json.loads(os.environ.get("TEM36_RECIPE_MAP", "{}")).get(stem, f"{stem}.toml")      # odd file names are given a safe alias, see tem36/hidden.py
    text = (root / fname).read_text()
    scene = tomllib.loads(text).get("name", name)        # the simulator looks the scene up by the recipe's own `name` field
    scope, _ = temtwin.open(scene, samples=[text], seed=seed, n=n)
    pipe.send(("ok", None))
    while True:
        try:
            op, args = pipe.recv()
        except EOFError:
            return
        try:
            if op not in S.ALLOWED:
                raise PermissionError(op)
            if op == "set":
                S._check(args[0])
            if op == "get" and args[0].startswith(S.BLOCKED):
                raise KeyError(args[0])
            r = scope.t if op == "t" else getattr(scope, op)(*args)
            if op == "acquire":
                r = (np.array(r.data), r.t, r.exposure, {k: v for k, v in r.controls.items() if not k.startswith(S.BLOCKED)}, dict(r.console))
            pipe.send(("ok", r))
        except Exception as e:
            pipe.send(("err", (type(e).__name__, str(e))))


def use_recipes(folder, files=None):
    """Make every SafeScope opened from now on read `<folder>/<stem>.toml` (stem = S1, S2, ...), or `<folder>/<files[stem]>` for aliased names."""
    os.environ["TEM36_RECIPE_DIR"] = str(pathlib.Path(folder).resolve())
    os.environ["TEM36_RECIPE_MAP"] = json.dumps(files or {})
    S._serve = _serve
