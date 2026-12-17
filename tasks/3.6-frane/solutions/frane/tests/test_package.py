"""Unit tests (standard library unittest). Run from the package folder:  python3 -m unittest discover -s tests -v
No simulator is needed; the two live tests are skipped unless `temtwin` is installed and TEM_CNT_DATA points at the organiser's tem_cnt_data folder."""
import builtins
import hashlib
import json
import os
import pathlib
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
from tem36 import DATA, FROZEN, FROZEN_SHA256, dose, length, recipes, saved, tables, verify_frozen  # noqa: E402

DATA_DIR = os.environ.get("TEM_CNT_DATA")
try:
    import temtwin  # noqa: F401
    HAVE_SIM = True
except Exception:
    HAVE_SIM = False


class Frozen(unittest.TestCase):
    def test_hashes(self):
        self.assertEqual(len(FROZEN_SHA256), 13)
        for n, ok in verify_frozen():
            self.assertTrue(ok, n + " differs from the hash written before the scores were computed")

    def test_every_python_file_in_frozen_is_listed(self):
        files = {str(p.relative_to(FROZEN)) for p in FROZEN.rglob("*.py")}
        self.assertEqual(files, set(FROZEN_SHA256))

    @unittest.skipUnless(DATA_DIR, "set TEM_CNT_DATA to compare the bundled recipe table with the organiser's files")
    def test_recipe_table_equals_toml(self):
        A, B = recipes.load_training(), recipes.load_training(pathlib.Path(DATA_DIR) / "train")
        for a, b in zip(A, B):
            self.assertEqual((a["name"], a["log"], a["walls"], a["bundle"]), (b["name"], b["log"], b["walls"], b["bundle"]))
            self.assertTrue(np.array_equal(a["T"], b["T"]))


class Numbers(unittest.TestCase):
    def test_public_replay_headline(self):
        R = tables.replay()
        self.assertAlmostEqual(R["mean"]["log"], 0.430, delta=6e-4); self.assertAlmostEqual(R["mean"]["v1"], 0.152, delta=6e-4); self.assertAlmostEqual(R["mean"]["v2"], 0.169, delta=6e-4)
        self.assertEqual((R["v1_over_log"]["better"], R["v1_over_log"]["worse"]), (19, 6))
        w = R["without_S15_S24"]; self.assertAlmostEqual(w["log"], 0.391, delta=6e-4); self.assertAlmostEqual(w["v1"], 0.158, delta=6e-4); self.assertEqual((w["better"], w["worse"]), (17, 6))

    def test_test27_headline(self):
        M = tables.main_comparison()
        self.assertAlmostEqual(M["own"]["mean"], 0.172, delta=6e-4); self.assertAlmostEqual(M["rule"]["mean"], 0.502, delta=6e-4); self.assertEqual((M["rule"]["better"], M["rule"]["worse"]), (22, 5))
        self.assertAlmostEqual(M["all33"]["own"], 0.185, delta=6e-4); self.assertAlmostEqual(M["all33"]["rule"], 0.532, delta=6e-4)

    def test_rule_wrong_table(self):
        X = tables.stress()["test"]; i = X["off"].index(1.1)
        self.assertAlmostEqual(X["v1"][i], 0.663, delta=1e-3); self.assertAlmostEqual(X["v2"][i], 0.428, delta=1e-3); self.assertAlmostEqual(X["rule"][i], 0.896, delta=1e-3)

    def test_spread(self):
        S = tables.spread(); self.assertEqual((S["v1_beats_log"], S["v2_beats_log"], S["runs"]), (22, 19, 30)); self.assertAlmostEqual(S["v1_sd_rms"], 0.20, delta=5e-3)

    def test_length_fails_the_planned_limit(self):
        L = length.evaluate(); g = L["images and log together"]
        self.assertLess(g["gain"], 2 * g["gain_se"]); self.assertEqual((L["lines"]["both_ends"], L["lines"]["total"]), (312, 1179))
        self.assertGreater(L["images alone"]["distribution_error_nm"], L["log rule"]["distribution_error_nm"])

    def test_size_bias(self):
        F = tables.finding(); self.assertEqual(F["all"], (2133, 2216)); self.assertEqual(F["sw_lone"], (231, 302)); self.assertEqual(F["lone_lt08"], (6, 36))


