"""Only offline checks. The task programs have separate optional dependencies."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

import reproduce
import replay_sources


class ReplayTests(unittest.TestCase):
    def test_owner_coverage(self):
        records = [json.loads(p.read_text()) for p in (reproduce.ROOT / "tasks").glob("*/task.json")]
        owned = {r["id"] for r in records if r["owner"] == "Fabijan"}
        self.assertEqual(owned, set(reproduce.MANIFEST))
        for task in owned:
            folder = reproduce.ROOT / "tasks" / task
            self.assertIn(f"tools/reproduce.py {task} --details", (folder / "README.md").read_text())
            if task not in ("1.26", "2.11"):
                self.assertTrue((folder / "reproduction/README.md").is_file())
            with self.subTest(task=task):
                self.assertTrue(reproduce.replay(task))

    def test_priority_claims(self):
        a = reproduce.replay("1.1")
        self.assertEqual(a["fixed_c"], dict(geometry=0, intensity=9, ambigator=1))
        self.assertEqual(a["pool_c"]["ambigator"], 9)
        self.assertEqual(reproduce.replay("1.8")["reserved"], dict(baseline=7, learned=42, revised=42))
        sicm = reproduce.replay("1.2")
        self.assertEqual(sicm["excluding_prev"], 55)
        self.assertEqual(sicm["wins_per_14"]["prev"], 6)
        g = reproduce.replay("2.3")
        self.assertEqual(g["fixed"], dict(weighted=120, exact=56))
        self.assertEqual(g["full"], dict(weighted=120, exact=60))
        self.assertEqual(reproduce.replay("3.22"), dict(starts=14, endpoints=10, automatic=9, reviewed=10))

    def test_arithmetic_only(self):
        self.assertEqual(len(reproduce.replay("1.26")), 3)
        self.assertEqual(len(reproduce.replay("2.11")["rows"]), 4)
        for task in ("1.26", "2.11"):
            self.assertEqual(set(reproduce.MANIFEST[task]), {"scope"})

    def test_fail_closed(self):
        meta = reproduce.MANIFEST["1.2"]
        with mock.patch.dict(meta, sha256="0" * 64), self.assertRaisesRegex(ValueError, "digest"):
            reproduce.replay("1.2")
        with mock.patch.dict(meta, records=0), self.assertRaisesRegex(ValueError, "count"):
            reproduce.replay("1.2")
        with mock.patch.dict(meta, expected={}), self.assertRaisesRegex(ValueError, "scores"):
            reproduce.replay("1.2")
        with self.assertRaisesRegex(ValueError, "unmatched"):
            reproduce.microscope([dict(pair="1", arm="candidate")])

    def test_source_projection(self):
        with tempfile.TemporaryDirectory() as t:
            path = Path(t) / "comparison.csv"
            path.write_bytes(b"fixed,prediction,excluded\n0.1,0.2,other\n")
            digest = {path.name: hashlib.sha256(path.read_bytes()).hexdigest()}
            compact = b"fixed,prediction\n0.1,0.2\n"
            replay_sources.verify("2.5", path.parent, digest, compact)
            with self.assertRaisesRegex(ValueError, "differs"):
                replay_sources.verify("2.5", path.parent, digest, compact.replace(b"0.1", b"0.3"))
            path.write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError, "digest"):
                replay_sources.verify("2.5", path.parent, digest, compact)

    def test_frozen_scan_code(self):
        folder = reproduce.ROOT / "tasks/1.2/reproduction"
        files = json.loads((folder / "original.json").read_text())["files"]
        for name, digest in files.items():
            if name.startswith("fillgaps/"):
                self.assertEqual(hashlib.sha256((folder / name).read_bytes()).hexdigest(), digest, name)

    def test_cli_outside_repository(self):
        runner = reproduce.ROOT / "tools/reproduce.py"
        with tempfile.TemporaryDirectory() as t:
            for args, code in [(["--all"], 0), (["../other"], 2), (["--all", "1.1"], 2), ([], 2)]:
                result = subprocess.run([sys.executable, "-B", runner, *args], cwd=t, capture_output=True)
                self.assertEqual(result.returncode, code, result.stderr)
                if code == 0:
                    self.assertIn(b"22/22", result.stdout)


if __name__ == "__main__":
    unittest.main()
