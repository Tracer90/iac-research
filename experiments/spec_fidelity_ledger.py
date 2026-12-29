"""Deterministic prototype for source/specification fidelity and dependency impact.

This is a research scaffold, not a calibrated epistemic model. It deliberately
abstains when claim status or dependency impact is unresolved.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Mapping

VALID_STATUSES = {"unverified", "supported", "contradicted", "stale", "unknown_impact"}
VALID_DEPENDENCY_STATES = {"complete", "ambiguous", "missing"}


@dataclass(frozen=True)
class Claim:
    claim_id: str
    text: str
    source_ref: str
    scope: str
    source_version: str = ""
    dependencies: tuple[str, ...] = ()
    dependency_state: str = "complete"
    status: str = "unverified"

    def __post_init__(self) -> None:
        if not self.claim_id.strip():
            raise ValueError("claim_id must not be empty")
        if self.status not in VALID_STATUSES:
            raise ValueError(f"unsupported status: {self.status}")
        if self.dependency_state not in VALID_DEPENDENCY_STATES:
            raise ValueError(f"unsupported dependency_state: {self.dependency_state}")
        if self.claim_id in self.dependencies:
            raise ValueError("a claim cannot depend on itself")


@dataclass(frozen=True)
class LedgerEvent:
    claim_id: str
    previous_status: str
    new_status: str
    reason: str


@dataclass(frozen=True)
class TestOption:
    test_id: str
    cost: float
    predicted_outcomes: Mapping[str, str]

    def __post_init__(self) -> None:
        if not self.test_id.strip():
            raise ValueError("test_id must not be empty")
        if self.cost <= 0:
            raise ValueError("test cost must be positive")


class ClaimLedger:
    """Minimal claim ledger with conservative dependency propagation."""

    def __init__(self) -> None:
        self.claims: dict[str, Claim] = {}
        self.events: list[LedgerEvent] = []

    def add(self, claim: Claim) -> None:
        if claim.claim_id in self.claims:
            raise ValueError(f"duplicate claim_id: {claim.claim_id}")
        self.claims[claim.claim_id] = claim

    def _dependency_map_complete(self, claim: Claim) -> bool:
        return claim.dependency_state == "complete" and all(
            dependency_id in self.claims for dependency_id in claim.dependencies
        )

    def _set_status(self, claim_id: str, status: str, reason: str) -> None:
        old = self.claims[claim_id]
        if old.status == status:
            return
        self.claims[claim_id] = Claim(
            claim_id=old.claim_id, text=old.text, source_ref=old.source_ref,
            scope=old.scope, source_version=old.source_version, dependencies=old.dependencies,
            dependency_state=old.dependency_state, status=status,
        )
        self.events.append(LedgerEvent(claim_id, old.status, status, reason))

    def revise_status(self, claim_id: str, status: str, reason: str) -> list[LedgerEvent]:
        """Revise a claim and conservatively update known descendants.

        Known dependency paths become stale. Claims with ambiguous, missing, or
        dangling dependency declarations in the same scope become unknown-impact.
        Explicitly linked descendants are invalidated across scopes. Unrelated
        claims remain unchanged. An independently contradicted descendant keeps
        its status, while its descendants are still traversed.
        """
        if claim_id not in self.claims:
            raise KeyError(claim_id)
        if status not in VALID_STATUSES:
            raise ValueError(f"unsupported status: {status}")
        start = len(self.events)
        old = self.claims[claim_id]
        self._set_status(claim_id, status, reason)
        invalidating = status in {"contradicted", "stale"} and (old.status != status or "source version changed" in reason)
        if not invalidating:
            return self.events[start:]

        changed = {claim_id}
        progress = True
        while progress:
            progress = False
            for cid, claim in list(self.claims.items()):
                if cid in changed:
                    continue
                if any(dep in changed for dep in claim.dependencies):
                    if claim.status != "contradicted":
                        self._set_status(
                            cid, "stale",
                            f"depends on invalidated claim(s): {', '.join(d for d in claim.dependencies if d in changed)}",
                        )
                    changed.add(cid)
                    progress = True

        for cid, claim in list(self.claims.items()):
            if cid in changed or self._dependency_map_complete(claim):
                continue
            if claim.scope == old.scope and claim.status not in {"contradicted", "stale"}:
                self._set_status(
                    cid, "unknown_impact",
                    f"dependency map incomplete ({claim.dependency_state}); upstream change in same scope",
                )
        return self.events[start:]

    def revise_source_version(self, claim_id: str, new_version: str, reason: str) -> list[LedgerEvent]:
        """Record a source-version change and invalidate claims grounded in it.

        A changed version is not automatically false; it makes the prior claim
        stale until rechecked. Descendants are then invalidated conservatively.
        Repeating the current version is a no-op.
        """
        if claim_id not in self.claims:
            raise KeyError(claim_id)
        if not new_version.strip():
            raise ValueError("new source version must not be empty")
        claim = self.claims[claim_id]
        if claim.source_version == new_version:
            return []
        start = len(self.events)
        self.claims[claim_id] = Claim(
            claim_id=claim.claim_id, text=claim.text, source_ref=claim.source_ref,
            scope=claim.scope, source_version=new_version,
            dependencies=claim.dependencies, dependency_state=claim.dependency_state,
            status=claim.status,
        )
        self.events.append(LedgerEvent(
            claim_id, claim.status, claim.status,
            f"source version changed: {claim.source_version or '<unspecified>'} -> {new_version}; {reason}",
        ))
        self.revise_status(claim_id, "stale", f"source version changed; recheck against {new_version}: {reason}")
        return self.events[start:]

    def decision(self, claim_id: str) -> str:
        """Return a conservative disposition; this is not calibrated confidence."""
        status = self.claims[claim_id].status
        if status == "supported":
            return "ACCEPT"
        if status == "contradicted":
            return "REJECT"
        return "ABSTAIN"

    @staticmethod
    def select_discriminating_test(
        options: Iterable[TestOption], hypotheses: Iterable[str]
    ) -> TestOption | None:
        """Pick the test with greatest distinct-outcome separation per cost.

        This transparent heuristic is not Bayesian information gain and assumes
        candidate outcome predictions are already supplied by an evaluator.
        """
        hs = tuple(hypotheses)
        candidates = []
        for option in options:
            outcomes = {option.predicted_outcomes[h] for h in hs if h in option.predicted_outcomes}
            if len(outcomes) >= 2:
                candidates.append((-(len(outcomes) - 1) / option.cost, option.cost, option.test_id, option))
        return min(candidates, default=(None, None, None, None), key=lambda x: (x[0], x[1], x[2]))[3]
