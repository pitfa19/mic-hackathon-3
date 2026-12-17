"""Package tests: frozen files, causality, streaming form, delay rule, the command line, and the saved results.

    python3 -m unittest discover -s tests          (from solutions/frane, needs numpy, scipy, torch, matplotlib)
"""
import csv
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "tests"))

import report  # noqa: E402
import run_alarm  # noqa: E402
import stats_utils as su  # noqa: E402
import tipwear  # noqa: E402
from toyscan import toy_scan  # noqa: E402


class Frozen(unittest.TestCase):
    def test_hashes_match_freeze_file(self):
        freeze = json.loads((HERE / "results/freeze.json").read_text())["sha256"]
        self.assertGreaterEqual(len(freeze), 8)
        for rel, want in freeze.items():
            self.assertEqual(hashlib.sha256((HERE / rel).read_bytes()).hexdigest(), want, rel)

    def test_thresholds_are_the_frozen_ones(self):
        t = json.loads((HERE / "results/final_scores.json").read_text())["thresholds"]
        self.assertEqual(tipwear.TAU_OFFICIAL, t["tau_official_40pooled"])
        self.assertEqual(tipwear.TAU_STRICT, t["tau_strict_1000sim"])


class Causality(unittest.TestCase):
    def test_lines_after_the_cut_cannot_change_earlier_scores(self):
        tr, rt = toy_scan(seed=1, blunt_from=90)
        p_full, _ = tipwear.run_scan(tr, rt, 1.0)
        for cut in (60, 100, 130):
            rng = np.random.default_rng(cut)
            tr2, rt2 = tr.copy(), rt.copy()
            tr2[cut + 1:] = rng.normal(0, 50, tr2[cut + 1:].shape)      # garbage after the cut
            rt2[cut + 1:] = rng.normal(0, 50, rt2[cut + 1:].shape)
            p_cut, _ = tipwear.run_scan(tr2, rt2, 1.0)
            self.assertTrue(np.array_equal(p_full[:cut + 1], p_cut[:cut + 1]), f"scores up to line {cut} changed")

    def test_scan_length_is_not_an_input(self):
        tr, rt = toy_scan(seed=2)
        short, _ = tipwear.run_scan(tr[:100], rt[:100], 1.0)
        full, _ = tipwear.run_scan(tr, rt, 1.0)
        self.assertTrue(np.array_equal(short, full[:100]))

    def test_streaming_equals_whole_scan_network(self):
        import torch
        from linenet import channels
        tr, rt = toy_scan(seed=3, blunt_from=80)
        p_stream, _ = tipwear.run_scan(tr, rt, 1.0)
        with torch.no_grad():
            c, _ = channels(tr, rt, None, 1.0)
            logit = tipwear.load_alarm_net()(torch.from_numpy(c)[None])[0, :, 0].numpy().astype(np.float64)
        p_whole = 1 / (1 + np.exp(-np.clip(logit, -60, 60) / 2))
        p_whole[:tipwear.WARMUP_LINES] = 0.0
        self.assertLess(np.abs(p_stream - p_whole).max(), 1e-5)

    def test_no_alarm_during_warm_up(self):
        tr, rt = toy_scan(seed=4)
        p, _ = tipwear.run_scan(tr, rt, 1.0, tau=0.0)
        self.assertTrue((p[:tipwear.WARMUP_LINES] == 0).all())

    def test_deterministic(self):
        tr, rt = toy_scan(seed=5)
        a, _ = tipwear.run_scan(tr, rt, 5.0)
        b, _ = tipwear.run_scan(tr, rt, 5.0)
        self.assertTrue(np.array_equal(a, b))

    def test_bad_input_is_refused(self):
        with self.assertRaises(ValueError):
            tipwear.TipWearAlarm(0.0)
        a = tipwear.TipWearAlarm(1.0)
        with self.assertRaises(ValueError):
            a.step(np.zeros(8), np.zeros(9))


