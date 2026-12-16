"""Offline, synthetic fixtures only. No imports from migrated experiments."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import prepare


class PrepareTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve() / "repo"
        self.out = self.root.parent / "fresh"
        self.paths = {
            "lovro-overnight/t3.13/run.py": "tasks/3.13-frane/solutions/lovro/run.py",
            "fam/main.py": "tasks/3.13-frane/baseline/main.py",
            "fam/common.py": "shared/fam/common.py",
            "fam/other.py": "tasks/3.1-frane/baseline/other.py",
            "fam/blocked.py": "archive/held/fam/blocked.py",
            "fam/h.py": "tasks/2.11-frane/solutions/h.py",
            "recon-a/fill12/common.py": "tasks/1.2-frane/solutions/fill12/common.py",
        }
        for name in ("jar1.txt", "cj.txt", "badger.json", "cookies.txt"):
            self.paths["fam/" + name] = "shared/fam/" + name
        for path in self.paths.values():
            self.put(path, "raise RuntimeError")
        for task in ("3.13", "1.20", "2.11", "1.26"):
            self.put(f"tasks/{task}-frane/task.json", "{}")
        self.put("tools/sources.json", '{"families":{"fam":"3.13"}}')
        self.put("archive/swarm/results.jsonl", '{"task":"3.13"}\n{"task":"3.1"}\n')
        self.put("archive/swarm/methods.jsonl", '{"tasks_it_fits":["3.13","2.11"]}\n')

    def put(self, path, text):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text)

    def build(self, task="3.13", out=None):
        self.put("tools/paths.json", json.dumps(self.paths))
        return prepare.prepare(self.root, task, out or self.out)

    def test_isolated_copy(self):
        self.assertEqual(self.build(), 3)
        for p in ("fam/main.py", "fam/common.py", "lovro-overnight/t3.13/run.py"):
            self.assertEqual((self.out / p).read_text(), "raise RuntimeError")
        self.assertEqual((self.out / "swarm/results.jsonl").read_text(), '{"task":"3.13"}\n')
        self.assertEqual((self.out / "swarm/methods.jsonl").read_text(), "")
        with self.assertRaises(FileExistsError):
            self.build()

    def test_sibling(self):
        self.assertEqual(self.build("1.20"), 1)
        self.assertTrue((self.out / "recon-a/fill12/common.py").is_file())

    def test_reject(self):
        for task in ("1.26", "2.11", "../3.13", "9.0"):
            with self.assertRaises(ValueError):
                self.build(task)
        for out in (Path("relative"), self.root / "tmp", self.out / ".." / "escape"):
            with self.assertRaises(ValueError):
                self.build(out=out)
        self.paths["../escape"] = "tasks/3.13-frane/baseline/main.py"
        with self.assertRaises(ValueError):
            self.build()
        self.assertFalse(self.out.exists())

    def test_source_symlink(self):
        (self.root / "shared/fam/link.py").symlink_to(self.root / "tools/sources.json")
        self.paths["fam/link.py"] = "shared/fam/link.py"
        with self.assertRaises(ValueError):
            self.build()


if __name__ == "__main__":
    unittest.main()
