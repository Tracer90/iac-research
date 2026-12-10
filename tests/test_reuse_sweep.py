import unittest
from benchmarks.reuse_sweep import Cache, adversarial_metadata_checks, adversarial_metadata_sweep, dependency_edge_omission_sweep, check_dependency_invalidation, check_multilevel_invalidation, randomized_dag_stress, run_case

class ReuseSweepTests(unittest.TestCase):
    def test_controlled_repetition_counts(self):
        expected = {0: 200, 25: 150, 50: 100, 90: 20}
        for pct, distinct in expected.items():
            with self.subTest(pct=pct):
                result = run_case(200, pct, repeats=2)
                self.assertTrue(result["outputs_equal"])
                self.assertEqual(result["reuse_executions"], distinct)
                self.assertEqual(result["cache_hits"], 200 - distinct)

    def test_changed_source_invalidates_downstream(self):
        result = check_dependency_invalidation()
        self.assertTrue(result["pass"])
        self.assertFalse(result["stale_downstream_result_reused"])

    def test_exact_key_does_not_reuse_near_match(self):
        cache = Cache()
        self.assertNotEqual(cache.run((1, 2, 3), 5), cache.run((1, 2, 4), 5))
        self.assertEqual(cache.executions, 2)
        self.assertEqual(cache.hits, 0)

    def test_context_and_algorithm_versions_separate_entries(self):
        cache = Cache()
        x = (1, 2, 3)
        cache.run(x, 5, "c1", "a1")
        cache.run(x, 5, "c2", "a1")
        cache.run(x, 5, "c2", "a2")
        self.assertEqual(cache.executions, 3)


    def test_multilevel_source_and_intermediate_invalidation(self):
        result = check_multilevel_invalidation()
        self.assertTrue(result["pass"])
        self.assertEqual(result["original"], (20, 23, 115))
        self.assertEqual(result["changed_source"], (22, 25, 125))
        self.assertEqual(result["changed_intermediate"], (22, 999, 4995))

    def test_seeded_randomized_dags_match_full_recompute(self):
        result = randomized_dag_stress(seed=20261210, cases=1000)
        self.assertTrue(result["pass"], result)
        self.assertEqual(result["cases"], 1000)


    def test_adversarial_dependency_omission_and_key_collision_are_detected(self):
        result = adversarial_metadata_checks()
        self.assertTrue(result["pass"], result)
        self.assertTrue(result["omitted_dependency_detected"])
        self.assertTrue(result["key_collision_detected"])
        self.assertTrue(result["exact_key_control_correct"])


    def test_adversarial_metadata_sweep_1000_cases(self):
        result = adversarial_metadata_sweep(cases=1000)
        self.assertTrue(result["pass"], result)
        self.assertEqual(result["omitted_dependency_stale_cases"], 1000)
        self.assertEqual(result["wrong_reuses_from_lossy_key"], result["lossy_key_collisions"])
        self.assertEqual(result["exact_tuple_key_mismatches"], 0)


    def test_dag_dependency_edge_omission_sweep_1000_cases(self):
        result = dependency_edge_omission_sweep(cases=1000)
        self.assertTrue(result["pass"], result)
        self.assertGreater(result["stale_reuse_cases"], 0)
        self.assertEqual(result["mismatches_detected_by_full_recompute"], result["stale_reuse_cases"])
        self.assertEqual(result["fail_closed_correct_cases"], 1000)

    def test_unknown_provenance_fails_closed(self):
        from benchmarks.reuse_sweep import ProvenanceDAG
        dag = ProvenanceDAG()
        known = dag.compute(10, source_version="v1")
        before = dag.executions
        unknown = dag.compute(10, source_version=None)
        self.assertEqual(known, unknown)
        self.assertEqual(dag.executions - before, 3)

if __name__ == "__main__":
    unittest.main()