class Rules(unittest.TestCase):
    def test_delay_and_outcome(self):
        self.assertEqual(tipwear.delay_and_outcome(803, 800), (3, "valid"))
        self.assertEqual(tipwear.delay_and_outcome(800, 800), (0, "valid"))
        self.assertEqual(tipwear.delay_and_outcome(100, 800), (224, "early"))
        self.assertEqual(tipwear.delay_and_outcome(-1, 800), (224, "missed"))
        with self.assertRaises(ValueError):
            tipwear.delay_and_outcome(5, -1)

    def test_clopper_pearson_limit_of_the_calibration(self):
        self.assertAlmostEqual(su.clopper_pearson_upper(38, 1000), 0.0495, places=4)
        lo, hi = su.clopper_pearson(1, 10)
        self.assertAlmostEqual(lo, 0.0025, places=3)
        self.assertAlmostEqual(hi, 0.445, places=3)

    def test_fisher(self):
        self.assertEqual(round(su.fisher_two_sided(35, 40, 33, 40), 2), 0.76)


class CommandLine(unittest.TestCase):
    def test_folder_run_writes_csv_and_ignores_labels(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            entries = []
            for i in range(2):
                tr, rt = toy_scan(n_lines=120, seed=10 + i)
                np.savez(d / f"scan_{i}.npz", height_trace=tr, height_retrace=rt)
                entries.append(dict(scan_id=f"scan_{i}", file=f"scan_{i}.npz", pixel_size_nm=1.0, onset_line=77, degradation_class=2))
            (d / "manifest_x.json").write_text(json.dumps(entries))
            out = d / "alarms.csv"
            run_alarm.main([str(d), "--out", str(out), "--save-p", str(d / "p")])
            rows = list(csv.DictReader(open(out)))
            self.assertEqual([r["scan_id"] for r in rows], ["scan_0", "scan_1"])
            self.assertEqual(rows[0]["tau"], str(tipwear.TAU_OFFICIAL))
            self.assertEqual(len(np.load(d / "p/scan_0.npy")), 120)
            p, line = tipwear.run_scan(*toy_scan(n_lines=120, seed=10), 1.0)
            self.assertEqual(int(rows[0]["alarm_line"]), line)

    def test_missing_pixel_size_stops(self):
        with tempfile.TemporaryDirectory() as d:
            tr, rt = toy_scan(n_lines=60)
            np.savez(Path(d) / "a.npz", height_trace=tr, height_retrace=rt)
            with self.assertRaises(SystemExit):
                run_alarm.main([d, "--out", str(Path(d) / "o.csv")])


class SavedResults(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.N = report.numbers()

    def test_headline(self):
        o = self.N["official"]["val"]
        self.assertEqual((o["valid"], o["early"], o["missed"]), (35, 2, 3))
        self.assertAlmostEqual(o["mean"], 74.45)
        self.assertEqual(o["median"], 3)
        self.assertEqual(o["clean_alarms"]["k"], 1)
        b = self.N["baseline"]
        self.assertEqual((b["valid"], b["mean"]), (16, 283.175))

    def test_robustness_cells_are_big_enough_and_complete(self):
        R = self.N["robustness"]
        self.assertIsNotNone(R)
        for tau in ("official", "strict"):
            for cell in ("A0", "A10", "A50"):
                self.assertGreaterEqual(R["damaged"][tau][cell]["all"]["n"], 100)
                self.assertGreaterEqual(R["damaged"][tau][cell]["abrupt"]["n"], 100)
            for cell, _ in report.CLEAN_CELLS:
                self.assertGreaterEqual(R["clean"][tau][cell]["n"], 100, cell)
            self.assertGreaterEqual(R["damaged"][tau]["B_damaged"]["n"], 100)

    def test_robustness_scans_are_new(self):
        recs = json.loads((report.RES / "robustness_records.json").read_text())
        self.assertGreaterEqual(recs["seed0"], 970000)       # earlier work used seeds below 960000 and, for training, 1,000,000+

    def test_robustness_checks_passed(self):
        c = json.loads((report.RES / "robustness_checks.json").read_text())
        self.assertTrue(c["passed"])
        self.assertLess(max(c["generator_max_abs_diff_nm"]), 1e-3)

    def test_reproduce_script_passes(self):
        import reproduce
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(reproduce.main(["--out", d]), 0)
            self.assertTrue((Path(d) / "figures/fig1.pdf").exists() and (Path(d) / "figures/fig2.pdf").exists())


if __name__ == "__main__":
    unittest.main()
