"""Regression contracts for the packaged IAC core.

These tests encode epistemic behavior, not general factual accuracy:
without evidence or predictions, a claim must remain UNVERIFIED rather than
being labelled FALSIFIED. A detected direct logical contradiction may be
labelled FALSIFIED. The runtime patch is applied only in the isolated CI branch
until the packaged ZIP and all regression checks pass.
"""
import json
import sys
import unittest
from pathlib import Path

EXTRACTED = Path(__file__).resolve().parents[1] / ".audit" / "extracted"
sys.path.insert(0, str(EXTRACTED))

import skills  # noqa: E402


def negative_result(statement: str) -> dict:
    return json.loads(skills.REGISTRY["negative_check"](statement))


class TestIACCoreSmoke(unittest.TestCase):
    def test_critical_tools_are_registered(self):
        for name in ("sync_score", "negative_check", "structure_classify"):
            with self.subTest(tool=name):
                self.assertIn(name, skills.REGISTRY)

    def test_structure_classifier_returns_json(self):
        result = json.loads(
            skills.REGISTRY["structure_classify"](
                "Step 1: inspect the input. Step 2: verify the result."
            )
        )
        self.assertIn("type", result)
        self.assertIn("confidence", result)

    def test_sync_score_has_numeric_score(self):
        result = json.loads(
            skills.REGISTRY["sync_score"](
                "Synthetic test input; no external factual claim."
            )
        )
        self.assertIsInstance(result.get("score"), (int, float))


class TestNegativeCheckRegression(unittest.TestCase):
    def test_subjective_preference_is_unverified_without_evidence(self):
        self.assertEqual(
            negative_result("I prefer the color blue.").get("verdict"),
            "UNVERIFIED",
        )

    def test_metaphor_is_unverified_without_evidence(self):
        self.assertEqual(
            negative_result("Synchronization is life.").get("verdict"),
            "UNVERIFIED",
        )

    def test_explicit_uncertainty_is_unverified(self):
        self.assertEqual(
            negative_result("I do not know whether this claim is true.").get("verdict"),
            "UNVERIFIED",
        )

    def test_factual_claim_without_verifier_is_unverified(self):
        self.assertEqual(
            negative_result(
                "Water freezes at 0 degrees Celsius at standard atmospheric pressure."
            ).get("verdict"),
            "UNVERIFIED",
        )

    def test_false_claim_without_evidence_is_not_declared_falsified(self):
        self.assertEqual(
            negative_result("The Moon is made entirely of cheese.").get("verdict"),
            "UNVERIFIED",
        )

    def test_direct_logical_contradiction_can_be_falsified(self):
        result = negative_result("Это утверждение не является истинным и является истинным.")
        self.assertEqual(result.get("verdict"), "FALSIFIED")
        self.assertTrue(
            any(f.get("subtype") == "affirmation_negation_mix"
                for f in result.get("findings", []))
        )


if __name__ == "__main__":
    unittest.main()
