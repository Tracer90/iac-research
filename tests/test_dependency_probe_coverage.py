import unittest

from benchmarks.dependency_probe_coverage import run_coverage_sweep


class DependencyProbeCoverageTests(unittest.TestCase):
    def test_sweep_is_deterministic_and_reports_oracle(self):
        first = run_coverage_sweep(cases_per_kind=20)
        second = run_coverage_sweep(cases_per_kind=20)
        self.assertEqual(first, second)
        self.assertIn("Known generated function definition", first["oracle"])
        self.assertEqual(first["total_function_cases"], 80)

    def test_coordinate_probes_miss_interaction_only_dependencies(self):
        result = run_coverage_sweep(cases_per_kind=40)
        rows = {(r["kind"], r["strategy"]): r for r in result["results"]}
        self.assertEqual(rows[("pairwise", "coordinate")]["detected"], 0)
        self.assertEqual(rows[("threeway", "coordinate")]["detected"], 0)

    def test_joint_probes_improve_detection_for_interactions(self):
        result = run_coverage_sweep(cases_per_kind=40)
        rows = {(r["kind"], r["strategy"]): r for r in result["results"]}
        self.assertGreater(
            rows[("pairwise", "pairwise")]["detected"],
            rows[("pairwise", "coordinate")]["detected"],
        )
        self.assertGreater(
            rows[("threeway", "random_joint")]["detected"],
            rows[("threeway", "coordinate")]["detected"],
        )

    def test_invalid_case_count_rejected(self):
        with self.assertRaises(ValueError):
            run_coverage_sweep(cases_per_kind=0)


if __name__ == "__main__":
    unittest.main()
