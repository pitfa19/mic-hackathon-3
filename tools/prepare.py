"""Rebuild one task's old layout from the current checkout, without running it.

tools/paths.json is the allowlist. Include shared helpers and the two known
sibling imports. External datasets, upstream checkouts, environments, credentials
and machine-specific paths must be supplied separately. No permissions transfer.
"""
import argparse
import json
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
HOLD = {"1.26", "2.11"}
EXTRA = {"1.20": "recon-a/fill12/common.py", "1.22": "data-access-b/scripts/bm_common.py"}
PRIVATE = re.compile(r"cookie|^jar\d*\.|^cj\.|^badger\.|secret|credential|^\.env|^auth.*\.json|token|password|\.pem$|\.jar$", re.I)
BLOCKED = {".git", "archive", "held", "vault", "obsidian", "anpit-vault", "collab-vault", *HOLD}


def relative(name):
    p = Path(name)
    if p.is_absolute() or ".." in p.parts or len(p.parts) < 2 or "\\" in name:
        raise ValueError(f"Unsafe manifest path {name}")
    return p


def source(root, path):
    f = root / path
    if f.resolve(strict=True) != f or not f.is_file():
        raise ValueError(f"Expected regular file without symlinks at {path}")
    return f


def selection(root, task):
    if not re.fullmatch(r"[123]\.\d+", task) or task in HOLD:
        raise ValueError("Unknown task or safety hold")
    records = list(root.glob(f"tasks/{task}-*/task.json"))
    if len(records) != 1:
        raise ValueError("Missing or duplicate task directory")
    folder = records[0].parent.name
    paths = json.loads(source(root, "tools/paths.json").read_text())
    index = json.loads(source(root, "tools/sources.json").read_text())
    families = {f for f, ids in index["families"].items() if task in ids.split()}
    families.update(old.split("/")[0] for old, new in paths.items() if new.startswith(f"tasks/{folder}/"))
    files = {}
    for old, new in paths.items():
        dest, src = relative(old), relative(new)
        if dest.parts[0] == "swarm":  # Research notes stay in the checkout.
            continue
        if any(s.lower() in BLOCKED or PRIVATE.search(s) for s in (*dest.parts, *src.parts)):
            continue
        if src.parts[0] == "tasks":
            if src.parts[1] != folder and old != EXTRA.get(task):
                continue
        elif src.parts[0] != "shared" or dest.parts[0] not in families:
            continue
        files[dest] = source(root, src)
    if not files:
        raise ValueError("No mapped files for this task")
    return files


def prepare(root, task, out):
    root = root.resolve()
    if not out.is_absolute() or ".." in out.parts:
        raise ValueError("Choose a fresh absolute destination")
    out = out.parent.resolve() / out.name
    if out.is_relative_to(root) or any(p.lower() in BLOCKED for p in out.parts):
        raise ValueError("Choose a destination outside the checkout and vaults")
    files = selection(root, task)
    out.mkdir(mode=0o700, parents=True, exist_ok=False)
    for old, src in files.items():
        target = out / old
        target.parent.mkdir(parents=True, exist_ok=True)
        with src.open("rb") as reader, target.open("xb") as writer:
            shutil.copyfileobj(reader, writer)
        shutil.copymode(src, target)
    # Preserve the log paths for appenders. Exclude unrelated and held records.
    (out / "swarm").mkdir(exist_ok=True)
    for name in ("results", "methods"):
        path = f"swarm/{name}.jsonl"
        with (out / path).open("x", encoding="utf-8") as log:
            for line in source(root, "archive/" + path).read_text(encoding="utf-8").splitlines():
                row = json.loads(line)
                ids = [row["task"]] if name == "results" else row["tasks_it_fits"]
                if task in ids and not HOLD.intersection(ids):
                    print(line, file=log)
    return len(files)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task")
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    try:
        count = prepare(ROOT, args.task, args.destination)
    except (ValueError, OSError, KeyError) as error:
        parser.error(str(error))
    print(f"Copied {count} mapped files and task logs to {args.destination}. External inputs are separate.")
