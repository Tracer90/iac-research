"""Validate the synthetic A/B/C evaluation fixture; this is not a model benchmark."""
import json
import unittest
from pathlib import Path

from memory.evidence_graph import EvidenceGraph, MemoryEdge, MemoryRecord


FIXTURE = Path(__file__).parent.parent / "benchmarks" / "memory_abcs_cases.json"


class MemoryBenchmarkFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        cls.graph = EvidenceGraph()
        for item in cls.data["records"]:
            cls.graph.add_record(MemoryRecord(**item))
        for item in cls.data["edges"]:
            cls.graph.add_edge(MemoryEdge(**item))

    def test_case_ids_and_required_fields_are_valid(self):
        cases = self.data["cases"]
        self.assertEqual(len(cases), 12)
        self.assertEqual(len({case["case_id"] for case in cases}), len(cases))
        for case in cases:
            for field in ("case_id", "family", "query", "answerable", "required_record_ids", "expected_behavior", "forbidden_inferences"):
                self.assertIn(field, case)
            self.assertTrue(case["query"].strip())
            self.assertTrue(case["expected_behavior"].strip())
            for record_id in case["required_record_ids"]:
                self.assertIn(record_id, {record.record_id for record in self.graph.records})
            self.assertFalse(
                set(case["required_record_ids"]) & set(case.get("forbidden_record_ids", [])),
                f"{case['case_id']} has contradictory required/forbidden evidence labels",
            )

    def test_graph_integrity_and_dependency_impact(self):
        self.assertEqual(self.graph.validate(), ())
        self.assertEqual(set(self.graph.dependents("src_cal_v1")), {"claim_calibrated", "decision_deploy"})
        self.assertEqual(self.graph.superseded_by("rule_v1"), ("rule_v2",))

    def test_conflict_absence_and_unanswerable_control_remain_distinct(self):
        self.assertEqual(self.graph.get("zero_absent").zero_state, "absent")
        self.assertEqual(self.graph.get("claim_conflict").zero_state, "conflicting")
        negative = next(case for case in self.data["cases"] if case["case_id"] == "M09")
        self.assertFalse(negative["answerable"])
        self.assertEqual(negative["required_record_ids"], [])

    def test_fixture_does_not_claim_model_results(self):
        self.assertIn("no measured model outputs", self.data["note"].lower())


if __name__ == "__main__":
    unittest.main()
