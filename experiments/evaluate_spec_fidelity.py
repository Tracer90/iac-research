"""Post-hoc evaluator for frozen, independently labelled fidelity cases.

Input rows must be prepared before evaluating systems. This module does not
create labels, run either system, conceal labels, or establish blinding.
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping

GOLD = {"ACCEPT", "REJECT"}
DECISIONS = GOLD | {"ABSTAIN"}


def evaluate(rows: Iterable[Mapping[str, object]]) -> dict[str, object]:
    """Compute transparent counts/rates for paired baseline vs assisted outputs."""
    materialized = list(rows)
    if not materialized:
        raise ValueError("at least one labelled case is required")
    seen: set[str] = set()
    systems = ("baseline_decision", "ledger_decision")
    report: dict[str, object] = {"n": len(materialized), "systems": {}}
    for row in materialized:
        case_id = str(row.get("case_id", "")).strip()
        if not case_id or case_id in seen:
            raise ValueError("case_id must be non-empty and unique")
        seen.add(case_id)
        if row.get("gold_label") not in GOLD:
            raise ValueError(f"{case_id}: gold_label must be ACCEPT or REJECT")
        for field in systems:
            if row.get(field) not in DECISIONS:
                raise ValueError(f"{case_id}: {field} must be ACCEPT, REJECT, or ABSTAIN")
    for field in systems:
        false_accept = false_reject = correct = abstain = 0
        for row in materialized:
            gold, decision = row["gold_label"], row[field]
            if decision == "ABSTAIN":
                abstain += 1
            elif decision == gold:
                correct += 1
            elif decision == "ACCEPT":
                false_accept += 1
            else:
                false_reject += 1
        n = len(materialized)
        decided = n - abstain
        report["systems"][field] = {
            "correct": correct,
            "false_accept": false_accept,
            "false_reject": false_reject,
            "abstain": abstain,
            "coverage": decided / n,
            "accuracy_on_decided": (correct / decided) if decided else None,
            "selective_error_rate": ((false_accept + false_reject) / decided) if decided else None,
        }
    return report
