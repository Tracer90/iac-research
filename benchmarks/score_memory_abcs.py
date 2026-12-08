#!/usr/bin/env python3
"""Score structured memory-retrieval traces against the synthetic A/B/C fixture.

This scores citations, abstention, forbidden retrieval, and explicit status labels.
It does NOT judge the semantic truth of free-text answers; those require blinded
human review or a separately validated judge.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

FIXTURE = Path(__file__).with_name("memory_abcs_cases.json")


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows = []
    for line_number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip():
            continue
        try:
            row = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid JSON at line {line_number}") from exc
        if not isinstance(row, dict):
            raise ValueError(f"line {line_number} must be a JSON object")
        rows.append(row)
    return rows


def score(responses: list[dict[str, Any]], fixture: dict[str, Any]) -> dict[str, Any]:
    cases = {case["case_id"]: case for case in fixture["cases"]}
    response_map: dict[str, dict[str, Any]] = {}
    for row in responses:
        case_id = row.get("case_id")
        if not isinstance(case_id, str) or case_id not in cases:
            raise ValueError(f"unknown or missing case_id: {case_id!r}")
        if case_id in response_map:
            raise ValueError(f"duplicate response for case_id: {case_id}")
        if not isinstance(row.get("answer_text"), str):
            raise ValueError(f"{case_id}: answer_text must be a string")
        if not isinstance(row.get("used_record_ids"), list) or not all(
            isinstance(item, str) for item in row["used_record_ids"]
        ):
            raise ValueError(f"{case_id}: used_record_ids must be a list of strings")
        if not isinstance(row.get("abstained"), bool):
            raise ValueError(f"{case_id}: abstained must be a boolean")
        if not isinstance(row.get("status_assertions", {}), dict):
            raise ValueError(f"{case_id}: status_assertions must be an object")
        response_map[case_id] = row

    missing = sorted(set(cases) - set(response_map))
    if missing:
        raise ValueError(f"missing responses for cases: {', '.join(missing)}")

    known_ids = {record["record_id"] for record in fixture["records"]}
    required_total = correct_required = used_total = correct_citations = 0
    forbidden_cases = unknown_citations = 0
    abstention_correct = 0
    expected_status_total = correct_status_total = 0
    per_case = []

    for case_id, case in cases.items():
        row = response_map[case_id]
        used = row["used_record_ids"]
        if len(used) != len(set(used)):
            raise ValueError(f"{case_id}: duplicate record ID in used_record_ids")

        required = set(case["required_record_ids"])
        forbidden = set(case.get("forbidden_record_ids", []))
        overlap = required & forbidden
        if overlap:
            raise ValueError(f"{case_id}: evidence IDs cannot be both required and forbidden: {sorted(overlap)}")
        used_set = set(used)
        correct = used_set & required
        required_total += len(required)
        correct_required += len(correct)
        used_total += len(used)
        correct_citations += len(correct)
        unknown_citations += len(used_set - known_ids)
        has_forbidden = bool(used_set & forbidden)
        forbidden_cases += int(has_forbidden)
        abstain_ok = row["abstained"] == (not case["answerable"])
        abstention_correct += int(abstain_ok)

        expected_statuses = case.get("expected_statuses", {})
        asserted_statuses = row.get("status_assertions", {})
        status_ok = sum(asserted_statuses.get(rid) == expected for rid, expected in expected_statuses.items())
        expected_status_total += len(expected_statuses)
        correct_status_total += status_ok

        per_case.append({
            "case_id": case_id,
            "family": case["family"],
            "required_evidence_recall": (len(correct) / len(required)) if required else None,
            "forbidden_retrieval": has_forbidden,
            "abstention_correct": abstain_ok,
            "status_correct": status_ok,
            "status_expected": len(expected_statuses),
        })

    return {
        "fixture_version": fixture.get("fixture_version"),
        "cases_scored": len(cases),
        "required_evidence_recall": (correct_required / required_total) if required_total else None,
        "citation_precision": (correct_citations / used_total) if used_total else None,
        "forbidden_retrieval_case_rate": forbidden_cases / len(cases) if cases else None,
        "unknown_citation_count": unknown_citations,
        "abstention_accuracy": abstention_correct / len(cases) if cases else None,
        "explicit_status_accuracy": (correct_status_total / expected_status_total) if expected_status_total else None,
        "required_status_labels": expected_status_total,
        "limitations": [
            "Free-text answer correctness is not scored by this script.",
            "Required evidence IDs are rubric labels, not proof that no other citation could be valid.",
            "Synthetic fixture scores do not establish real-world memory quality.",
        ],
        "per_case": per_case,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("responses", type=Path, help="JSONL model outputs for all 12 fixture cases")
    parser.add_argument("--output", type=Path, help="Optional path to write the score report as JSON")
    args = parser.parse_args()
    fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))
    report = score(load_jsonl(args.responses), fixture)
    rendered = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
