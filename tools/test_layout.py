"""Verify the physical layout and the compatibility map without importing any solution."""
import json
from pathlib import Path
import unicodedata
import unittest

import board
import prepare


class LayoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.paths = json.loads((board.ROOT / "tools/paths.json").read_text())
        cls.tasks = board.records()

    def test_map_is_complete_and_portable(self):
        names = set()
        for old, new in self.paths.items():
            prepare.relative(old)
            name = unicodedata.normalize("NFD", new).casefold()
            self.assertNotIn(name, names, new)
            names.add(name)
            path = prepare.source(board.ROOT, prepare.relative(new))
            self.assertEqual(path, board.ROOT / new)
            if new.startswith("tasks/"):
                self.assertIn(new.split("/")[1], board.FOLDERS.values())
        self.assertEqual(len(names), 2496)

    def test_contributions(self):
        for folder in board.INDEX["lovro_dirs"]:
            task = folder.removeprefix("t")
            self.assertTrue((board.ROOT / "tasks" / board.FOLDERS[task] / "solutions/lovro").is_dir())
        for task in board.INDEX["frane_dirs"].values():
            self.assertTrue((board.ROOT / "tasks" / board.FOLDERS[task] / "solutions/frane").is_dir())
        self.assertIn("tasks/1.11-frane/solutions/frane/HANDOFF.md", self.paths.values())

    def test_compatibility_coverage(self):
        for t in self.tasks:
            if t in prepare.HOLD:
                with self.assertRaises(ValueError):
                    prepare.selection(board.ROOT, t)
                continue
            files = prepare.selection(board.ROOT, t)
            for old, new in self.paths.items():
                if new.startswith(f"tasks/{board.FOLDERS[t]}/") and not old.startswith("swarm/"):
                    self.assertEqual(files.get(Path(old)), board.ROOT / new, old)
            for path in files.values():
                self.assertFalse(path.is_relative_to(board.ROOT / "archive"))

    def test_team_has_one_lead_per_nonheld_task(self):
        for t, record in self.tasks.items():
            self.assertEqual(record["owner"] is None, t in board.HOLD, t)


if __name__ == "__main__":
    unittest.main()
