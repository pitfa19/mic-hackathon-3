"""Run with python3 -B .agents/skills/mic3-form/scripts/test_packet.py."""
from copy import deepcopy
import json
from pathlib import Path
import re
import tempfile
import unittest

import packet


class FormTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.repo = self.root / "source"
        for t in ("2.1", "2.10", "3.10", "3.12"):
            p = self.repo / "tasks" / t
            p.mkdir(parents=True)
            (p / "task.json").write_text(json.dumps({"id": t, "title": t, "owner": "Test"}))
        self.d = packet.scaffold(self.repo, "2.10")
        self.git = "https://github.com/test/demo/"
        self.sha = "a" * 40
        self.d.update(description="Sample owner text. Test-only result.", modality_tags=["SPM/AFM"],
                      links={"repo": self.git + "tree/" + self.sha + "/tasks/2.10",
                             "video": "https://youtu.be/0123456789A",
                             "paper": self.git + "blob/" + self.sha + "/tasks/2.10/paper.pdf"},
                      results_source_note="External test archive", team_size=3, pages=2, video_seconds=120)
        for group in ("declared", "verified"):
            self.d[group] = dict.fromkeys(self.d[group], True)

    def errors(self, **kw):
        return packet.gaps(dict(self.d, **kw), self.repo, False)

    def test_exact_task(self):
        for t in ("2.1", "2.10", "3.10", "3.12", "0.00"):
            self.assertEqual(t, packet.scaffold(self.repo, t)["problem_number"])
        for t in (2.1, "2.100", "../2.10", "3.0"):
            with self.assertRaises(ValueError):
                packet.scaffold(self.repo, t)
        self.assertTrue(self.errors(problem_number="2.1"))

    def test_empty_packet_and_review(self):
        self.assertTrue(packet.gaps(packet.scaffold(self.repo, "2.10"), self.repo))
        self.assertEqual([], self.errors())
        self.assertTrue(packet.gaps(self.d, self.repo))
        self.d["review_digest"] = packet.digest(self.d)
        self.assertEqual([], packet.gaps(self.d, self.repo))
        self.d["links"]["video"] = "https://youtu.be/A123456789B"
        self.assertTrue(packet.gaps(self.d, self.repo))

    def test_limits_and_permissions(self):
        self.assertFalse(self.errors(description="A" * 500, video_seconds=180, pages=1))
        for kw in (dict(description="A" * 501), dict(description="A" * 499 + "🔬"),
                   dict(pages=3), dict(team_size=True), dict(video_seconds=180.1),
                   dict(modality_tags=[]), dict(receipt="prior"), dict(results_commit="deadbee")):
            self.assertTrue(self.errors(**kw), kw)
        for section in ("declared", "verified"):
            for key in self.d[section]:
                self.assertTrue(self.errors(**{section: dict(self.d[section], **{key: False})}))

    def test_bad_links(self):
        for v in ("https://drive.google.com/drive/folders/123", "https://youtube.com/playlist?list=foo",
                  "file:///tmp/film.mp4", "https://localhost/film", "https://user@host.org/a",
                  "https://youtu.be/0123456789A?token=redacted", "https://drive.google.com/open?id=123",
                  "https://host.org/film-DRAFT.mp4", "https://tally.so/r/abc"):
            self.assertTrue(self.errors(links=dict(self.d["links"], video=v), alternate_delivery_note="test"), v)
        for field in packet.FIELDS:
            d = deepcopy(self.d["links"])
            d[field] = ""
            self.assertTrue(self.errors(links=d))
        d = dict(self.d["links"], repo=self.git + "tree/main")
        self.assertTrue(self.errors(links=d))

    def test_google_file_aliases(self):
        u = "https://drive.google.com/file/d/reviewFile"
        d = dict(self.d["links"], video=u + "/view?usp=sharing", paper=u)
        self.assertTrue(self.errors(links=d, alternate_delivery_note="Alternate video"))
        d["paper"] = "https://docs.google.com/document/d/reviewFile/edit"
        self.assertTrue(self.errors(links=d, alternate_delivery_note="Alternate video"))
        for vid in re.findall(r"drive\.google\.com/file/d/([\w-]+)", packet.PREVIEW_LIST.read_text()):
            d = dict(self.d["links"], video="https://drive.google.com/file/d/" + vid + "/view?usp=sharing")
            self.assertTrue(self.errors(links=d, alternate_delivery_note="Alternate video"))

    def test_release_mismatch(self):
        d = dict(self.d["links"], paper=self.d["links"]["paper"].replace(self.sha, "b" * 40))
        self.assertTrue(self.errors(links=d, alternate_delivery_note="Video on another host"))
        self.assertFalse(self.errors(links=d, separate_release_note="Verified separate paper revision"))

    def test_store_privately(self):
        with self.assertRaises(ValueError):
            packet.private_path(self.repo / "answers.json", self.repo)
        path = packet.private_path(self.root / "answers.json", self.repo)
        packet.save(path, self.d)
        self.assertEqual(0, path.stat().st_mode & 0o077)
        with self.assertRaises(FileExistsError):
            packet.save(path, self.d)
        self.assertEqual(self.d, packet.read(path))


if __name__ == "__main__":
    unittest.main()
