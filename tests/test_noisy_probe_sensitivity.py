import unittest

from experiments.multisensory_radar_benchmark import generate_cases
from experiments.noisy_probe_sensitivity import NOISE_SIGMAS, evaluate_noise, noisy_case, run


class NoisyProbeSensitivityTests(unittest.TestCase):
    def test_sweep_uses_predeclared_noise_levels(self):
        result = run(3)
        self.assertEqual(result["predeclared_noise_sigmas"], list(NOISE_SIGMAS))
        self.assertEqual(len(result["results"]), len(NOISE_SIGMAS))
        self.assertEqual(result["status"], "synthetic_sensitivity_only")

    def test_noise_is_reproducible_for_same_case_and_sigma(self):
        case = generate_cases(2)[-1]
        self.assertEqual(noisy_case(case, 0.5), noisy_case(case, 0.5))

    def test_zero_noise_preserves_probe_value(self):
        case = generate_cases(2)[-1]
        self.assertEqual(noisy_case(case, 0.0).probe_value, case.probe_value)

    def test_noise_metrics_keep_review_and_false_signal_separate(self):
        result = evaluate_noise(generate_cases(4), 0.5)
        self.assertIn("reviews", result)
        self.assertIn("false_confirmed_signals", result)
        self.assertIn("anomalies_not_flagged", result)
        self.assertIn("normal_cases_sent_to_review", result)


if __name__ == "__main__":
    unittest.main()
