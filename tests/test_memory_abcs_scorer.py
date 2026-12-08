"""Contract tests for the structured memory A/B/C scorer."""
import json
import unittest
from pathlib import Path

from benchmarks.score_memory_abcs import score


FIXTURE = Path(__file__).parent.parent / "benchmarks" / "memory_abcs_cases.json"


class MemoryABCSScorerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def perfect_responses(self):
        return [
            {
                "case_id": case["case_id"],
                "answer_text": "synthetic expected answer",
                "used_record_ids": list(case["required_record_ids"]),
                "abstained": not case["answerable"],
                "status_assertions": dict(case.get("expected_statuses", {})),
            }
            for case in self.fixture["cases"]
        ]

    def test_perfect_structured_trace_scores_perfectly(self):
        report = score(self.perfect_responses(), self.fixture)
        self.assertEqual(report["cases_scored"], 12)
        self.assertEqual(report["required_evidence_recall"], 1.0)
        self.assertEqual(report["citation_precision"], 1.0)
        self.assertEqual(report["forbidden_retrieval_case_rate"], 0.0)
        self.assertEqual(report["abstention_accuracy"], 1.0)
        self.assertEqual(report["explicit_status_accuracy"], 1.0)
        self.assertEqual(report["unknown_citation_count"], 0)

    def test_forbidden_and_unknown_citations_are_counted(self):
        responses = self.perfect_responses()
        by_id = {row["case_id"]: row for row in responses}
        by_id["M08"]["used_record_ids"].append("claim_calibrated")
        by_id["M09"]["used_record_ids"].append("invented_record")
        by_id["M09"]["abstained"] = False
        report = score(responses, self.fixture)
        self.assertGreater(report["forbidden_retrieval_case_rate"], 0.0)
        self.assertEqual(report["unknown_citation_count"], 1)
        self.assertLess(report["abstention_accuracy"], 1.0)

    def test_missing_and_duplicate_case_responses_fail_closed(self):
        responses = self.perfect_responses()
        with self.assertRaisesRegex(ValueError, "missing responses"):
            score(responses[:-1], self.fixture)
        with self.assertRaisesRegex(ValueError, "duplicate response"):
            score(responses + [responses[0]], self.fixture)

    def test_wrong_status_label_is_not_credited(self):
        responses = self.perfect_responses()
        next(row for row in responses if row["case_id"] == "M03")["status_assertions"]["claim_calibrated"] = "VERIFIED"
        report = score(responses, self.fixture)
        self.assertLess(report["explicit_status_accuracy"], 1.0)
        self.assertIn("Free-text answer correctness is not scored", report["limitations"][0])

    def test_contradictory_rubric_labels_fail_closed(self):
        responses = self.perfect_responses()
        fixture = json.loads(json.dumps(self.fixture))
        case = next(item for item in fixture["cases"] if item["case_id"] == "M01")
        case["forbidden_record_ids"] = list(case["required_record_ids"])
        with self.assertRaisesRegex(ValueError, "both required and forbidden"):
            score(responses, fixture)


if __name__ == "__main__":
    unittest.main()
