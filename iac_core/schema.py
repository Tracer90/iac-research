"""Minimal record contract. Unknown information stays unknown, never guessed."""
from __future__ import annotations

from datetime import datetime
from typing import Any

STATUSES = {
    "hypothesis", "observation", "evidence", "tested", "unknown",
    "inference", "decision", "superseded"
}
SUPPORT_STATUSES = {
    "not_assessed", "supports", "contradicts", "mixed", "insufficient"
}
EDGE_LAYERS = {"candidate", "evidence"}
EDGE_TYPES = {
    "supports", "contradicts", "derived_from", "same_as", "related_to",
    "revises", "depends_on", "contextualizes"
}
REQUIRED_RECORD_FIELDS = {"id", "text", "status", "source", "recorded_time"}


def _valid_iso(value: Any) -> bool:
    if value is None or value == "":
        return True
    if not isinstance(value, str):
        return False
    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
        return True
    except ValueError:
        return False


def validate_record(record: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(record, dict):
        return ["record must be a JSON object"]
    missing = REQUIRED_RECORD_FIELDS - record.keys()
    if missing:
        errors.append("missing required fields: " + ", ".join(sorted(missing)))
        return errors
    for key in ("id", "text", "source"):
        if not isinstance(record.get(key), str) or not record[key].strip():
            errors.append(f"{key} must be a non-empty string")
    if record.get("status") not in STATUSES:
        errors.append(f"status must be one of: {', '.join(sorted(STATUSES))}")
    if not _valid_iso(record.get("recorded_time")):
        errors.append("recorded_time must be ISO-8601 or explicitly null/empty")
    if not _valid_iso(record.get("valid_time")):
        errors.append("valid_time must be ISO-8601 or explicitly null/empty")
    if "context_scope" in record and not isinstance(record["context_scope"], (str, list, dict, type(None))):
        errors.append("context_scope must be string, list, object, or null")
    if "support_status" in record and record["support_status"] not in SUPPORT_STATUSES:
        errors.append(f"support_status must be one of: {', '.join(sorted(SUPPORT_STATUSES))}")
    if "tags" in record and not isinstance(record["tags"], list):
        errors.append("tags must be a list")
    return errors


def validate_edge(edge: Any, record_ids: set[str]) -> list[str]:
    errors: list[str] = []
    if not isinstance(edge, dict):
        return ["edge must be a JSON object"]
    for key in ("id", "source_id", "target_id", "type", "layer"):
        if not isinstance(edge.get(key), str) or not edge[key].strip():
            errors.append(f"{key} must be a non-empty string")
    if errors:
        return errors
    if edge["source_id"] not in record_ids:
        errors.append(f"unknown source_id: {edge['source_id']}")
    if edge["target_id"] not in record_ids:
        errors.append(f"unknown target_id: {edge['target_id']}")
    if edge["type"] not in EDGE_TYPES:
        errors.append(f"unknown edge type: {edge['type']}")
    if edge["layer"] not in EDGE_LAYERS:
        errors.append(f"layer must be one of: {', '.join(sorted(EDGE_LAYERS))}")
    if edge.get("layer") == "candidate" and edge.get("accepted") is True:
        errors.append("candidate-layer edge cannot be accepted as evidence")
    return errors
