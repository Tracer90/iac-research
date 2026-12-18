"""Local JSONL persistence; hash chain is integrity evidence, not truth evidence."""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

GENESIS = "0" * 64


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def read_jsonl(path: str | Path) -> list[Any]:
    p = Path(path)
    if not p.exists():
        return []
    rows = []
    with p.open("r", encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"{p}:{line_no}: invalid JSON: {exc}") from exc
    return rows


def append_jsonl(path: str | Path, value: Any) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as handle:
        handle.write(canonical_json(value) + "\n")


def _event_hash(event_without_hash: dict[str, Any]) -> str:
    return hashlib.sha256(canonical_json(event_without_hash).encode("utf-8")).hexdigest()


def append_event(path: str | Path, event_type: str, payload: dict[str, Any]) -> dict[str, Any]:
    prior = read_jsonl(path)
    previous_hash = prior[-1].get("hash", GENESIS) if prior else GENESIS
    event = {
        "seq": len(prior) + 1,
        "recorded_time": datetime.now(timezone.utc).isoformat(),
        "event_type": event_type,
        "payload": payload,
        "previous_hash": previous_hash,
    }
    event["hash"] = _event_hash(event)
    append_jsonl(path, event)
    return event


def verify_event_log(path: str | Path) -> list[str]:
    events = read_jsonl(path)
    errors: list[str] = []
    previous_hash = GENESIS
    for expected_seq, event in enumerate(events, 1):
        if not isinstance(event, dict):
            errors.append(f"event {expected_seq}: must be an object")
            continue
        if event.get("seq") != expected_seq:
            errors.append(f"event {expected_seq}: sequence mismatch")
        if event.get("previous_hash") != previous_hash:
            errors.append(f"event {expected_seq}: previous_hash mismatch")
        supplied_hash = event.get("hash")
        body = {k: v for k, v in event.items() if k != "hash"}
        calculated_hash = _event_hash(body)
        if supplied_hash != calculated_hash:
            errors.append(f"event {expected_seq}: hash mismatch")
        previous_hash = supplied_hash if isinstance(supplied_hash, str) else GENESIS
    return errors
