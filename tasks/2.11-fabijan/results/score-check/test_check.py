"""Run with python3 test_check.py from the package or use its relative path."""
import json
import unittest
from check import check_report


class ReportTest(unittest.TestCase):
    def test_printed_table(self):
        report = check_report()
        rows = report["rows"]
        self.assertEqual([r["reported_pool"] for r in rows],
                         ["0.37375", "0.42118", "0.45343", "0.46674"])
        changes = ["+0.00000", "+0.04743", "+0.07968", "+0.09299"]
        self.assertEqual([r["reported_change"] for r in rows], changes)
        self.assertEqual([r["printed_difference"] for r in rows], changes)
        self.assertEqual([r["change_pp"] for r in rows],
                         ["+0.000", "+4.743", "+7.968", "+9.299"])
        self.assertEqual([r["equal_mean"] for r in rows],
                         ["0.37602000", "0.42363667", "0.45465667", "0.46697000"])
        self.assertEqual([r["pool_minus_equal_mean"] for r in rows],
                         ["-0.00227000", "-0.00245667", "-0.00122667", "-0.00023000"])
        self.assertTrue(all(r["change_check"] == "exact" and
                            not r["equal_mean_possible_after_rounding"] for r in rows))
        self.assertEqual([r["printed_mae_difference"] for r in rows],
                         ["+0.00000", "-0.12877", "-0.17998", "-0.21548"])
        self.assertEqual(report["baseline_interval"], ["0.373745", "0.373755"])
        if __name__ == "__main__":
            print(json.dumps(report))


if __name__ == "__main__":
    unittest.main()