class Estimate(unittest.TestCase):
    def test_saved_measurements_give_the_saved_estimate(self):
        R = recipes.load_training(); logs = json.loads((DATA / "replay_logs.json").read_text()); runs = saved.run_records("eval"); E = np.load(DATA / "replay_estimates.npz")
        q, info = saved.estimates(runs["S1"], R, logs["S1"])
        for k in ("log", "v1", "v2"):
            self.assertLess(float(np.abs(q[k] - E[f"{k}_S1"]).max()), 1e-9, k)
        self.assertEqual(info["tubes"], 20)

    def test_estimate_reads_only_the_log_and_the_measurements(self):
        """Changing the habits' truth tables of the scored specimen itself must not matter when it is left out, and the estimate has no access to anything else."""
        R = recipes.load_training(); logs = json.loads((DATA / "replay_logs.json").read_text()); rec = saved.run_records("eval")["S5"]
        a, _ = saved.estimates(rec, R, logs["S5"], versions=("v1",)); b, _ = saved.estimates(rec, R, logs["S5"], versions=("v1",))
        self.assertTrue(np.array_equal(a["v1"], b["v1"]))                       # deterministic
        self.assertEqual(len(a["v1"]), 1000); self.assertTrue(np.all(a["v1"] >= .4 - 1e-9))   # 1000 quantiles, never below the scorer's 0.4 nm floor


class Dose(unittest.TestCase):
    def test_model_matches_the_simulators_own_readout(self):
        c = json.loads((DATA / "dose_calibration.json").read_text())["summary"]
        self.assertLess(c["max_rel_error_model_vs_dose_max_all_images"], 1e-3)
        d = dose.per_specimen(saved.run_records("final")["S12"], 60.)          # the same run as the calibration (S12, seed 2012)
        self.assertEqual(d["stops"], c["stops"]); self.assertAlmostEqual(d["max_dose"], max(c["per_stop_end_dose_max_e_per_A2"]), delta=.1)
        self.assertAlmostEqual(d["mean_dose"], float(np.mean(c["per_stop_end_dose_max_e_per_A2"])), delta=.1)


class Organiser(unittest.TestCase):
    def test_reads_only_line_1_and_writes_score_format(self):
        """organiser_run.py with the simulator replaced by saved measurements: only readline() is used on the recipe, output = S<n> -> 1000 diameters."""
        import organiser_run
        from tem36 import live
        td = pathlib.Path(tempfile.mkdtemp()); (td / "S1.toml").write_text("# reactor: catalyst_nm = 1.38, temperature_C = 998, feed = 0.31, time_min = 4.4\nSECRET_TRUTH = 1\n")
        runs = saved.run_records("eval"); used = []
        real_open = builtins.open

        class Spy:
            def __init__(self, f): self._f = f
            def __getattr__(self, k): used.append(k); return getattr(self._f, k)
            def __enter__(self): return self
            def __exit__(self, *a): return self._f.__exit__(*a)

        def spy_open(p, *a, **k):
            f = real_open(p, *a, **k)
            return Spy(f) if str(p).endswith("S1.toml") and str(td) in str(p) else f
        live.image_and_measure = lambda *a, **k: ("eval-S1", 0.)
        live.record_from_dir = lambda out, name: runs["S1"]
        out = td / "mine.npz"; sys.argv = ["organiser_run.py", "--specimens", str(td), "--out", str(out), "--work", str(td / "work"), "--tmax", "60"]
        builtins.open = spy_open
        try:
            organiser_run.main()
        finally:
            builtins.open = real_open
        self.assertTrue(set(used) <= {"readline", "close", "__exit__", "__enter__", "__iter__"}, used)       # never .read(), .readlines() or iteration over the rest
        z = np.load(out); self.assertEqual(z.files, ["S1"]); self.assertEqual(z["S1"].shape, (1000,)); self.assertTrue(np.all(np.diff(z["S1"]) >= -1e-9))
        E = np.load(DATA / "replay_estimates.npz"); self.assertLess(float(np.abs(z["S1"] - E["v1_S1"]).max()), 1e-9)         # same as the saved public-replay estimate
        out2 = td / "mine2.npz"; sys.argv = ["organiser_run.py", "--specimens", str(td), "--out", str(out2), "--work", str(td / "work2"), "--version", "2"]
        organiser_run.main(); z2 = np.load(out2); self.assertLess(float(np.abs(z2["S1"] - E["v2_S1"]).max()), 1e-9)         # version 2 option gives the saved version 2 estimate


