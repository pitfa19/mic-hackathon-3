import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import frane_replays
import reproduce

ROOT = frane_replays.ROOT
SMALL = min(frane_replays.MANIFEST, key=lambda t: len(frane_replays.MANIFEST[t]["files"]))


class Manifest(unittest.TestCase):
    def test_scope_and_anchors(self):
        self.assertFalse(frane_replays.MANIFEST.keys() & reproduce.MANIFEST.keys())
        self.assertNotIn("3.8", frane_replays.MANIFEST)
        for task, meta in frane_replays.MANIFEST.items():
            with self.subTest(task=task):
                self.assertEqual(set(meta), {"scope", "entry", "files"})
                self.assertTrue(meta["scope"].strip())
                self.assertIn(meta["entry"], meta["files"])
                for name, digest in meta["files"].items():
                    frane_replays._safe(name)
                    self.assertRegex(digest, r"^[0-9a-f]{64}$")

    def test_limited_scopes_stay_limited(self):
        for task, words in (("1.11", "public saved fold metrics"), ("1.22", "not a full experiment")):
            if task in frane_replays.MANIFEST:
                self.assertIn(words, frane_replays.MANIFEST[task]["scope"].lower())

    def test_all_packs_verify(self):
        for task in frane_replays.MANIFEST:
            with self.subTest(task=task):
                frane_replays.verify(task)


class Tamper(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        src = ROOT / "tasks" / SMALL / "reproduction"
        self.pack = self.tmp / "tasks" / SMALL / "reproduction"
        shutil.copytree(src, self.pack, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        self.manifest = json.loads(json.dumps(frane_replays.MANIFEST))
        self.data = next(n for n in self.manifest[SMALL]["files"] if n != "replay.py")

    def run_pack(self):
        return frane_replays.replay(SMALL, self.tmp, self.manifest)

    def fails(self, message):
        with self.assertRaisesRegex(frane_replays.PackError, message):
            self.run_pack()

    def test_clean_copy_passes(self):
        self.assertTrue(self.run_pack())

    def test_edited_data_fails(self):
        with (self.pack / self.data).open("ab") as f:
            f.write(b"\n")
        self.fails("digest mismatch")

    def test_edited_entry_fails(self):
        with (self.pack / "replay.py").open("a") as f:
            f.write("\n# edit\n")
        self.fails("digest mismatch for replay.py")

    def test_missing_file_fails(self):
        (self.pack / self.data).unlink()
        self.fails("missing file")

    def test_missing_pack_fails(self):
        shutil.rmtree(self.pack)
        self.fails("missing pack")

    def test_unlisted_file_fails(self):
        (self.pack / "extra.csv").write_text("x\n")
        self.fails("unlisted files extra.csv")

    def test_entry_must_be_anchored(self):
        del self.manifest[SMALL]["files"]["replay.py"]
        self.fails("entry point is not anchored")

    def test_unsafe_names_fail(self):
        for name in ("../escape.py", "/etc/passwd", "a\\b"):
            with self.subTest(name=name):
                self.manifest[SMALL]["files"] = {name: "0" * 64, "replay.py": "0" * 64}
                self.fails("unsafe file name")
                with self.assertRaises(frane_replays.PackError):
                    frane_replays._safe(name)

    def test_failing_replay_is_reported_not_passed(self):
        entry = self.pack / "replay.py"
        entry.write_text("import sys\nprint('PASS')\nsys.exit(3)\n")
        self.manifest[SMALL]["files"]["replay.py"] = hashlib.sha256(entry.read_bytes()).hexdigest()
        self.fails("exit status 3")

    def test_replay_that_modifies_pack_fails(self):
        entry = self.pack / "replay.py"
        entry.write_text("from pathlib import Path\n(Path(__file__).parent / 'new.txt').write_text('x')\n")
        self.manifest[SMALL]["files"]["replay.py"] = hashlib.sha256(entry.read_bytes()).hexdigest()
        self.fails("unlisted files new.txt")


class CommandLine(unittest.TestCase):
    def run_cli(self, *args, flags=("-B",)):
        with tempfile.TemporaryDirectory() as cwd:
            return subprocess.run([sys.executable, *flags, str(ROOT / "tools/reproduce.py"), *args],
                                  cwd=cwd, capture_output=True, text=True, env={**os.environ, "PYTHONPATH": ""})

    def test_frane_summary_under_optimize_from_foreign_cwd(self):
        n = len(frane_replays.MANIFEST)
        result = self.run_cli("--frane", flags=("-O", "-B"))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(f"{n}/{n} packaged replays passed (Frane)", result.stdout)
        self.assertNotIn("recorded comparisons", result.stdout)

    def test_mixed_ids_with_details_report_separately(self):
        result = self.run_cli("1.1", SMALL, "--details")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("1/1 recorded comparisons passed (Fabijan)", result.stdout)
        self.assertIn("1/1 packaged replays passed (Frane)", result.stdout)

    def test_sources_scope_note(self):
        result = self.run_cli(SMALL, "--sources", "/nonexistent")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Fabijan's comparisons only", result.stderr)

    def test_bad_choices_rejected(self):
        for args in ((), ("--all", "--frane"), ("--frane", "1.1"), ("3.8",)):
            with self.subTest(args=args):
                self.assertEqual(self.run_cli(*args).returncode, 2)


if __name__ == "__main__":
    unittest.main()
