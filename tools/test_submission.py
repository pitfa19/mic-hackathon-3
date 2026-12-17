"""Scaffold a package in a scratch copy of one task and check the gate reports its gaps."""
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest import mock

import board
import submission


class SubmissionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        task = self.tmp / "tasks/1.20-fabijan"
        task.mkdir(parents=True)
        shutil.copy(board.ROOT / "tasks/1.20-fabijan/task.json", task)
        shutil.copytree(board.ROOT / "shared/submission-kit", self.tmp / "shared/submission-kit")
        self.patches = [mock.patch.object(submission, "ROOT", self.tmp),
                        mock.patch.object(submission, "KIT", self.tmp / "shared/submission-kit"),
                        mock.patch.object(board, "FOLDERS", {"1.20": "1.20-fabijan", "9.9": "9.9-held"})]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        shutil.rmtree(self.tmp)

    def test_new_scaffolds_and_check_lists_every_gap(self):
        submission.new("1.20")
        sub = self.tmp / "tasks/1.20-fabijan/submission"
        tex = (sub / "paper/main.tex").read_text()
        self.assertIn("Measure interatomic distances in STEM", tex)
        self.assertIn("\\owner{", tex)
        gaps = "\n".join(submission.gaps("1.20"))
        for expected in ("description", "links.repo", "links.video", "results_commit", "prior_work",
                         "owner{} prose", "main.pdf", "final.mp4", "team.json"):
            self.assertIn(expected, gaps)
        with self.assertRaises(ValueError):
            submission.new("1.20")

    def test_held_tasks_cannot_submit(self):
        with mock.patch.object(board, "HOLD", {"9.9"}), self.assertRaises(ValueError):
            submission.folder("9.9")

    def test_description_limit(self):
        submission.new("1.20")
        path = self.tmp / "tasks/1.20-fabijan/submission/submission.json"
        info = json.loads(path.read_text())
        info["description"] = "x" * 501
        path.write_text(json.dumps(info))
        self.assertIn("1 to 500 characters (now 501)", "\n".join(submission.gaps("1.20")))


if __name__ == "__main__":
    unittest.main()
