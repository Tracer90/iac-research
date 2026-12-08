"""Contract tests for the provenance-aware memory prototype.

These tests check graph integrity and status isolation, not factual accuracy.
Run with: python -m unittest discover -s tests -p 'test_memory_evidence_graph.py'
"""
import unittest

from memory.evidence_graph import EvidenceGraph, MemoryEdge, MemoryRecord


def record(record_id, record_type="claim", status="UNVERIFIED", content=None, **kwargs):
    return MemoryRecord(
        record_id=record_id,
        record_type=record_type,
        status=status,
        content=content or f"fixture record {record_id}",
        **kwargs,
    )


class EvidenceGraphTests(unittest.TestCase):
    def test_connected_source_status_does_not_leak_into_claim_status(self):
        graph = EvidenceGraph()
        graph.add_record(record("article", "source", "SUPPORTED", "A press article exists."))
        graph.add_record(record("math_claim", status="UNVERIFIED", content="The theorem has been independently reviewed."))
        graph.add_edge(MemoryEdge("article", "math_claim", "supports"))

        self.assertEqual(graph.get("article").status, "SUPPORTED")
        self.assertEqual(graph.get("math_claim").status, "UNVERIFIED")
        self.assertEqual(graph.validate(), ())

    def test_zero_from_absence_and_conflict_remain_distinguishable(self):
        graph = EvidenceGraph()
        graph.add_record(record("zero_absent", status="UNVERIFIED", zero_state="absent"))
        graph.add_record(record("zero_conflict", status="DISPUTED", zero_state="conflicting"))
        self.assertEqual(graph.get("zero_absent").zero_state, "absent")
        self.assertEqual(graph.get("zero_conflict").zero_state, "conflicting")
        self.assertNotEqual(graph.get("zero_absent").zero_state, graph.get("zero_conflict").zero_state)

    def test_append_only_records_reject_silent_overwrite(self):
        graph = EvidenceGraph()
        graph.add_record(record("decision", "decision", "SUPPORTED", "Version one"))
        with self.assertRaisesRegex(ValueError, "duplicate record_id"):
            graph.add_record(record("decision", "decision", "VERIFIED", "Silently changed version"))

    def test_supersession_preserves_old_record_and_links_new_version(self):
        graph = EvidenceGraph()
        graph.add_record(record("rule_v1", "procedure", "STALE", "Old rule"))
        graph.add_record(record("rule_v2", "procedure", "SUPPORTED", "Revised rule"))
        # Direction is replacement -> replaced record.
        graph.add_edge(MemoryEdge("rule_v2", "rule_v1", "supersedes"))

        self.assertEqual(graph.get("rule_v1").content, "Old rule")
        self.assertEqual(graph.get("rule_v1").status, "STALE")
        self.assertEqual(graph.superseded_by("rule_v1"), ("rule_v2",))
        self.assertEqual(graph.get("rule_v1").status, "STALE")

    def test_changed_source_finds_transitive_dependents_without_rewriting_status(self):
        graph = EvidenceGraph()
        graph.add_record(record("source_v1", "source", "SUPPORTED", "Source version one"))
        graph.add_record(record("claim_v1", "claim", "SUPPORTED", "Claim derived from source"))
        graph.add_record(record("decision_v1", "decision", "UNVERIFIED", "Decision derived from claim"))
        graph.add_edge(MemoryEdge("claim_v1", "source_v1", "derived_from"))
        graph.add_edge(MemoryEdge("decision_v1", "claim_v1", "derived_from"))

        self.assertEqual(set(graph.dependents("source_v1")), {"claim_v1", "decision_v1"})
        # Impact discovery prompts review; it must not silently decide truth.
        self.assertEqual(graph.get("claim_v1").status, "SUPPORTED")
        self.assertEqual(graph.get("decision_v1").status, "UNVERIFIED")

    def test_supersession_chain_finds_latest_replacement(self):
        graph = EvidenceGraph()
        for rid in ("rule_v1", "rule_v2", "rule_v3"):
            graph.add_record(record(rid, "procedure", "SUPPORTED", rid))
        graph.add_edge(MemoryEdge("rule_v2", "rule_v1", "supersedes"))
        graph.add_edge(MemoryEdge("rule_v3", "rule_v2", "supersedes"))

        self.assertEqual(set(graph.superseded_by("rule_v1")), {"rule_v2", "rule_v3"})

    def test_missing_edge_endpoint_is_rejected(self):
        graph = EvidenceGraph()
        graph.add_record(record("known"))
        with self.assertRaisesRegex(ValueError, "endpoints must already exist"):
            graph.add_edge(MemoryEdge("known", "missing", "supports"))

    def test_invalid_zero_state_is_rejected(self):
        graph = EvidenceGraph()
        with self.assertRaisesRegex(ValueError, "invalid zero_state"):
            graph.add_record(record("bad_zero", zero_state="unknown-ish"))

    def test_independent_verification_is_a_separate_record(self):
        graph = EvidenceGraph()
        graph.add_record(record("claim", status="UNVERIFIED"))
        graph.add_record(record("checker_report", "verification", "SUPPORTED", "A checker report was inspected."))
        graph.add_edge(MemoryEdge("checker_report", "claim", "checks"))

        self.assertEqual(graph.get("checker_report").status, "SUPPORTED")
        self.assertEqual(graph.get("claim").status, "UNVERIFIED")
        self.assertEqual(len(graph.linked("claim", "checks")), 1)


if __name__ == "__main__":
    unittest.main()
