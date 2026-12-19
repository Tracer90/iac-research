"""Adversarial correctness tests for safe subproblem reuse."""
import unittest

from benchmarks.safe_reuse import SafeReuse, solve_subproblem


class SafeReuseTests(unittest.TestCase):
    def test_reuse_matches_recompute_and_counts_hits(self):
        cache = SafeReuse()
        values = (1, 2, 3)
        kwargs = dict(
            context_factor=4,
            context_version="ctx-1",
            algorithm_version="alg-1",
        )
        first = cache.solve(values, **kwargs)
        second = cache.solve(values, **kwargs)
        self.assertEqual(first, solve_subproblem(values, 4))
        self.assertEqual(second, first)
        self.assertEqual(cache.executions, 1)
        self.assertEqual(cache.hits, 1)

    def test_context_version_invalidates_old_entry(self):
        cache = SafeReuse()
        values = (2, 5)
        first = cache.solve(
            values, context_factor=1, context_version="ctx-1",
            algorithm_version="alg-1"
        )
        second = cache.solve(
            values, context_factor=9, context_version="ctx-2",
            algorithm_version="alg-1"
        )
        self.assertNotEqual(first, second)
        self.assertEqual(second, solve_subproblem(values, 9))
        self.assertEqual(cache.executions, 2)


    def test_context_value_change_invalidates_even_if_version_was_not_bumped(self):
        cache = SafeReuse()
        values = (2, 5)
        first = cache.solve(
            values, context_factor=1, context_version="ctx-1",
            algorithm_version="alg-1"
        )
        second = cache.solve(
            values, context_factor=9, context_version="ctx-1",
            algorithm_version="alg-1"
        )
        self.assertNotEqual(first, second)
        self.assertEqual(second, solve_subproblem(values, 9))
        self.assertEqual(cache.executions, 2)

    def test_algorithm_version_invalidates_old_entry(self):
        cache = SafeReuse()
        values = (2, 5)
        cache.solve(
            values, context_factor=1, context_version="ctx-1",
            algorithm_version="alg-1"
        )
        cache.solve(
            values, context_factor=1, context_version="ctx-1",
            algorithm_version="alg-2"
        )
        self.assertEqual(cache.executions, 2)
        self.assertEqual(cache.hits, 0)

    def test_near_match_is_not_a_cache_hit(self):
        cache = SafeReuse()
        common = dict(
            context_factor=2, context_version="ctx-1",
            algorithm_version="alg-1"
        )
        a = (1, 2, 3)
        b = (1, 2, 4)
        self.assertNotEqual(cache.solve(a, **common), cache.solve(b, **common))
        self.assertEqual(cache.executions, 2)
        self.assertEqual(cache.hits, 0)

    def test_input_order_is_part_of_key(self):
        cache = SafeReuse()
        common = dict(
            context_factor=2, context_version="ctx-1",
            algorithm_version="alg-1"
        )
        a = (1, 2, 3)
        b = (3, 2, 1)
        cache.solve(a, **common)
        cache.solve(b, **common)
        self.assertEqual(cache.executions, 2)


if __name__ == "__main__":
    unittest.main()
