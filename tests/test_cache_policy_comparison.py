import unittest
from benchmarks.cache_policy_comparison import compare_cache_policies


class CachePolicyComparisonTests(unittest.TestCase):
    def test_three_policies_on_same_seeded_graphs(self):
        result = compare_cache_policies(seed=20261210, cases=1000)
        self.assertTrue(result["pass"], result)
        policies = result["policies"]
        self.assertEqual(policies["exact"]["wrong_final_outputs"], 0)
        self.assertGreater(policies["exact"]["cache_hits"], 0)
        self.assertGreater(policies["faulty"]["wrong_target_reuses"], 0)
        self.assertGreater(policies["faulty"]["masked_target_hits"], 0)
        self.assertEqual(policies["fail_closed"]["cache_hits"], 0)
        self.assertEqual(policies["fail_closed"]["wrong_final_outputs"], 0)
        for policy in policies.values():
            self.assertTrue(policy["accounting_matches"])

    def test_zero_cases_rejected(self):
        with self.assertRaises(ValueError):
            compare_cache_policies(cases=0)


if __name__ == "__main__":
    unittest.main()
