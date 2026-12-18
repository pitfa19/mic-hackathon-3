"""Offline regression checks for the handovers. Never import experiment code."""
from collections import Counter
import copy
import json
from pathlib import Path
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

import board
import prepare


class HandoverTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tasks = board.records()
        cls.refs = board.inventory(cls.tasks)
        cls.pages = board.build()

    def test_published_pages_match(self):
        board.validate(self.pages)
        for path, content in self.pages.items():
            self.assertEqual((board.ROOT / path).read_text(), content, path)

    def test_one_row_per_task_and_one_worklist(self):
        pattern = r"(?m)^\| \[(\d+\.\d+) [^\]]+\]\((?:\.\./)?tasks/\1/\) \| "
        expected = Counter(self.tasks.keys())
        self.assertEqual(len(expected), 62)
        self.assertEqual(Counter(re.findall(pattern, self.pages["tasks/README.md"])), expected)
        lists = "\n".join(s for p, s in self.pages.items() if p.startswith("team/"))
        self.assertEqual(Counter(re.findall(pattern, lists)), expected)

    def test_audit_and_delivery_coverage(self):
        audit = (board.ROOT / "REPRODUCIBILITY.md").read_text()
        guide = (board.ROOT / "SUBMISSION.md").read_text()
        anchors = re.findall(r'<a id="task-([0-9]+-[0-9]+)">', audit)
        self.assertEqual(Counter(anchors), Counter(t.replace(".", "-") for t in self.tasks))
        listed = re.findall(r"(?m)^\| \[(\d+\.\d+)\]\(tasks/\1/\)", guide)
        self.assertEqual(Counter(listed), Counter(t for t, x in self.tasks.items() if x["owner"] == "Fabijan"))
        for t in self.tasks:
            self.assertIn(f"REPRODUCIBILITY.md#task-{t.replace('.', '-')}", self.pages[f"tasks/{t}/README.md"])
        for link in re.findall(r"\]\(([^)]+)\)", audit + guide):
            if not link.startswith("https://"):
                self.assertTrue((board.ROOT / link.split("#")[0]).exists(), link)

    def test_reassignment_moves_worklist_once(self):
        edited = copy.deepcopy(self.tasks)
        edited["1.2"]["owner"] = "Lovro"
        pages = board.team_pages(edited)
        self.assertIn(f"(../tasks/{board.FOLDERS['1.2']}/)", "\n".join(pages["team/LOVRO.md"]))
        self.assertNotIn(f"(../tasks/{board.FOLDERS['1.2']}/)", "\n".join(pages["team/UNASSIGNED.md"]))

    def test_numeric_paths_survive_reassignment(self):
        for task, row in self.tasks.items():
            self.assertEqual(board.FOLDERS[task], task)
            self.assertEqual(board.folder_name(task, row["owner"]), task)
        self.assertEqual(board.folder_name("1.2", "Lovro"), "1.2")
        with self.assertRaises(ValueError):
            board.folder_name("1.11", "Fabijan")
        with self.assertRaises(ValueError):
            board.folder_name("1.26", None)

    def test_complete_handover(self):
        for t, x in self.tasks.items():
            page = self.pages[f"tasks/{board.FOLDERS[t]}/README.md"]
            for key in ("brief", "goal", "best", "scoring", "findings", "data", "reproduce", "submission"):
                self.assertIn(x[key], page)
            self.assertIn(x["next"][0], page)
            self.assertIn("](RESULTS.md)", page)
            self.assertLess(len(page.split()), 650)
            begin, end = map(int, re.search(r"#L(\d+)-L(\d+)", x["brief"]).groups())
            fragment = board.lines("shared/brief/problems.md")[begin-1:end]
            self.assertRegex(fragment[0], rf"^## {re.escape(t)}(?:\.|\s)")
            self.assertFalse(any(s.startswith("## ") for s in fragment[1:]))

    def test_preserve_pause_and_reservations(self):
        self.assertEqual(Counter(map(board.activity, self.tasks)),
                         {"Paused": 53, "Reserved": 1, "Deferred": 6, "Slack parked": 2})
        self.assertEqual(self.tasks["1.11"]["owner"], "Frane")
        for t in ("1.26", "2.11"):
            self.assertNotIn(t, board.HOLD)
            self.assertIn(self.tasks[t]["owner"], board.TEAM[:3])
            self.assertNotEqual(self.tasks[t]["evidence"], "held")
            self.assertNotIn("tools/prepare.py", self.pages[f"tasks/{board.FOLDERS[t]}/README.md"])

    def test_reported_tables_match_the_archive(self):
        archive = (board.ROOT / "archive/held/gyms-data/RESULTS-211-126.md").read_text()
        for task, count in (("1.26", 3), ("2.11", 4)):
            folder = board.ROOT / "tasks" / board.FOLDERS[task] / "results/score-check"
            table = (folder / "reported.md").read_text().split("\n\n", 1)[1]
            self.assertEqual(len(table.splitlines()), count + 2)
            self.assertIn(table, archive)

    def test_dashboard_accounts_for_all_assignments(self):
        rows = board.progress_rows(self.tasks, self.refs)
        svg = ElementTree.fromstring(self.pages["team/progress.svg"])
        self.assertIn("](team/progress.svg)", self.pages["README.md"])
        self.assertEqual(sum(rows["Team"].values()), len(self.tasks) - len(board.HOLD))
        self.assertEqual(rows["Team"], sum((rows[p] for p in board.TEAM[:3]), Counter()))
        groups = svg.findall("{*}g")
        self.assertEqual(len(groups), 4)
        for (person, counts), group in zip(rows.items(), groups):
            self.assertEqual(group.find("{*}text").text, person)
            colors = Counter(bar.get("fill") for bar in group.findall("{*}rect"))
            self.assertEqual(colors, Counter({board.COLORS[k]: n for k, n in counts.items()}))

    def test_done_matches_confirmation_log_for_every_owner(self):
        counts = board.progress_rows(self.tasks, self.refs)
        expected = Counter()
        for task, row in self.tasks.items():
            path = f"tasks/{task}/submission/submission.json"
            record = board.ROOT / path
            data = json.loads(record.read_text()) if record.is_file() else {}
            logged = (data.get("problem_number") == task and data.get("status") == "submitted"
                      and bool(data.get("submitted_at")))
            self.assertEqual(board.state(row) == "Done", logged, task)
            self.assertEqual(f"]({path})" in self.pages["README.md"], logged, task)
            if logged:
                expected[row["owner"]] += 1
        for person in board.TEAM[:3]:
            self.assertEqual(counts[person]["Done"], expected[person])
        self.assertEqual(counts["Team"]["Done"], sum(expected.values()))

    def test_receipt_overrides_work_marks_without_changing_evidence(self):
        for t in ("1.11", "1.22", "3.17"):
            row = self.tasks[t].copy()
            with patch.object(board, "is_submitted", return_value=True):
                self.assertEqual(board.state(row), "Done")
            self.assertEqual(row, self.tasks[t])
        with patch.object(Path, "is_file", return_value=True):
            for entry in ({"problem_number": "1.11", "status": "submitted"},
                          {"problem_number": "1.1", "status": "submitted", "submitted_at": "2026-12-18"},
                          {"problem_number": "1.11", "status": "draft", "submitted_at": "2026-12-18"}):
                with patch.object(Path, "read_text", return_value=json.dumps(entry)):
                    self.assertFalse(board.is_submitted("1.11"))

    @patch.object(board, "is_submitted", return_value=False)
    def test_progress_transitions_and_reset(self, _submitted):
        tasks = copy.deepcopy(self.tasks)
        row = tasks["1.2"]
        row.pop("progress", None)
        before = board.progress_rows(tasks, self.refs)
        for value, label in (("working", "In progress"), ("done", "Reviewed")):
            board.set_progress(row, value)
            rows = board.progress_rows(tasks, self.refs)
            for name in ("Team", row["owner"]):
                self.assertEqual(rows[name], before[name] + Counter({label: 1}) - Counter(Reviewed=1))
            if value == "working":
                self.assertIn(f"**{label}**", "\n".join(board.dashboard(tasks, rows)))
            self.assertEqual(rows["Team"]["Done"], 0)
            self.assertIn(f" | {label} | ", board.table([row])[-1])
        board.set_progress(row, "reset")
        self.assertEqual(board.progress_rows(tasks, self.refs), before)
        self.assertEqual(row["evidence"], self.tasks["1.2"]["evidence"])
        for t in board.HOLD | board.DEFER | board.PARKED:
            with self.assertRaises(ValueError):
                board.set_progress(tasks[t], "working")
        with self.assertRaises(ValueError):
            board.set_progress(row, "unknown")

    def test_past_gains_survive_negative_followups(self):
        previous = {t for t, r in self.refs.items() if any(v == "+" for _, v in r["review"])}
        latest = {t for t, r in self.refs.items() if r["review"] and r["review"][-1][1] == "+"}
        self.assertEqual((len(previous), len(latest)), (17, 13))
        self.assertEqual(previous - latest, {"2.4", "2.5", "2.10", "3.21"})
        self.assertEqual(previous, {t for t, x in self.tasks.items() if x["evidence"] == "verified"})
        self.assertEqual(sum(any(v != "?" for _, v in r["review"]) for r in self.refs.values()), 30)

    def test_original_rows_and_versions(self):
        for t, ref in self.refs.items():
            page = self.pages[f"tasks/{board.FOLDERS[t]}/RESULTS.md"]
            if t in board.HOLD or t in prepare.HOLD:
                self.assertNotIn(".jsonl#L", page)
                continue
            for kind in ("methods", "results"):
                for i, label in ref[kind]:
                    self.assertIn(f"[{label} · {i}]", page)
                    self.assertIn(f"/{kind}.jsonl#L{i})", page)
            for _, category, path in ref["archive"]:
                self.assertIn(f"/{path})", page)
                if category != "mini":
                    self.assertEqual(re.match(r"\d+\.\d+", Path(path).name)[0], t)
        self.assertNotIn("/experiments/1.10.md", self.pages[f"tasks/{board.FOLDERS['1.1']}/RESULTS.md"])

    def test_invalid_source_and_broken_link_rejected(self):
        with self.assertRaises(ValueError):
            board.local("../")
        with self.assertRaisesRegex(ValueError, "missing"):
            board.validate({"README.md": "[bad](tasks/999/missing)"})

    def test_archive_coverage_and_no_new_external_destinations(self):
        self.assertEqual(set(board.INDEX["families"]), {p.parent.name for p in board.ROOT.glob("shared/*/BASELINE.md")})
        self.assertEqual(len(board.INDEX["reviews"]), 38)
        for path, page in self.pages.items():
            if path == "team/progress.svg":
                page = page.replace('xmlns="http://www.w3.org/2000/svg"', "", 1)
            for url in re.findall(r"https?://[^\s)]+", page):
                self.assertTrue(url.startswith(board.GH + "/"), url)
            self.assertNotRegex(page, r"(?i)(?:/Users/|/home/|BEGIN [A-Z ]*PRIVATE KEY|github_pat_|ghp_)")

if __name__ == "__main__":
    unittest.main()
