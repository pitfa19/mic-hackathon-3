"""The microscope as the agent may have it. The simulator lives in a separate process; this side holds only a pipe.

So `_sim`, the noise-free `ideal` screen, `Truth` and faults cannot be reached from the agent's objects at all: they are in
another process that answers only the requests listed in ALLOWED. (It is not a sandbox: code that opens the recipe file or
imports temtwin itself could still cheat.)

    with SafeScope("train-S4") as s:  s.set({...}); f = s.acquire(1.0); f.data, f.dx, f.console
"""
import multiprocessing as mp, pathlib, re
from dataclasses import dataclass
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
SHIFT_MAX = 1e-6        # image shift cap: the code has none, a real column does
BLOCKED = ("fault.", "specimen", "stem", "view.eye", "lowdose")   # faults, sample exchange and unused modes
ALLOWED = ("t", "set", "get", "console", "wait", "move_to", "acquire")


@dataclass(frozen=True)
class Frame:
    data: np.ndarray
    t: float
    exposure: float
    controls: dict
    console: dict

    @property
    def dx(self):
        return self.console["obs.dx"]


def _check(values):
    for k, v in values.items():
        if k.startswith(BLOCKED):
            raise KeyError(f"{k} is not available to the agent")
        if k.startswith("image.shift_") and abs(v) > SHIFT_MAX:
            raise ValueError(f"image shift limited to {SHIFT_MAX * 1e6:g} um")


def _serve(pipe, name, seed, n):
    import temtwin
    split, stem = name.split("-")
    scope, _ = temtwin.open(name, samples=[(HERE / f"src/tem_cnt_data/{split}/{stem}.toml").read_text()], seed=seed, n=n)
    pipe.send(("ok", None))
    while True:
        try:
            op, args = pipe.recv()
        except EOFError:
            return
        try:
            if op not in ALLOWED:
                raise PermissionError(op)
            if op == "set":
                _check(args[0])
            if op == "get" and args[0].startswith(BLOCKED):
                raise KeyError(args[0])
            r = scope.t if op == "t" else getattr(scope, op)(*args)
            if op == "acquire":
                r = (np.array(r.data), r.t, r.exposure, {k: v for k, v in r.controls.items() if not k.startswith(BLOCKED)}, dict(r.console))
            pipe.send(("ok", r))
        except Exception as e:
            pipe.send(("err", (type(e).__name__, str(e))))


class SafeScope:
    __slots__ = ("_pipe", "_proc")

    def __init__(self, name, seed=0, n=512):
        if not re.fullmatch(r"(train|eval)-S\d+", name):
            raise ValueError(name)
        ctx = mp.get_context("spawn")
        self._pipe, child = ctx.Pipe()
        self._proc = ctx.Process(target=_serve, args=(child, name, seed, n), daemon=True)
        self._proc.start(); child.close()
        self._answer()

    def _answer(self):
        s, r = self._pipe.recv()
        if s == "err":
            raise {"KeyError": KeyError, "ValueError": ValueError, "PermissionError": PermissionError}.get(r[0], RuntimeError)(r[1])
        return r

    def _ask(self, op, *a):
        self._pipe.send((op, a)); return self._answer()

    t = property(lambda s: s._ask("t"))
    def set(self, key, value=None): self._ask("set", dict(key) if isinstance(key, dict) else {key: value})
    def get(self, key): return self._ask("get", key)
    def console(self): return self._ask("console")
    def wait(self, seconds, dt=.5): self._ask("wait", seconds, dt)
    def move_to(self, x, y): return self._ask("move_to", x, y)
    def acquire(self, exposure=None): return Frame(*self._ask("acquire", exposure))
    def close(self):
        self._pipe.close(); self._proc.join(5)
        if self._proc.is_alive(): self._proc.terminate()
    def __enter__(self): return self
    def __exit__(self, *a): self.close()
