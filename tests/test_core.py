import json
import tempfile
import unittest
from pathlib import Path

from iac_core.schema import validate_edge, validate_record
from iac_core.store import append_event, verify_event_log


VALID = {
    "id": "r1", "text": "test", "status": "observation", "source": "unit-test",
    "recorded_time": "2026-12-18T00:00:00Z", "valid_time": None,
    "support_status": "not_assessed", "tags": []
}


class SchemaTests(unittest.TestCase):
    def test_valid_record(self):
        self.assertEqual(validate_record(VALID), [])

    def test_unknown_status_rejected(self):
        row = dict(VALID, status="probably_true")
        self.assertTrue(any("status" in e for e in validate_record(row)))

    def test_missing_time_is_not_guessed(self):
        row = dict(VALID)
        row.pop("recorded_time")
        self.assertTrue(any("missing required fields" in e for e in validate_record(row)))

    def test_candidate_cannot_be_accepted_as_evidence(self):
        edge = {"id":"e1","source_id":"r1","target_id":"r2","type":"related_to","layer":"candidate","accepted":True}
        self.assertTrue(any("cannot be accepted" in e for e in validate_edge(edge, {"r1","r2"})))

    def test_missing_endpoint_rejected(self):
        edge = {"id":"e1","source_id":"r1","target_id":"missing","type":"supports","layer":"evidence"}
        self.assertTrue(any("unknown target_id" in e for e in validate_edge(edge, {"r1"})))


class EventLogTests(unittest.TestCase):
    def test_hash_chain_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "events.jsonl"
            append_event(path, "created", {"id":"r1"})
            append_event(path, "updated", {"id":"r1","reason":"correction"})
            self.assertEqual(verify_event_log(path), [])

    def test_tampering_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "events.jsonl"
            append_event(path, "created", {"id":"r1"})
            event = json.loads(path.read_text(encoding="utf-8"))
            event["payload"]["id"] = "r2"
            path.write_text(json.dumps(event) + "\n", encoding="utf-8")
            self.assertTrue(verify_event_log(path))


if __name__ == "__main__":
    unittest.main()
