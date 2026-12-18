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
        task = self.tmp / "tasks/1.20"
        task.mkdir(parents=True)
        shutil.copy(board.ROOT / "tasks/1.20/task.json", task)
        shutil.copytree(board.ROOT / "shared/submission-kit", self.tmp / "shared/submission-kit",
                        ignore=shutil.ignore_patterns("team.local.json"))
        self.patches = [mock.patch.object(submission, "ROOT", self.tmp),
                        mock.patch.object(submission, "KIT", self.tmp / "shared/submission-kit"),
                        mock.patch.object(board, "FOLDERS", {"1.20": "1.20", "9.9": "9.9"})]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        shutil.rmtree(self.tmp)

    def test_new_scaffolds_and_check_lists_every_gap(self):
        submission.new("1.20")
        sub = self.tmp / "tasks/1.20/submission"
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

    def test_video_links_point_to_a_file(self):
        pattern = submission.LINKS["video"] + r"\Z"
        for link in ("https://drive.google.com/file/d/abc-123_X/view?usp=sharing",
                     "https://youtu.be/example", "https://www.youtube.com/watch?v=example"):
            self.assertRegex(link, pattern)
        for link in ("https://drive.google.com/drive/folders/abc",
                     "https://drive.google.com/file/d//view", "https://drive.google.com.evil/file/d/id/view"):
            self.assertNotRegex(link, pattern)

    def test_contacts_stay_out_of_scaffold(self):
        team = submission.form_team()
        team["members"][0]["name"] = "Private Worksheet Example"
        (submission.KIT / "team.local.json").write_text(json.dumps(team))
        submission.new("1.20")
        self.assertEqual(submission.form_team(), team)
        for path in submission.folder("1.20").rglob("*"):
            if path.is_file():
                self.assertNotIn(b"Private Worksheet Example", path.read_bytes())

    def test_description_limit(self):
        submission.new("1.20")
        path = self.tmp / "tasks/1.20/submission/submission.json"
        info = json.loads(path.read_text())
        info["description"] = "x" * 501
        path.write_text(json.dumps(info))
        self.assertIn("1 to 500 characters (now 501)", "\n".join(submission.gaps("1.20")))


if __name__ == "__main__":
    unittest.main()
