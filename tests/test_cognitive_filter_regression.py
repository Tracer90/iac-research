"""Regression contracts for the legacy Cognitive Filter runtime.

The original runtime is supplied by a project ZIP and is not vendored here.
Tests are explicitly skipped when no verified runtime payload is available.
"""
import json
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
EXTRACTED = REPO_ROOT / ".audit" / "extracted"
candidates = []
if EXTRACTED.exists():
    candidates.extend((path, path.parent) for path in EXTRACTED.rglob("skills.py"))
    candidates.extend((path, path.parent.parent) for path in EXTRACTED.rglob("skills/__init__.py"))

if not candidates:
    raise unittest.SkipTest(
        "Legacy Cognitive Filter runtime missing: run "
        "python scripts/prepare_cognitive_filter.py --archive /path/to/original.zip "
        "with an archive containing skills.py or skills/__init__.py."
    )
if len(candidates) > 1:
    raise unittest.SkipTest(
        f"Ambiguous legacy runtime: found {len(candidates)} candidates under {EXTRACTED}; "
        "keep exactly one verified runtime before regression testing."
    )

sys.path.insert(0, str(candidates[0][1]))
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
            any(
                f.get("subtype") == "affirmation_negation_mix"
                for f in result.get("findings", [])
            )
        )


if __name__ == "__main__":
    unittest.main()
