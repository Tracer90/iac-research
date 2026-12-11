import unittest

from experiments.multisensory_radar_benchmark import (
    PROBE_BUDGET, detect_a, detect_b, detect_c, generate_cases, run,
)


class RadarBenchmarkTests(unittest.TestCase):
    def test_generation_is_deterministic(self):
        self.assertEqual(generate_cases(4), generate_cases(4))

    def test_aggregate_can_miss_cancelling_channels(self):
        case = next(c for c in generate_cases(8) if c.family == "aggregate_cancellation")
        self.assertFalse(detect_a(case))
        self.assertTrue(detect_b(case))

    def test_multichannel_marks_missing_signal(self):
        case = next(c for c in generate_cases(2) if c.family == "missing_signal")
        self.assertTrue(detect_b(case))

    def test_active_probe_finds_hidden_case_within_budget(self):
        case = next(c for c in generate_cases(2) if c.family == "contextual_hidden")
        detected, probes = detect_c(case)
        self.assertTrue(detected)
        self.assertLessEqual(probes, PROBE_BUDGET)

    def test_run_reports_all_conditions_and_synthetic_status(self):
        result = run(3)
        self.assertEqual(result["status"], "synthetic_only")
        self.assertEqual(result["case_count"], 3 * 8)
        self.assertEqual(set(result["conditions"]), {
            "A_aggregate", "B_multichannel", "C_bounded_active_probe"
        })
        for row in result["conditions"].values():
            self.assertEqual(row["cases"], result["case_count"])

    def test_normal_cases_do_not_create_probe_loop(self):
        case = next(c for c in generate_cases(5) if c.family == "normal")
        _, probes = detect_c(case)
        self.assertLessEqual(probes, PROBE_BUDGET)


if __name__ == "__main__":
    unittest.main()
