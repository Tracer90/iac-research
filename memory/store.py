"""Append-only JSONL persistence for the provenance memory graph.

The per-entry hash chain detects accidental/tampering edits to a log whose
head is trusted. It is not a signature and cannot detect a full rewrite by an
attacker who can also recompute every hash; anchor the head hash externally if
that threat model matters.
"""
from __future__ import annotations

from dataclasses import asdict
import hashlib
import json
from pathlib import Path
from typing import Any

from memory.evidence_graph import EvidenceGraph, MemoryEdge, MemoryRecord

GENESIS_HASH = "0" * 64


class MemoryIntegrityError(ValueError):
    """Raised when a persisted log is malformed or its hash chain is broken."""


def _canonical(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


class JsonlMemoryStore:
    """Persist graph mutations as append-only, sequenced, hash-chained events."""

    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.graph, self._seq, self._head_hash = self._read_log()

    def add_record(self, record: MemoryRecord) -> None:
        # Validate before touching disk; if writing fails, reload the durable state.
        self.graph.add_record(record)
        try:
            self._append({"type": "record", "data": asdict(record)})
        except Exception:
            self.graph, self._seq, self._head_hash = self._read_log()
            raise

    def add_edge(self, edge: MemoryEdge) -> None:
        self.graph.add_edge(edge)
        try:
            self._append({"type": "edge", "data": asdict(edge)})
        except Exception:
            self.graph, self._seq, self._head_hash = self._read_log()
            raise

    def _append(self, event: dict[str, Any]) -> None:
        body = {"seq": self._seq + 1, "prev_hash": self._head_hash, "event": event}
        digest = hashlib.sha256(_canonical(body)).hexdigest()
        line = {**body, "hash": digest}
        with self.path.open("a", encoding="utf-8", newline="\n") as stream:
            stream.write(json.dumps(line, ensure_ascii=False, sort_keys=True) + "\n")
            stream.flush()
        self._seq += 1
        self._head_hash = digest

    def _read_log(self) -> tuple[EvidenceGraph, int, str]:
        graph = EvidenceGraph()
        seq = 0
        head_hash = GENESIS_HASH
        if not self.path.exists():
            return graph, seq, head_hash
        with self.path.open("r", encoding="utf-8") as stream:
            for line_number, raw in enumerate(stream, start=1):
                if not raw.strip():
                    raise MemoryIntegrityError(f"blank log line at {line_number}")
                try:
                    line = json.loads(raw)
                except json.JSONDecodeError as exc:
                    raise MemoryIntegrityError(f"invalid JSON at line {line_number}") from exc
                required = {"seq", "prev_hash", "event", "hash"}
                if set(line) != required:
                    raise MemoryIntegrityError(f"invalid envelope fields at line {line_number}")
                body = {key: line[key] for key in ("seq", "prev_hash", "event")}
                expected_seq = seq + 1
                if body["seq"] != expected_seq:
                    raise MemoryIntegrityError(f"sequence mismatch at line {line_number}")
                if body["prev_hash"] != head_hash:
                    raise MemoryIntegrityError(f"previous hash mismatch at line {line_number}")
                expected_hash = hashlib.sha256(_canonical(body)).hexdigest()
                if line["hash"] != expected_hash:
                    raise MemoryIntegrityError(f"hash mismatch at line {line_number}")
                event = body["event"]
                try:
                    if event["type"] == "record":
                        graph.add_record(MemoryRecord(**event["data"]))
                    elif event["type"] == "edge":
                        graph.add_edge(MemoryEdge(**event["data"]))
                    else:
                        raise MemoryIntegrityError(f"unknown event type at line {line_number}")
                except (KeyError, TypeError, ValueError) as exc:
                    if isinstance(exc, MemoryIntegrityError):
                        raise
                    raise MemoryIntegrityError(f"invalid event at line {line_number}: {exc}") from exc
                seq = expected_seq
                head_hash = expected_hash
        return graph, seq, head_hash
