"""Minimal provenance-preserving signal logistics prototype.

This is a deterministic research scaffold, not a diffusion model, trained model,
or validated cognitive architecture. Standard library only.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Iterable, Sequence


@dataclass(frozen=True)
class Signal:
    signal_id: str
    content: str
    source: str
    context: str = ""
    confidence: float = 0.5
    status: str = "unresolved"
    parents: tuple[str, ...] = ()
    history: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.signal_id.strip():
            raise ValueError("signal_id must not be empty")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be between 0 and 1")
        if self.status not in {"signal", "noise", "unresolved", "contradiction"}:
            raise ValueError(f"unsupported status: {self.status}")


@dataclass(frozen=True)
class Route:
    source_node: str
    target_node: str
    reason: str


@dataclass
class SignalLogistics:
    """Routes items without conflating node topology and evaluation weights."""

    routes: list[Route] = field(default_factory=list)

    def decompose(
        self,
        item: Signal,
        classifier: Callable[[Signal], str],
    ) -> Signal:
        """Assign a provisional status; preserve content and provenance."""
        status = classifier(item)
        return Signal(
            signal_id=item.signal_id,
            content=item.content,
            source=item.source,
            context=item.context,
            confidence=item.confidence,
            status=status,
            parents=item.parents,
            history=item.history + (f"classified:{status}",),
        )

    def route(self, item: Signal, node: str, reason: str) -> Signal:
        """Record a transition; the target node is not a score/weight."""
        if not node.strip():
            raise ValueError("node must not be empty")
        previous = item.history[-1] if item.history else "input"
        self.routes.append(Route(previous, node, reason))
        return Signal(
            signal_id=item.signal_id,
            content=item.content,
            source=item.source,
            context=item.context,
            confidence=item.confidence,
            status=item.status,
            parents=item.parents,
            history=item.history + (f"route:{node}:{reason}",),
        )

    def reassemble(
        self,
        new_id: str,
        items: Sequence[Signal],
        *,
        content: str,
        source: str = "reassembly",
        context: str = "",
    ) -> Signal:
        """Create a candidate from selected items and preserve parent IDs.

        This function does not claim the result is true or source-faithful.
        Callers must verify it against an independent target or evidence.
        """
        if not items:
            raise ValueError("reassembly requires at least one input")
        statuses = {item.status for item in items}
        status = "contradiction" if "contradiction" in statuses else "unresolved"
        confidence = min(item.confidence for item in items)
        return Signal(
            signal_id=new_id,
            content=content,
            source=source,
            context=context,
            confidence=confidence,
            status=status,
            parents=tuple(item.signal_id for item in items),
            history=("reassembled:unverified",),
        )


def conservative_classifier(item: Signal) -> str:
    """Default is unresolved: no keyword heuristic is allowed to declare truth."""
    return "unresolved"
