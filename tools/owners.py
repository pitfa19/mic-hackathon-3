"""Apply owner edits to task directory names and tracked links, then rebuild the board."""
import json
from pathlib import Path
import re
import subprocess
import sys

import board

ROOT = board.ROOT


def apply():
    moves = {}
    for task, old in board.FOLDERS.items():
        folder = ROOT / "tasks" / old
        record = json.loads((folder / "task.json").read_text())
        board.require(record["id"] == task and not folder.is_symlink(), f"Unexpected path {old}")
        new = board.folder_name(task, record["owner"])
        if new != old:
            board.require(not (folder.parent / new).exists(), f"Destination exists: {new}")
            moves[old] = new
    if not moves:
        return
    # Match the entire directory component, so 1.1 cannot change 1.10.
    pattern = re.compile(r"(?:(?<=tasks/)|(?<=\.\./))(" + "|".join(map(re.escape, moves)) + r")(?=/)")
    targets = ["tools/paths.json", "tasks/*/task.json", "archive/swarm/*.md", "shared/*.md", "tasks/*.md"]
    files = subprocess.check_output(["git", "ls-files", "-z", "--", *targets], cwd=ROOT).decode().split("\0")
    edits = {}
    for name in filter(None, files):
        path = ROOT / name
        board.require(path.resolve() == path, f"Unsafe path {name}")
        content = path.read_text()
        updated = pattern.sub(lambda m: moves[m[0]], content)
        if updated != content:
            dest = ROOT / pattern.sub(lambda m: moves[m[0]], name)
            edits[dest] = updated
    for old, new in moves.items():
        subprocess.run(["git", "mv", "--", f"tasks/{old}", f"tasks/{new}"], cwd=ROOT, check=True)
    for path, content in edits.items():
        path.write_text(content)
    print(f"Renamed {len(moves)} task directories. Git staged the moves. Include the updated links and pages in the same commit.")


if __name__ == "__main__":
    apply()
    subprocess.run([sys.executable, "-B", "tools/board.py"], cwd=ROOT, check=True)
