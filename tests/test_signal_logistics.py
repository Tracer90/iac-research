import unittest

from signal_logistics import Signal, SignalLogistics, conservative_classifier


class SignalLogisticsTests(unittest.TestCase):
    def setUp(self):
        self.engine = SignalLogistics()
        self.a = Signal("a", "temperature=72", "sensor-1", confidence=0.9)
        self.b = Signal("b", "temperature=67", "report-2", confidence=0.7,
                        status="contradiction")

    def test_decompose_preserves_content_and_provenance(self):
        result = self.engine.decompose(self.a, conservative_classifier)
        self.assertEqual(result.content, self.a.content)
        self.assertEqual(result.source, self.a.source)
        self.assertEqual(result.status, "unresolved")
        self.assertIn("classified:unresolved", result.history)

    def test_route_is_separate_from_confidence(self):
        result = self.engine.route(self.a, "compare", "conflicting readings")
        self.assertEqual(result.confidence, self.a.confidence)
        self.assertIn("route:compare:conflicting readings", result.history)
        self.assertEqual(self.engine.routes[-1].target_node, "compare")

    def test_reassembly_keeps_parent_ids_and_is_unverified(self):
        result = self.engine.reassemble("c", [self.a, self.b],
                                        content="conflicting temperature reports")
        self.assertEqual(result.parents, ("a", "b"))
        self.assertEqual(result.status, "contradiction")
        self.assertEqual(result.confidence, 0.7)
        self.assertIn("reassembled:unverified", result.history)

    def test_empty_reassembly_rejected(self):
        with self.assertRaises(ValueError):
            self.engine.reassemble("empty", [], content="nothing")

    def test_invalid_confidence_rejected(self):
        with self.assertRaises(ValueError):
            Signal("bad", "x", "test", confidence=1.5)


if __name__ == "__main__":
    unittest.main()
