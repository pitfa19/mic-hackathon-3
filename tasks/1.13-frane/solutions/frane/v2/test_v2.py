"""Tests for the 1.13 version 2 tables: stdlib only, run from this folder: python3 -m unittest test_v2"""
import json, pathlib, subprocess, sys, unittest
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rule

def rec(k=1, status='confident', pari=0.64, dice=0.787, nb=0.777, d=1.95, sl=0.044, rw=0.085):
    return dict(vpr_k=k, vpr_low=k, vpr_high=k, vpr_status=status, slope_r2_max=sl, row_r2_max=rw,
                cand_summary=[dict(k=2, pass_ari=pari, min_dice=dice, min_nb_rel=nb, min_d=d)])

class Rule(unittest.TestCase):
    def test_fig1_dps_fires(self):   # the locked map the thresholds were set on
        self.assertEqual(rule.apply(rec()), (1, 1, 2, 'not_sure'))
    def test_each_threshold(self):
        for kw in (dict(pari=0.54), dict(dice=0.69), dict(nb=0.59), dict(d=1.79), dict(sl=0.3), dict(rw=0.3)):
            self.assertFalse(rule.fires(rec(**kw)), kw)
        for kw in (dict(pari=0.55), dict(dice=0.70), dict(nb=0.60), dict(d=1.8), dict(sl=0.299)):
            self.assertTrue(rule.fires(rec(**kw)), kw)
    def test_only_verdict_one(self):
        self.assertFalse(rule.fires(rec(k=2)))
    def test_no_candidate(self):
        r = rec(); r['cand_summary'] = []; self.assertFalse(rule.fires(r))
    def test_outcome(self):
        self.assertEqual(rule.outcome(2, 1, 1, 2, 'not_sure'), 'unsure_in_range')
        self.assertEqual(rule.outcome(3, 1, 1, 2, 'not_sure'), 'unsure_out_of_range')
        self.assertEqual(rule.outcome(2, 1, 1, 1, 'confident'), 'confident_wrong')
        self.assertEqual(rule.outcome(1, 1, 1, 1, 'spatially_incoherent'), 'right')

class Tables(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run([sys.executable, str(HERE / 'tables.py')], check=True, capture_output=True)
        cls.T = json.loads((HERE / 'results/tables.json').read_text())
    def test_real10_baseline_table(self):
        m = self.T['real10']['methods']
        self.assertEqual((m['vpr']['maps_right'], m['otsu']['maps_right'], m['vpr']['samples_right'], m['otsu']['samples_right']), (7, 9, 5, 6))
        self.assertEqual(self.T['real10']['maps_confidently_right'], 6)
    def test_rule_on_saved(self):
        self.assertEqual(self.T['rule_on_saved'], {'locked 20': ['FV_Fig1_dPS', 'PF_S15'], 'dev 27': [], 'fresh 120': []})
    def test_hard_review_matches_review_md(self):
        h = self.T['hard_review']
        self.assertEqual([h[k]['v1_exact'] for k in ('soft', 'thick', 'wear', 'similar', 'similar12')], [8, 9, 4, 8, 2])
        self.assertEqual([h[k]['v1']['confident_wrong'] for k in ('soft', 'thick', 'wear', 'similar', 'similar12')], [1, 0, 1, 1, 6])
        self.assertEqual(sum(h[k]['rule_fired_on_truth_gt1'] for k in h), 8)     # "8 wrong 1-answers become not sure"
        self.assertEqual(h['thick']['rule_fired_on_truth_1'], 2)               # "2 true nulls become not sure"
    def test_newmaps_counts(self):
        a = self.T['newmaps_all']; self.assertEqual(a['n'], 144)
        for k, v in self.T['newmaps'].items(): self.assertGreaterEqual(v['n'], 20, k)
        for tag in ('v1', 'v2'): self.assertEqual(sum(a[tag].values()), 144)
        self.assertEqual(self.T['newmaps']['thick_null']['v2']['right'], 0)
if __name__ == '__main__':
    unittest.main()
