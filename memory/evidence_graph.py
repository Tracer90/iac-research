"""Small provenance-aware memory graph prototype.

This module stores records and typed links. It deliberately does not infer a
claim's truth from the status of a connected source or neighbouring claim.
Statuses describe the verification state of the specific record/claim only.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


RECORD_TYPES = {"event", "claim", "source", "verification", "decision", "procedure"}
STATUSES = {"VERIFIED", "SUPPORTED", "DISPUTED", "UNVERIFIED", "STALE", "SUPERSEDED"}
RELATIONS = {"supports", "contradicts", "derived_from", "checks", "supersedes", "mentions"}
ZERO_STATES = {"absent", "compensated", "conflicting", "transition", "no_op"}


@dataclass(frozen=True)
class MemoryRecord:
    record_id: str
    record_type: str
    status: str
    content: str
    source_uri: str | None = None
    observed_at: str | None = None
    zero_state: str | None = None


@dataclass(frozen=True)
class MemoryEdge:
    source_id: str
    target_id: str
    relation: str


class EvidenceGraph:
    """Append-only records plus explicit provenance/dependency edges."""

    def __init__(self) -> None:
        self._records: dict[str, MemoryRecord] = {}
        self._edges: list[MemoryEdge] = []

    @property
    def records(self) -> tuple[MemoryRecord, ...]:
        return tuple(self._records.values())

    @property
    def edges(self) -> tuple[MemoryEdge, ...]:
        return tuple(self._edges)

    def add_record(self, record: MemoryRecord) -> None:
        if not record.record_id.strip():
            raise ValueError("record_id must not be empty")
        if record.record_id in self._records:
            raise ValueError(f"duplicate record_id: {record.record_id}")
        if record.record_type not in RECORD_TYPES:
            raise ValueError(f"invalid record_type: {record.record_type}")
        if record.status not in STATUSES:
            raise ValueError(f"invalid status: {record.status}")
        if not record.content.strip():
            raise ValueError("content must not be empty")
        if record.zero_state is not None and record.zero_state not in ZERO_STATES:
            raise ValueError(f"invalid zero_state: {record.zero_state}")
        self._records[record.record_id] = record

    def add_edge(self, edge: MemoryEdge) -> None:
        if edge.source_id not in self._records or edge.target_id not in self._records:
            raise ValueError("edge endpoints must already exist")
        if edge.relation not in RELATIONS:
            raise ValueError(f"invalid relation: {edge.relation}")
        if edge in self._edges:
            raise ValueError(f"duplicate edge: {edge}")
        self._edges.append(edge)

    def get(self, record_id: str) -> MemoryRecord:
        return self._records[record_id]

    def linked(self, record_id: str, relation: str | None = None) -> tuple[MemoryEdge, ...]:
        if record_id not in self._records:
            raise KeyError(record_id)
        return tuple(
            edge for edge in self._edges
            if (edge.source_id == record_id or edge.target_id == record_id)
            and (relation is None or edge.relation == relation)
        )

    def descendants(self, record_id: str, relations: Iterable[str] = ("derived_from", "supersedes")) -> tuple[str, ...]:
        """Return transitive forward dependencies for selected directed relations."""
        if record_id not in self._records:
            raise KeyError(record_id)
        allowed = set(relations)
        unknown = allowed - RELATIONS
        if unknown:
            raise ValueError(f"unknown relations: {sorted(unknown)}")
        found: list[str] = []
        seen = {record_id}
        pending = [record_id]
        while pending:
            current = pending.pop()
            for edge in self._edges:
                if edge.source_id == current and edge.relation in allowed and edge.target_id not in seen:
                    seen.add(edge.target_id)
                    found.append(edge.target_id)
                    pending.append(edge.target_id)
        return tuple(found)

    def dependents(self, record_id: str, relations: Iterable[str] = ("derived_from",)) -> tuple[str, ...]:
        """Return records that transitively depend on this record.

        Dependency edges point from the dependent record to the record it uses:
        e.g. claim_v2 -derived_from-> source_v1. This method walks those edges
        in reverse so a changed source can identify claims that need review.
        It does not change any record's epistemic status.
        """
        if record_id not in self._records:
            raise KeyError(record_id)
        allowed = set(relations)
        unknown = allowed - RELATIONS
        if unknown:
            raise ValueError(f"unknown relations: {sorted(unknown)}")
        found: list[str] = []
        seen = {record_id}
        pending = [record_id]
        while pending:
            current = pending.pop()
            for edge in self._edges:
                if edge.target_id == current and edge.relation in allowed and edge.source_id not in seen:
                    seen.add(edge.source_id)
                    found.append(edge.source_id)
                    pending.append(edge.source_id)
        return tuple(found)

    def superseded_by(self, record_id: str) -> tuple[str, ...]:
        """Return newer records that supersede this record, oldest to newest.

        Supersession edges point from the new record to the old record:
        new_version -supersedes-> old_version. This is separate from evidence
        dependency traversal because a replacement is not necessarily a claim
        derived from the replaced record.
        """
        if record_id not in self._records:
            raise KeyError(record_id)
        found: list[str] = []
        seen = {record_id}
        pending = [record_id]
        while pending:
            current = pending.pop()
            newer = [
                edge.source_id for edge in self._edges
                if edge.target_id == current and edge.relation == "supersedes"
                and edge.source_id not in seen
            ]
            for newer_id in newer:
                seen.add(newer_id)
                found.append(newer_id)
                pending.append(newer_id)
        return tuple(found)

    def validate(self) -> tuple[str, ...]:
        """Return structural integrity errors; do not make semantic truth claims."""
        errors: list[str] = []
        for edge in self._edges:
            if edge.source_id not in self._records or edge.target_id not in self._records:
                errors.append(f"dangling edge: {edge.source_id} -{edge.relation}-> {edge.target_id}")
        return tuple(errors)
