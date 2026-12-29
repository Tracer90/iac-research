import unittest

from experiments.evaluate_spec_fidelity import evaluate


class SpecFidelityEvaluationTests(unittest.TestCase):
    def test_paired_metrics_are_reported_without_collapsing_abstentions(self):
        rows = [
            {"case_id": "c1", "gold_label": "ACCEPT", "baseline_decision": "ACCEPT", "ledger_decision": "ABSTAIN"},
            {"case_id": "c2", "gold_label": "REJECT", "baseline_decision": "ACCEPT", "ledger_decision": "REJECT"},
            {"case_id": "c3", "gold_label": "ACCEPT", "baseline_decision": "REJECT", "ledger_decision": "ACCEPT"},
        ]
        report = evaluate(rows)
        baseline = report["systems"]["baseline_decision"]
        assisted = report["systems"]["ledger_decision"]
        self.assertEqual(report["n"], 3)
        self.assertEqual(baseline["false_accept"], 1)
        self.assertEqual(baseline["false_reject"], 1)
        self.assertEqual(assisted["abstain"], 1)
        self.assertAlmostEqual(assisted["coverage"], 2 / 3)
        self.assertEqual(assisted["correct"], 2)

    def test_empty_input_rejected(self):
        with self.assertRaises(ValueError):
            evaluate([])

    def test_duplicate_case_ids_rejected(self):
        row = {"case_id": "same", "gold_label": "ACCEPT", "baseline_decision": "ACCEPT", "ledger_decision": "ACCEPT"}
        with self.assertRaises(ValueError):
            evaluate([row, row])

    def test_unlabelled_or_invalid_decisions_rejected(self):
        row = {"case_id": "c1", "gold_label": "UNKNOWN", "baseline_decision": "ACCEPT", "ledger_decision": "REJECT"}
        with self.assertRaises(ValueError):
            evaluate([row])


if __name__ == "__main__":
    unittest.main()
