"""Persistence and integrity contracts for the append-only memory log."""
import json
import tempfile
import unittest
from pathlib import Path

from memory.evidence_graph import MemoryEdge, MemoryRecord
from memory.store import JsonlMemoryStore, MemoryIntegrityError


class JsonlMemoryStoreTests(unittest.TestCase):
    def test_round_trip_records_and_edges(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "memory.jsonl"
            store = JsonlMemoryStore(path)
            store.add_record(MemoryRecord("source", "source", "SUPPORTED", "Source page was inspected."))
            store.add_record(MemoryRecord("claim", "claim", "UNVERIFIED", "Claim has not been independently checked."))
            store.add_edge(MemoryEdge("source", "claim", "supports"))

            reopened = JsonlMemoryStore(path)
            self.assertEqual(len(reopened.graph.records), 2)
            self.assertEqual(len(reopened.graph.edges), 1)
            self.assertEqual(reopened.graph.get("claim").status, "UNVERIFIED")
            self.assertEqual(reopened.graph.validate(), ())

    def test_duplicate_record_does_not_append_corrupt_event(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "memory.jsonl"
            store = JsonlMemoryStore(path)
            store.add_record(MemoryRecord("r1", "claim", "UNVERIFIED", "Original"))
            before = path.read_text(encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate record_id"):
                store.add_record(MemoryRecord("r1", "claim", "VERIFIED", "Overwrite attempt"))
            self.assertEqual(path.read_text(encoding="utf-8"), before)
            self.assertEqual(JsonlMemoryStore(path).graph.get("r1").content, "Original")

    def test_payload_tampering_is_detected(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "memory.jsonl"
            store = JsonlMemoryStore(path)
            store.add_record(MemoryRecord("r1", "claim", "UNVERIFIED", "Original"))
            event = json.loads(path.read_text(encoding="utf-8"))
            event["event"]["data"]["content"] = "Silently altered"
            path.write_text(json.dumps(event) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(MemoryIntegrityError, "hash mismatch"):
                JsonlMemoryStore(path)

    def test_truncated_or_malformed_line_is_detected(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "memory.jsonl"
            path.write_text('{"seq": 1, "event":', encoding="utf-8")
            with self.assertRaisesRegex(MemoryIntegrityError, "invalid JSON"):
                JsonlMemoryStore(path)

    def test_reopening_and_appending_preserves_chain(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "memory.jsonl"
            JsonlMemoryStore(path).add_record(MemoryRecord("r1", "event", "SUPPORTED", "Observed event"))
            reopened = JsonlMemoryStore(path)
            reopened.add_record(MemoryRecord("r2", "decision", "UNVERIFIED", "Provisional interpretation"))
            final = JsonlMemoryStore(path)
            self.assertEqual([r.record_id for r in final.graph.records], ["r1", "r2"])
            self.assertEqual(len(path.read_text(encoding="utf-8").splitlines()), 2)

    def test_reverse_dependency_traversal_survives_reload(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "memory.jsonl"
            store = JsonlMemoryStore(path)
            store.add_record(MemoryRecord("source_v1", "source", "SUPPORTED", "Initial source"))
            store.add_record(MemoryRecord("claim_v1", "claim", "SUPPORTED", "Claim based on source"))
            store.add_record(MemoryRecord("decision_v1", "decision", "UNVERIFIED", "Decision based on claim"))
            store.add_edge(MemoryEdge("claim_v1", "source_v1", "derived_from"))
            store.add_edge(MemoryEdge("decision_v1", "claim_v1", "derived_from"))

            reopened = JsonlMemoryStore(path)
            self.assertEqual(set(reopened.graph.dependents("source_v1")), {"claim_v1", "decision_v1"})
            self.assertEqual(reopened.graph.get("claim_v1").status, "SUPPORTED")
            self.assertEqual(reopened.graph.get("decision_v1").status, "UNVERIFIED")


if __name__ == "__main__":
    unittest.main()