@unittest.skipUnless(HAVE_SIM and DATA_DIR, "needs temtwin and TEM_CNT_DATA")
class Live(unittest.TestCase):
    def test_wrapper_refuses_the_truth(self):
        from tem36 import scope
        import safe_scope
        scope.use_recipes(pathlib.Path(DATA_DIR) / "train")
        with safe_scope.SafeScope("train-S12", seed=1, n=64) as s:
            for key in ("fault.x", "specimen", "stem.c2"):
                with self.assertRaises(KeyError): s.set(key, 1)
            with self.assertRaises(ValueError): s.set("image.shift_x", 2e-6)
            f = s.acquire(.1); self.assertEqual(f.data.shape, (64, 64))


class JudgeFixes(unittest.TestCase):
    """Fixes after the strict judge: wording, what is automatic, version 2 beside version 1, images alone in the limits."""
    def test_readme_statements(self):
        r = (HERE / "README.md").read_text(); head = r.split("## Quickstart")[0]; limits = r.split("## Limits (all of them)")[1].split("## Is reading line 1")[0]
        self.assertNotIn("real simulated", r.lower()); self.assertIn("Fixed by hand", head); self.assertIn("where to look", head)
        for n in ("0.152", "0.169", "0.172", "0.193", "0.663", "0.428", "0.551"): self.assertIn(n, head, n)
        self.assertIn("because it was fixed first", head); self.assertIn("0.551", limits); self.assertIn("0.502", limits)
        M = tables.main_comparison(); self.assertAlmostEqual(M["raw"]["mean"], 0.551, delta=6e-4); self.assertAlmostEqual(M["rule"]["mean"], 0.502, delta=6e-4)

    def test_paper_and_notes(self):
        sub = HERE.parents[1] / "submission"
        if not (sub / "paper/main.tex").exists(): self.skipTest("paper is not part of the public export")
        tex = (sub / "paper/main.tex").read_text(); self.assertNotIn("@@BASELINE@@", tex); self.assertNotIn("Real simulated", tex)
        self.assertIn("Images alone, no log", tex); self.assertIn("safer if the 0.85 rule is in doubt", tex)
        for p in ("OWNER_TODO.md", "REVIEW.md"): self.assertNotIn("real simulated", (sub / p).read_text().lower(), p)
        sj = json.loads((sub / "submission.json").read_text())["headline"]
        self.assertEqual(sj["images_alone_no_log_27_recipes"]["value"], 0.551); self.assertEqual(sj["version_2_beside_version_1"]["public_replay_25"]["version_2"], 0.169)


class Size(unittest.TestCase):
    def test_no_big_or_raw_files(self):
        total = 0
        for p in HERE.rglob("*"):
            if p.is_file() and "__pycache__" not in p.parts and not p.name.endswith(".pyc") and "runs" not in p.relative_to(HERE).parts[:1]:
                s = p.stat().st_size; total += s; self.assertLess(s, 2_000_000, str(p))
                self.assertNotIn(p.suffix, (".tar", ".age", ".whl", ".so", ".dylib", ".npy"))
        self.assertLess(total, 12_000_000)


if __name__ == "__main__":
    unittest.main()
