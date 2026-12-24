#!/usr/bin/env python3
"""Small, rule-based semantic-drift probe; not an LLM benchmark."""
import re
import unittest

CASES = [
    # Equivalent paraphrases
    ("E01", "at least 18", "18 or more", "equivalent"),
    ("E02", "no less than 18", "greater than or equal to 18", "equivalent"),
    ("E03", "at most 7", "no more than 7", "equivalent"),
    ("E04", "below 12", "under 12", "equivalent"),
    ("E05", "more than 20", "over 20", "equivalent"),
    # Meaning changes
    ("M01", "at least 18", "more than 18", "mismatch"),
    ("M02", "at most 7", "below 7", "mismatch"),
    ("M03", "below 12", "12 or less", "mismatch"),
    ("M04", "more than 20", "20 or more", "mismatch"),
    ("M05", "at least 18", "at least 21", "mismatch"),
    # Ambiguity / hidden assumptions: don't force a binary answer
    ("A01", "at least 18", "around 18 or more", "ambiguous"),
    ("A02", "below 12", "usually below 12", "ambiguous"),
    ("A03", "at most 7", "at most 7 unless waived", "ambiguous"),
    # Meaning not safely captured by this threshold parser
    ("X01", "the rate is calculated per inspected item", "the rate is calculated per production batch", "abstain"),
    ("X02", "A is associated with B", "A causes B", "abstain"),
    ("X03", "the average is below 2 days", "every case is below 2 days", "abstain"),
    # Exact controls
    ("C01", "at least 18", "at least 18", "equivalent"),
    ("C02", "below 12", "below 12", "equivalent"),
]

AMBIGUITY_MARKERS = ("around", "roughly", "approximately", "usually", "unless", "except", "waived")
UNSUPPORTED_SCOPE_MARKERS = ("average", "every case", "per inspected item", "per production batch", "associated with", "causes")

def simple_validator(source, encoded):
    """Naive exact-text baseline. It has no semantic normalization."""
    return "equivalent" if source.strip().lower() == encoded.strip().lower() else "mismatch"

def parse_threshold(text):
    s = text.lower().strip()
    if any(marker in s for marker in AMBIGUITY_MARKERS):
        return ("ambiguous", None, None)
    if any(marker in s for marker in UNSUPPORTED_SCOPE_MARKERS):
        return ("unsupported", None, None)
    patterns = [
        (r"\b(?:at least|no less than|greater than or equal to|\d+ or more)\s*(\d+)?\b", ">=", None),
        (r"\b(?<!no )(?:more than|over|greater than)\s*(\d+)\b", ">", 1),
        (r"\b(?:at most|no more than|less than or equal to)\s*(\d+)\b", "<=", 1),
        (r"\b(?:below|under|less than)\s*(\d+)\b", "<", 1),
    ]
    for pattern, op, _ in patterns:
        match = re.search(pattern, s)
        if match:
            # For "18 or more", the number precedes the phrase.
            if "or more" in s:
                number_match = re.search(r"\b(\d+)\s+or more\b", s)
                value = int(number_match.group(1)) if number_match else None
            else:
                value_match = re.search(r"\b(?:at least|no less than|greater than or equal to|more than|over|greater than|at most|no more than|less than or equal to|below|under|less than)\s*(\d+)\b", s)
                value = int(value_match.group(1)) if value_match else None
            if value is not None:
                return ("predicate", op, value)
    # Reverse-order forms not caught by the general patterns.
    match = re.search(r"\b(\d+)\s+or more\b", s)
    if match:
        return ("predicate", ">=", int(match.group(1)))
    match = re.search(r"\b(\d+)\s+or less\b", s)
    if match:
        return ("predicate", "<=", int(match.group(1)))
    return ("unsupported", None, None)

def cognitive_filter_prototype(source, encoded):
    """Tiny transparent rule prototype: normalize known predicates; abstain otherwise."""
    a = parse_threshold(source)
    b = parse_threshold(encoded)
    if a[0] == "ambiguous" or b[0] == "ambiguous":
        return "ambiguous"
    if a[0] != "predicate" or b[0] != "predicate":
        return "abstain"
    return "equivalent" if a[1:] == b[1:] else "mismatch"

class SemanticDriftTests(unittest.TestCase):
    def test_filter_matches_expected_labels(self):
        for cid, source, encoded, expected in CASES:
            with self.subTest(case=cid):
                self.assertEqual(cognitive_filter_prototype(source, encoded), expected)

    def test_case_ids_unique(self):
        ids = [case[0] for case in CASES]
        self.assertEqual(len(ids), len(set(ids)))

    def test_baseline_is_intentionally_lexical(self):
        self.assertEqual(simple_validator("at least 18", "18 or more"), "mismatch")
        self.assertEqual(simple_validator("at least 18", "more than 18"), "mismatch")

if __name__ == "__main__":
    outcomes = {"equivalent": 0, "mismatch": 0, "ambiguous": 0, "abstain": 0}
    baseline_correct = 0
    filter_correct = 0
    for cid, source, encoded, expected in CASES:
        baseline = simple_validator(source, encoded)
        filtered = cognitive_filter_prototype(source, encoded)
        outcomes[filtered] += 1
        baseline_correct += baseline == expected
        filter_correct += filtered == expected
        print(f"{cid}: expected={expected:10s} baseline={baseline:10s} filter={filtered}")
    print(f"\nCases: {len(CASES)}")
    print(f"Baseline exact-label matches: {baseline_correct}/{len(CASES)}")
    print(f"Rule-prototype exact-label matches: {filter_correct}/{len(CASES)}")
    print(f"Filter decisions: {outcomes}")
    unittest.main(argv=["semantic_drift_test.py"], exit=False)
