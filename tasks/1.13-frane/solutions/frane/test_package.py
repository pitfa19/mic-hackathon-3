"""Package checks, stdlib only:  python3 -m unittest discover -s . -p "test_*.py"   (also runs v2/test_v2.py)"""
import json, pathlib, re, subprocess, sys, unittest
HERE = pathlib.Path(__file__).resolve().parent
FILES = [p for p in HERE.rglob("*") if p.is_file() and "__pycache__" not in p.parts and ".ipynb_checkpoints" not in p.parts]

class Package(unittest.TestCase):
    def test_no_big_files(self):
        self.assertEqual([str(p) for p in FILES if p.stat().st_size > 2_000_000], [])
    def test_no_personal_paths_or_secrets(self):
        parts = ["/Us" + "ers/", "/ho" + "me/", "mic-" + "agents", "gh" + "p_", "github" + "_pat_", "AK" + "IA[A-Z0-9]{16}", "BEGIN (RSA|OPEN" + "SSH)"]
        bad = re.compile("|".join(parts))
        hits = [str(p) for p in FILES if p.suffix in {".py", ".md", ".json", ".txt", ".ipynb", ".csv"} and bad.search(p.read_text(errors="ignore"))]
        self.assertEqual(hits, [])
    def test_no_zenodo_or_4tu_pixels(self):
        names = {p.name for p in FILES if p.suffix in {".npz", ".npy", ".spm"}}
        self.assertEqual(names, {"sbs_ps_regions.npz"})        # SBS-PS is the MIT-licensed nanosurf example, the only real map shown
    def test_entry_command_rebuilds_and_asserts(self):
        r = subprocess.run([sys.executable, str(HERE / "reproduce.py")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("real maps: ours / always-2 (of 10): (7, 9)", r.stdout)
    def test_readme_quotes_the_rebuilt_numbers(self):
        T = json.loads((HERE / "v2/results/tables.json").read_text()); a = T["newmaps_all"]; readme = (HERE / "README.md").read_text()
        for needle in ("7 of 10", "9 of 10", "5 of 7", "144", f"{a['v1']['confident_wrong']} to {a['v2']['confident_wrong']}", "0.959"):
            self.assertIn(needle, readme)
    def test_wording_after_the_judge(self):
        readme = (HERE / "README.md").read_text(); self.assertNotIn("Segment any map", readme)
        self.assertIn("only run on SBS-PS", readme); self.assertIn("even and odd rows of one scan", readme); self.assertIn("not calibrated", readme)
        src = (HERE / "frozen/data_io.py").read_text(); self.assertEqual(src.count('pass_mode="evenodd",\n        meta=dict(path=str(path), k_N_m'), 1)    # force-volume files: even/odd rows of one scan
if __name__ == "__main__":
    unittest.main()
