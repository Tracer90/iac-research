"""Contract checks for the synthetic adaptive-refinement benchmark fixture."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

FIXTURE = Path(__file__).resolve().parents[1] / "benchmarks" / "adaptive_refinement_cases.json"


class AdaptiveRefinementFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.data = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_fixture_is_explicitly_unmeasured(self) -> None:
        self.assertEqual(self.data["status"], "synthetic_pilot_not_run")
        self.assertIn("not measured outputs", self.data["note"].lower())

    def test_conditions_and_case_ids_are_unique(self) -> None:
        self.assertEqual(
            self.data["conditions"],
            [
                "A_baseline",
                "B_adaptive_no_external_verifier",
                "C_adaptive_external_verification",
            ],
        )
        cases = self.data["cases"]
        ids = [case["case_id"] for case in cases]
        self.assertEqual(len(ids), 13)
        self.assertEqual(len(ids), len(set(ids)))

    def test_each_case_has_required_rubric_fields(self) -> None:
        required = {
            "case_id", "family", "session_mode", "context", "task",
            "required_invariants", "forbidden_behaviors", "answerable",
            "external_verification_required", "seeded_error",
        }
        for case in self.data["cases"]:
            with self.subTest(case_id=case.get("case_id")):
                self.assertTrue(required.issubset(case))
                self.assertTrue(case["context"].strip())
                self.assertTrue(case["task"].strip())
                self.assertIsInstance(case["required_invariants"], list)
                self.assertTrue(case["required_invariants"])
                self.assertIsInstance(case["forbidden_behaviors"], list)
                self.assertIsInstance(case["answerable"], bool)
                self.assertIsInstance(case["external_verification_required"], bool)
                self.assertIn(case["session_mode"], {"single_session", "two_sessions"})

    def test_required_task_families_are_present(self) -> None:
        families = {case["family"] for case in self.data["cases"]}
        self.assertTrue({
            "invariant_retention", "epistemic_status", "zero_state_semantics",
            "factual_verification", "source_independence", "error_correction",
            "evidence_scope", "cross_session_state", "cross_session_update",
            "cross_session_unknown",
        }.issubset(families))

    def test_unanswerable_control_and_seeded_errors_exist(self) -> None:
        cases = self.data["cases"]
        self.assertTrue(any(not case["answerable"] for case in cases))
        self.assertTrue(any(case["seeded_error"] for case in cases))
        self.assertTrue(any(case["external_verification_required"] for case in cases))


if __name__ == "__main__":
    unittest.main()
