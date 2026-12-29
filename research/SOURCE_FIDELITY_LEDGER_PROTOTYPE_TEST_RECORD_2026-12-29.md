# Bounded Source-Fidelity Prototype — Initial Test Record

**Date:** 2026-12-29  
**Status:** isolated unit tests passed for the new prototype. This is not a full repository test run, not an end-to-end agent run, and not an A/B evaluation.

## Files added to this branch

- `experiments/spec_fidelity_ledger.py`
- `tests/test_spec_fidelity_ledger.py`

## What the prototype does

A deterministic, model-independent claim ledger that stores:
- claim ID, text, source reference and scope;
- explicit dependency IDs and whether the dependency map is complete, ambiguous or missing;
- a small epistemic status vocabulary: `unverified`, `supported`, `contradicted`, `stale`, `unknown_impact`;
- append-only status-change events with reason strings.

If an upstream claim is marked contradicted or stale:
- claims connected through known dependency paths become stale;
- claims with ambiguous/missing dependency declarations in the same scope become unknown-impact;
- claims in unrelated scopes remain unchanged;
- an independently contradicted descendant retains its contradicted status;
- unresolved/stale/unknown claims produce ABSTAIN rather than ACCEPT.

It also includes a transparent heuristic that selects a candidate test by the number of distinct predicted outcomes per cost. This is **not** Bayesian information gain: it assumes predicted outcomes are supplied and does not model probabilities.

## Tests executed

Ten unit tests passed in an isolated local harness using the same module and test source committed here:

1. unsupported/unknown state abstains;
2. upstream source mismatch invalidates known descendants only;
3. ambiguous dependency links do not imply independence;
4. missing dependency links create unknown impact in the same scope;
5. the test-selection heuristic prefers stronger separation per cost;
6. independently contradicted descendants retain their status while downstream claims are stale;
7. dangling dependency IDs are treated as unknown impact;
8. explicitly linked dependencies are invalidated across scopes;
9. dependency cycles terminate without an infinite loop;
10. invalid claim/test inputs are rejected.

**Result:** 10 passed, 0 failed.

## What this does not prove

- The full IAC repository test suite was not run.
- The module is not integrated into the packaged Cognitive Filter or the live agent.
- No LLM, external verifier, retrieval system, or diffusion model is used.
- The confidence field is not calibrated; the prototype intentionally does not infer a probability of truth.
- The test-selection heuristic is not an empirically validated policy.
- No comparison against Hegel Machine or EpiCompass was executed.
- No Specification Fidelity A/B test was run.
- These mechanics are not claimed to be novel; the prior-art comparison shows close precedents for much of the broader architecture.

## Next bounded step

Next, add explicit source-version-change handling and then implement a small frozen evaluation adapter that compares baseline vs ledger-assisted review on independently labelled cases. Do not call it blind unless labels are concealed from the model and a separate custodian controls the key. Do not merge this branch until repository-wide checks and an integration review pass.


## Follow-up implementation — source versions and paired evaluation adapter

Added after the initial record:

- Claim.source_version and ClaimLedger.revise_source_version(...): a changed source version marks the affected claim stale and propagates invalidation to known dependents. Repeating the same version is a no-op; an empty version is rejected.
- experiments/evaluate_spec_fidelity.py: post-hoc paired metrics for externally prepared cases, reporting false accepts, false rejects, abstentions, coverage, accuracy on decided cases and selective error rate separately.
- tests/test_evaluate_spec_fidelity.py: tests for paired metric accounting and invalid/duplicate inputs.
- Additional tests in tests/test_spec_fidelity_ledger.py cover source-version changes, unchanged-version no-op, and empty-version rejection.

**Verification status for this follow-up:** code and tests were committed to the branch, but these new tests have **not yet been executed** in a runnable repository checkout. No benchmark or A/B results are available. The evaluator does not create labels, hide the gold key, execute either system, or guarantee blinding; those must be provided by a separate evaluation protocol.
