import unittest

from benchmarks.hidden_dependency_probes import probe_dependencies, hidden_dependency_demo


class HiddenDependencyProbeTests(unittest.TestCase):
    def test_probe_detects_observable_omitted_dependency(self):
        def task(v):
            return 10 * v["x"] + v["y"]

        result = probe_dependencies(
            task, {"x": 4, "y": 1}, ("x",), {"y": (2, 9)}
        )
        self.assertEqual(result["status"], "SENSITIVITY_FOUND")
        self.assertEqual(
            result["observed_hidden_dependencies"][0]["variable"], "y"
        )

    def test_finite_probe_can_miss_conditional_dependency(self):
        result = hidden_dependency_demo()
        self.assertTrue(result["conditional_probe_false_negative"])
        self.assertEqual(
            result["conditional_hidden_dependency"]["status"],
            "NO_SENSITIVITY_OBSERVED",
        )

    def test_no_probes_is_not_reported_as_complete_coverage(self):
        def task(v):
            return v["x"] + v["y"]

        result = probe_dependencies(task, {"x": 1, "y": 2}, ("x",), {})
        self.assertFalse(result["all_undeclared_variables_probed"])
        self.assertEqual(result["status"], "NO_SENSITIVITY_OBSERVED")

    def test_declared_dependency_must_exist(self):
        with self.assertRaises(ValueError):
            probe_dependencies(lambda v: v["x"], {"x": 1}, ("missing",), {})


if __name__ == "__main__":
    unittest.main()
