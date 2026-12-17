"""Edge cases of organiser_run.py with the simulator replaced by saved measurements (no simulator, no organiser data needed).
Run from the package folder:  python3 -m unittest discover -s tests -v"""
import contextlib
import io
import json
import pathlib
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
import organiser_run  # noqa: E402
from tem36 import hidden, live, recipes, saved  # noqa: E402
import estimator  # noqa: E402

LINE = "# reactor: catalyst_nm = 1.38, temperature_C = 998, feed = 0.31, time_min = 4.4\nSECRET = 1\n"
REC = saved.run_records("eval")["S1"]
E = np.load(saved.DATA / "replay_estimates.npz")


def run(files, extra=(), rec=None, fail=()):
    """files {name: text}. Returns (exit code or SystemExit message, stdout, output npz or None, calls of image_and_measure)."""
    td = pathlib.Path(tempfile.mkdtemp()); (td / "in").mkdir()
    for n, t in files.items():
        (td / "in" / n).write_text(t)
    calls = []; real = (live.image_and_measure, live.record_from_dir)

    def fake_image(recipe_dir, split, spec, outdir, seed, tmax=60., workers=2, recipe_files=None):
        calls.append((spec, seed, recipe_files, tmax)); pathlib.Path(outdir).mkdir(parents=True, exist_ok=True); return spec, 0.

    def fake_rec(out, name):
        if any(f in str(out) for f in fail):
            raise RuntimeError("simulator crashed (test)")
        return rec or REC
    live.image_and_measure, live.record_from_dir = fake_image, fake_rec
    out = td / "mine.npz"; sys.argv = ["organiser_run.py", "--specimens", str(td / "in"), "--out", str(out), "--work", str(td / "work"), *extra]
    buf = io.StringIO(); code = None
    try:
        with contextlib.redirect_stdout(buf):
            code = organiser_run.main()
    except SystemExit as e:
        code = e.code
    finally:
        live.image_and_measure, live.record_from_dir = real
    return code, buf.getvalue(), (np.load(out) if out.exists() else None), calls


class Names(unittest.TestCase):
    def test_odd_names_keys_are_stems(self):
        names = ["sample_A", "T01", "test-1", "s7", "S01", "S1"]
        code, out, z, calls = run({f"{n}.toml": LINE for n in names})
        self.assertEqual(code, 0); self.assertEqual(sorted(z.files), sorted(names)); self.assertIn("NOTE: file names that are not S<n>", out)
        for n in names: self.assertEqual(z[n].shape, (1000,)); self.assertTrue(np.all(np.isfinite(z[n])))
        al = {c[0]: c for c in calls}; self.assertEqual(len(al), len(names))                         # one distinct alias per file
        for spec, seed, files, _ in calls: self.assertRegex(spec, r"S\d+"); self.assertEqual(list(files), [spec])
        self.assertEqual(al["S1"][1], 5001); self.assertEqual(al["S01"][1], 5001)                    # normal names keep the public replay's seeds

    def test_normal_name_is_bit_identical_to_the_replay(self):
        code, out, z, calls = run({"S1.toml": LINE})
        self.assertEqual(code, 0); self.assertEqual(float(np.abs(z["S1"] - E["v1_S1"]).max()), 0.0); self.assertEqual(calls[0][:2], ("S1", 5001))
        code, out, z, _ = run({"S1.toml": LINE}, ("--version", "2")); self.assertEqual(float(np.abs(z["S1"] - E["v2_S1"]).max()), 0.0)


