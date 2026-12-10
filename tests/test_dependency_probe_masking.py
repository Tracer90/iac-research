import unittest

from benchmarks.dependency_probe_masking import run_masking_diagnostic


class DependencyProbeMaskingTests(unittest.TestCase):
    def test_is_deterministic_and_bounded(self):
        first = run_masking_diagnostic(random_budget=12)
        self.assertEqual(first, run_masking_diagnostic(random_budget=12))
        self.assertEqual(first["case_count"], 5)
        self.assertEqual(len(first["results"]), 11)

    def test_zero_baseline_hides_product_from_coordinate_probes(self):
        rows = {(r["case"], r["strategy"]): r for r in run_masking_diagnostic()["results"]}
        self.assertTrue(rows[("product_zero_baseline", "coordinate")]["false_negative"])
        self.assertTrue(rows[("product_nonzero_baseline", "coordinate")]["detected"])

    def test_correlated_perturbations_can_mask_dependency(self):
        rows = {(r["case"], r["strategy"]): r for r in run_masking_diagnostic()["results"]}
        self.assertTrue(rows[("cancellation_nonzero_baseline", "correlated_shift")]["false_negative"])
        self.assertTrue(rows[("cancellation_nonzero_baseline", "coordinate")]["detected"])

    def test_random_budget_must_be_positive(self):
        with self.assertRaises(ValueError):
            run_masking_diagnostic(random_budget=0)


if __name__ == "__main__":
    unittest.main()
