import unittest

from benchmarks.provenance_completeness_gate import provenance_gate_sweep, run_pair, Observation


class ProvenanceCompletenessGateTests(unittest.TestCase):
    def test_gate_recomputes_unknown_or_incomplete_provenance(self):
        result = provenance_gate_sweep(cases=1000)
        self.assertTrue(result["pass"], result)
        for status in ("UNKNOWN", "INCOMPLETE", "UNVERIFIED_CLAIM"):
            row = result["results"][status]["verified_only"]
            self.assertEqual(row["wrong"], 0)
            self.assertEqual(row["hits"], 0)

    def test_verified_complete_dependencies_allow_safe_reuse(self):
        result = provenance_gate_sweep(cases=1000)
        row = result["results"]["VERIFIED_COMPLETE"]["verified_only"]
        self.assertEqual(row["wrong"], 0)
        self.assertGreater(row["hits"], 0)

    def test_false_completeness_certificate_is_not_magically_repaired(self):
        first = Observation(4, 1, ("x",), "VERIFIED_COMPLETE")
        second = Observation(4, 9, ("x",), "VERIFIED_COMPLETE")
        result = run_pair(first, second, policy="verified_only")
        self.assertTrue(result["wrong"])
        self.assertEqual(result["cache_hits"], 1)

    def test_zero_cases_rejected(self):
        with self.assertRaises(ValueError):
            provenance_gate_sweep(cases=0)


if __name__ == "__main__":
    unittest.main()
