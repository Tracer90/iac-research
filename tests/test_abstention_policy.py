import unittest
from dataclasses import replace

from experiments.abstention_policy import evaluate, triage
from experiments.multisensory_radar_benchmark import generate_cases


class AbstentionPolicyTests(unittest.TestCase):
    def test_same_unusual_probe_is_visible_review_not_silent_normal(self):
        cases = generate_cases(3)
        hidden = next(c for c in cases if c.family == "contextual_hidden")
        normal_unusual = next(c for c in cases if c.family == "normal_but_unusual")
        self.assertEqual(hidden.probe_value, normal_unusual.probe_value)
        self.assertEqual(triage(hidden), ("review", 1))
        self.assertEqual(triage(normal_unusual), ("review", 1))

    def test_missing_probe_is_visible_undetermined(self):
        case = next(c for c in generate_cases(3) if c.family == "normal_but_unusual")
        self.assertEqual(triage(replace(case, probe_value=None)), ("undetermined", 1))

    def test_evaluation_reports_reviews_and_false_signals_separately(self):
        result = evaluate(generate_cases(4))
        self.assertEqual(result["status"], "synthetic_only")
        self.assertGreater(result["reviews"], 0)
        self.assertIn("normal_false_signal_rate", result)
        self.assertIn("anomaly_visible_rate", result)
        self.assertIn("normal_cases_sent_to_review", result)
        self.assertIn("interpretation", result)

    def test_review_is_not_counted_as_confirmed_signal(self):
        case = next(c for c in generate_cases(3) if c.family == "contextual_hidden")
        result = evaluate([case])
        self.assertEqual(result["confirmed_signals"], 0)
        self.assertEqual(result["reviews"], 1)
        self.assertEqual(result["anomalies_visible_as_signal_or_review"], 1)
        self.assertEqual(result["anomalies_not_flagged"], 0)


if __name__ == "__main__":
    unittest.main()
