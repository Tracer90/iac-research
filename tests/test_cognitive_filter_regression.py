"""Regression contracts for the packaged IAC core.

Expected-failure tests preserve the currently observed bug as a visible regression:
when no falsifiable predictions are supplied, the current quick checker reports
FALSIFIED rather than UNVERIFIED. Remove expectedFailure only after fixing the
implementation and verifying the corrected behavior.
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
    @unittest.expectedFailure
    def test_subjective_preference_is_not_falsified_without_evidence(self):
        result = negative_result("I prefer the color blue.")
        self.assertNotEqual(result.get("verdict"), "FALSIFIED")

    @unittest.expectedFailure
    def test_metaphor_is_not_falsified_without_evidence(self):
        result = negative_result("Synchronization is life.")
        self.assertNotEqual(result.get("verdict"), "FALSIFIED")

    @unittest.expectedFailure
    def test_explicit_uncertainty_is_not_falsified(self):
        result = negative_result("I do not know whether this claim is true.")
        self.assertNotEqual(result.get("verdict"), "FALSIFIED")


