import unittest
from benchmarks.randomized_edge_faults import randomized_edge_fault_sweep


class RandomizedEdgeFaultTests(unittest.TestCase):
    def test_seeded_hidden_edge_sweep(self):
        result = randomized_edge_fault_sweep(seed=20261210, cases=1000)
        self.assertTrue(result["pass"], result)
        self.assertEqual(result["cases"], 1000)
        self.assertGreater(result["wrong_reuse_cases"], 0)
        self.assertEqual(result["oracle_detected_wrong_reuse"], result["wrong_reuse_cases"])
        self.assertEqual(result["fail_closed_correct_cases"], 1000)
        self.assertEqual(result["target_cache_hits"], 1000)
        self.assertGreater(result["masked_nonwrong_hits"], 0)


if __name__ == "__main__":
    unittest.main()