class LogLine(unittest.TestCase):
    def test_same_as_frozen_parser_for_normal_lines(self):
        for r in recipes.load_training():
            line = "# reactor: " + ", ".join(f"{k} = {v}" for k, v in r["log"].items()); self.assertEqual(hidden.parse_log_line(line), estimator.parse_log(line)); self.assertEqual(hidden.parse_log_line(line), r["log"])

    def test_scientific_notation_and_spacing(self):
        self.assertEqual(hidden.parse_log_line("# reactor: catalyst_nm = 1.5e-1, temperature_C = 1.0e3, feed = 3.1E-1"), dict(catalyst_nm=.15, temperature_C=1000., feed=.31))
        self.assertEqual(hidden.parse_log_line("catalyst_nm=2.0,feed=0.5")["catalyst_nm"], 2.0)
        code, out, z, _ = run({"S1.toml": "# reactor: catalyst_nm=1.38 ,temperature_C=998, feed=3.1e-1, time_min=4.4\n"})
        self.assertEqual(float(np.abs(z["S1"] - E["v1_S1"]).max()), 0.0)                              # same numbers, so same estimate as the plain line

    def test_missing_or_bad_fields_fall_back_with_a_warning(self):
        for line in ("# reactor: temperature_C = 998, feed = 0.31, time_min = 4.4\n", "# reactor: catalyst_nm = 1.38, temperature_C = 998, time_min = 4.4\n", "\n", "",
                     "# reactor: catalyst_nm = 0.0, feed = 0.3\n", "# reactor: catalyst_nm = nan\n"):
            code, out, z, _ = run({"S1.toml": line})
            self.assertEqual(code, 0, line); self.assertIn("WARNING S1", out); self.assertIn("broad prior", out); q = z["S1"]
            self.assertTrue(np.all(np.isfinite(q)) and np.all(np.diff(q) >= -1e-9) and q.min() >= .4 - 1e-9, line)

    def test_impossible_feed_is_capped_without_nan(self):
        for v in (1, 2):
            code, out, z, _ = run({"S1.toml": "# reactor: catalyst_nm = 1.0, temperature_C = 900, feed = 5, time_min = 4\n"}, ("--version", str(v)))
            self.assertEqual(code, 0); self.assertIn("capped", out); self.assertNotIn("nan", out.lower()); self.assertTrue(np.all(np.isfinite(z["S1"])))

    def test_no_tubes_found(self):
        empty = dict(REC, fits=[])
        for line in (LINE, "# reactor: temperature_C = 1\n"):
            code, out, z, _ = run({"S1.toml": line}, rec=empty); self.assertEqual(code, 0); self.assertIn("no tube was measured", out)
            self.assertTrue(np.all(np.isfinite(z["S1"])) and z["S1"].shape == (1000,) and z["S1"].min() >= .4 - 1e-9)


class NoSilentEmptyFile(unittest.TestCase):
    def test_nothing_to_do_writes_nothing(self):
        for files, extra in (({}, ()), ({"notes.txt": "x"}, ()), ({"S1.toml": LINE}, ("--only", "S9"))):
            code, out, z, _ = run(files, extra); self.assertIsInstance(code, str); self.assertIn("ERROR", code); self.assertIsNone(z)

    def test_all_fail_writes_nothing_and_partial_is_reported(self):
        code, out, z, _ = run({"S1.toml": LINE}, fail=("S1",)); self.assertIn("No output file written", code); self.assertIsNone(z); self.assertIn("ERROR S1", out)
        code, out, z, _ = run({"S1.toml": LINE, "S2.toml": LINE}, fail=("/S2",))
        self.assertEqual(code, 3); self.assertEqual(z.files, ["S1"]); self.assertIn("MISSING", out)

    def test_stale_work_is_not_reused(self):
        td = pathlib.Path(tempfile.mkdtemp()); (td / "in").mkdir(); (td / "in" / "S1.toml").write_text(LINE); calls = []
        real = live.image_and_measure; live.image_and_measure = lambda *a, **k: (calls.append(a[5]) or pathlib.Path(a[3]).mkdir(parents=True, exist_ok=True) or (a[2], 0.)); rr = live.record_from_dir; live.record_from_dir = lambda o, n: REC
        try:
            for tmax in ("60", "60", "40"):
                sys.argv = ["organiser_run.py", "--specimens", str(td / "in"), "--out", str(td / "o.npz"), "--work", str(td / "w"), "--tmax", tmax]
                with contextlib.redirect_stdout(io.StringIO()): organiser_run.main()
        finally:
            live.image_and_measure, live.record_from_dir = real, rr
        self.assertEqual(calls, [60., 40.])                                                          # the second identical run was reused, the third (other tmax) was not


if __name__ == "__main__":
    unittest.main()
