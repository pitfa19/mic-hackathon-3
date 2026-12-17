"""Check one local file against a pinned public receipt without decoding it.

Run python3 tools/verify_input.py TASK PUBLISHED_NAME LOCAL_PATH.
This checks byte identity only. It grants no evaluation or data access.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat


def verify(path, receipt):
    path = Path(path)
    before = path.lstat()
    if not stat.S_ISREG(before.st_mode) or before.st_size != receipt["size"]:
        raise ValueError("Expected a complete regular file")
    sha = hashlib.sha256()
    md5 = hashlib.md5(usedforsecurity=False) if "md5" in receipt else None
    with path.open("rb") as stream:
        if not os.path.samestat(before, os.fstat(stream.fileno())):
            raise ValueError("File changed before opening")
        for chunk in iter(lambda: stream.read(4 * 1024 * 1024), b""):
            sha.update(chunk)
            if md5:
                md5.update(chunk)
        after = path.lstat()
        if (not os.path.samestat(before, after)
                or before.st_mtime_ns != after.st_mtime_ns
                or before.st_ctime_ns != after.st_ctime_ns):
            raise ValueError("File changed while verifying")
    if sha.hexdigest() != receipt["sha256"]:
        raise ValueError("SHA256 mismatch")
    if md5 and "md5:" + md5.hexdigest() != receipt["md5"]:
        raise ValueError("Published MD5 mismatch")
    return sha.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task")
    parser.add_argument("name")
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    records = json.loads(Path(__file__).with_name("public_inputs.json").read_text())
    matches = [r for r in records if (r["task"], r["name"]) == (args.task, args.name)]
    if len(matches) != 1:
        parser.error("Expected one matching task and published name")
    print(args.task, args.name, verify(args.path, matches[0]))


if __name__ == "__main__":
    main()
