"""Wording and numbers after the strict judge (standard library plus the package): synthetic surfaces are not called real, the default time step is unchanged and the way to energy conservation is written down, no baseline score of 0."""
import json, os, re, sys, unittest
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, ".."); sys.path.insert(0, ROOT)
from afm_twin import Tapping


def read(*p): return open(os.path.join(ROOT, *p)).read()


class TestWording(unittest.TestCase):
    def test_default_time_step_unchanged_and_documented(self):
        self.assertEqual(Tapping().dt_per_period, 256)
        self.assertEqual(Tapping(dt_per_period=1024).dt_per_period, 1024)
        r = read("README.md"); self.assertIn("Tapping(dt_per_period=1024)", r); self.assertIn("does **not** pass the tapping energy check", r)
        e = json.loads(read("results", "checks_energy_posthoc.json"))["post_hoc_fine_steps"]
        by = {x["steps_per_period"]: x["conservative_max_abs_Edis"] for x in e}
        self.assertGreater(by[256], 0.001); self.assertLess(by[1024], 0.001)

    def test_synthetic_surfaces_not_called_real(self):
        for p in (("README.md",), ("diagnosis", "REPORT2.md")):
            self.assertNotRegex(read(*p), r"(?i)gain (slope )?on a real (image|surface)"); 
        self.assertIn("synthetic particle surface", read("README.md"))
        task = os.path.join(ROOT, "..", ".."); sub = os.path.join(task, "submission")
        if os.path.exists(os.path.join(sub, "submission.json")):
            tex = open(os.path.join(sub, "paper", "main.tex")).read(); sj = json.load(open(os.path.join(sub, "submission.json")))
            self.assertNotIn("@@BASELINE@@", tex); self.assertNotRegex(tex, r"(?i)slope on a real image"); self.assertNotEqual(sj["headline"]["baseline"], 0)
            self.assertEqual(sj["headline"]["baseline"], "not tested"); self.assertNotIn("real image", sj["headline"]["cases"])
            for t in (open(os.path.join(task, "task.json")).read(), open(os.path.join(sub, "REVIEW.md")).read()): self.assertNotRegex(t, r"(?i)on a real image|real surface")


if __name__ == "__main__":
    unittest.main()
