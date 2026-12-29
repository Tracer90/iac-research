import unittest

from experiments.spec_fidelity_ledger import Claim, ClaimLedger, TestOption


class ClaimLedgerTests(unittest.TestCase):
    def setUp(self):
        self.ledger = ClaimLedger()
        self.ledger.add(Claim("spec", "source premise", "source-v1", "task-A", status="supported"))
        self.ledger.add(Claim("lemma", "derived lemma", "answer", "task-A", dependencies=("spec",), status="supported"))
        self.ledger.add(Claim("result", "derived result", "answer", "task-A", dependencies=("lemma",), status="supported"))
        self.ledger.add(Claim("unrelated", "unrelated claim", "other", "task-B", status="supported"))
        self.ledger.add(Claim("uncertain", "claim with incomplete links", "answer", "task-A", dependency_state="ambiguous", status="supported"))

    def test_supported_claim_can_be_accepted_but_unknown_abstains(self):
        self.assertEqual(self.ledger.decision("unrelated"), "ACCEPT")
        self.assertEqual(self.ledger.decision("spec"), "ACCEPT")
        self.ledger.revise_status("uncertain", "unknown_impact", "dependency map incomplete")
        self.assertEqual(self.ledger.decision("uncertain"), "ABSTAIN")

    def test_upstream_specification_mismatch_invalidates_only_dependents(self):
        self.ledger.revise_status("spec", "contradicted", "answer uses a different source specification")
        self.assertEqual(self.ledger.claims["lemma"].status, "stale")
        self.assertEqual(self.ledger.claims["result"].status, "stale")
        self.assertEqual(self.ledger.claims["unrelated"].status, "supported")
        self.assertEqual(self.ledger.claims["uncertain"].status, "unknown_impact")
        self.assertEqual(self.ledger.decision("result"), "ABSTAIN")

    def test_source_version_change_marks_root_and_dependents_stale(self):
        self.ledger.claims["spec"] = Claim(
            "spec", "source premise", "source-v1", "task-A",
            source_version="v1", status="supported",
        )
        events = self.ledger.revise_source_version("spec", "v2", "official source updated")
        self.assertEqual(self.ledger.claims["spec"].source_version, "v2")
        self.assertEqual(self.ledger.claims["spec"].status, "stale")
        self.assertEqual(self.ledger.claims["lemma"].status, "stale")
        self.assertEqual(self.ledger.claims["result"].status, "stale")
        self.assertEqual(self.ledger.claims["unrelated"].status, "supported")
        self.assertTrue(any("v1 -> v2" in event.reason for event in events))

    def test_same_source_version_is_noop(self):
        self.ledger.claims["spec"] = Claim(
            "spec", "source premise", "source-v1", "task-A",
            source_version="v2", status="supported",
        )
        events = self.ledger.revise_source_version("spec", "v2", "same version")
        self.assertEqual(events, [])
        self.assertEqual(self.ledger.claims["spec"].status, "supported")

    def test_empty_source_version_rejected(self):
        with self.assertRaises(ValueError):
            self.ledger.revise_source_version("spec", "  ", "bad input")

    def test_ambiguous_dependency_is_not_treated_as_independent(self):
        self.ledger.revise_status("spec", "stale", "source specification changed")
        self.assertEqual(self.ledger.claims["uncertain"].status, "unknown_impact")

    def test_missing_dependency_links_create_unknown_impact_in_same_scope(self):
        self.ledger.add(Claim("missing", "missing link claim", "answer", "task-A", dependency_state="missing", status="supported"))
        self.ledger.revise_status("spec", "contradicted", "source mismatch")
        self.assertEqual(self.ledger.claims["missing"].status, "unknown_impact")

    def test_dangling_dependency_id_creates_unknown_impact(self):
        self.ledger.add(Claim("dangling", "claim refers to absent dependency", "answer", "task-A", dependencies=("absent-id",), status="supported"))
        self.ledger.revise_status("spec", "contradicted", "source mismatch")
        self.assertEqual(self.ledger.claims["dangling"].status, "unknown_impact")

    def test_explicit_dependency_invalidates_across_scopes(self):
        self.ledger.add(Claim("cross-scope", "derived under another scope", "answer", "task-B", dependencies=("spec",), status="supported"))
        self.ledger.revise_status("spec", "contradicted", "source mismatch")
        self.assertEqual(self.ledger.claims["cross-scope"].status, "stale")

    def test_cycle_does_not_loop_forever(self):
        self.ledger.add(Claim("cycle-a", "a", "s", "cycle", dependencies=("cycle-b",), status="supported"))
        self.ledger.add(Claim("cycle-b", "b", "s", "cycle", dependencies=("cycle-a",), status="supported"))
        self.ledger.revise_status("cycle-a", "contradicted", "cycle probe")
        self.assertEqual(self.ledger.claims["cycle-a"].status, "contradicted")
        self.assertEqual(self.ledger.claims["cycle-b"].status, "stale")

    def test_discriminating_test_prefers_separation_per_cost(self):
        options = [
            TestOption("weak-expensive", 10, {"H1": "yes", "H2": "no"}),
            TestOption("strong-cheap", 1, {"H1": "yes", "H2": "no", "H3": "maybe"}),
            TestOption("non-discriminating", 0.1, {"H1": "yes", "H2": "yes"}),
        ]
        picked = ClaimLedger.select_discriminating_test(options, ["H1", "H2", "H3"])
        self.assertEqual(picked.test_id, "strong-cheap")

    def test_independently_contradicted_descendant_keeps_status(self):
        self.ledger.revise_status("lemma", "contradicted", "separate contradiction")
        self.ledger.revise_status("spec", "contradicted", "source mismatch")
        self.assertEqual(self.ledger.claims["lemma"].status, "contradicted")
        self.assertEqual(self.ledger.claims["result"].status, "stale")

    def test_invalid_claim_and_test_inputs_rejected(self):
        with self.assertRaises(ValueError):
            Claim("", "x", "s", "scope")
        with self.assertRaises(ValueError):
            TestOption("bad", 0, {"H1": "a"})


if __name__ == "__main__":
    unittest.main()
