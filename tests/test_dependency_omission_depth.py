import unittest
from benchmarks.dependency_omission_depth import evaluate_chain, run_depth_sweep


class DependencyOmissionDepthTests(unittest.TestCase):
    def test_reference_chain_changes_when_y_changes(self):
        self.assertNotEqual(evaluate_chain(4, 5, 8), evaluate_chain(4, 6, 8))

    def test_depth_sweep_detects_stale_reuse_and_fail_closed_is_correct(self):
        result = run_depth_sweep(cases_per_depth=200, depths=(1, 2, 4, 8, 16))
        self.assertTrue(result["pass"], result)
        self.assertEqual(len(result["results"]), 5)
        for row in result["results"]:
            self.assertEqual(row["stale_reuse_cases"], 200)
            self.assertEqual(row["mismatches_detected_by_recompute"], 200)
            self.assertEqual(row["fail_closed_correct_cases"], 200)

    def test_invalid_depth_is_rejected(self):
        with self.assertRaises(ValueError):
            run_depth_sweep(depths=(0,))


if __name__ == "__main__":
    unittest.main()
