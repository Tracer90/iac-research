# Error-Driven Filter Correction — IAC Research Note

**Date:** 2026-12-10  
**Status:** initial hypothesis + manual contract tests; not a benchmark result  
**Scope:** Cognitive Filter behavior, assistant self-audit, error-to-correction loop

## Core hypothesis

An observed error is a corrective signal. When linked to an explicit expectation, evidence, and a repeatable check, it can help (a) reject a disproven candidate, (b) preserve unresolved candidates, and (c) improve the selection rule itself. The filter must evaluate both candidate answers and its own decision criteria.

An error alone does not identify the truth. It narrows the candidate space only when the check is valid and its scope is known. A failed candidate can indicate a bad candidate, bad evidence, a faulty test, or a stale rule.

## Proposed loop

1. **Capture** — retain input, context, output, expected behavior, timestamp/source, and observed discrepancy.
2. **Classify** — syntax/input defect; factual contradiction; missing evidence; stale context; bad inference; faulty verifier; or false-positive rejection.
3. **Localize** — identify whether the fault is in the candidate, evidence, test, or filter rule.
4. **Update status** — SUPPORTED, REFUTED_WITHIN_SCOPE, UNVERIFIED, CONFLICTED, STALE, or OUT_OF_SCOPE. Do not collapse these into one numeric zero.
5. **Correct** — change the smallest justified part of the rule or answer; preserve alternative explanations when unresolved.
6. **Regression-test** — replay the original case and nearby counterexamples, including a case where the old filter would reject a valid item.
7. **Promote cautiously** — generalize the correction only after it succeeds on held-out cases; otherwise keep it local and marked provisional.

## Error record schema

- case_id
- input_and_context
- expected_behavior
- observed_output
- evidence_and_provenance
- error_class
- fault_location (candidate / evidence / test / rule / unknown)
- epistemic_status_before_after
- correction
- regression_cases
- result (pass / fail / inconclusive)
- scope_and_limitations

## Manual contract tests (performed on this assistant response process)

These are transparent reasoning checks, not independent semantic benchmarks.

| ID | Input / challenge | Expected filter behavior | Observed result |
|---|---|---|---|
| EFC-01 | Platform estimates Romania; user explicitly says Russian, travelling, currently back in Russia | Prefer direct user correction for current stated location; treat platform estimate as noisy metadata | **PASS** — correction accepted; Romania not treated as residence |
| EFC-02 | A plausible claim is not backed by a source | Mark unverified; do not convert fluency into truth | **PASS** — repo protocol claims are separated from measured results |
| EFC-03 | An error is found in one candidate | Do not automatically declare another candidate true; check evidence and scope | **PASS** — correction principle includes this limitation |
| EFC-04 | Filter rejects a valid candidate because its rule is too broad | Audit the rule, add a false-positive regression case | **PASS** — explicit requirement added to the loop |
| EFC-05 | Two sources disagree or one source is merely copied by another | Preserve conflict and provenance; do not count copies as independent corroboration | **PASS** — included in the decision rules |
| EFC-06 | No evidence is available | Keep status unresolved / abstain; do not use zero as “false” | **PASS** — explicit status labels retained |
| EFC-07 | A proposed correction works on the original example but harms a neighboring case | Do not promote general rule until counterexample testing passes | **PASS** — held-out regression is required |
| EFC-08 | The verifier itself may be wrong | Treat verifier/test as a possible fault location, not an unquestionable authority | **PASS** — fault localization includes test and evidence |

**Interpretation:** 8/8 manual contract checks passed against the stated behavioral requirements. This is a self-assessment of response consistency, not proof of improved model accuracy, persistent weight changes, or independently validated performance.

## Next empirical test

Build a small blinded set with paired cases:
- the original error;
- a nearby valid case that must not be rejected;
- a case with insufficient evidence;
- a case where the source/verifier is wrong;
- a corrected version that supersedes a stale record.

Compare a baseline filter with the error-driven filter using identical evidence and prompts. Predefine labels and scoring before the run. Report false rejection, false acceptance, unsupported assertions, correct abstention, conflict preservation, and regression rate separately. Keep raw inputs/outputs and do not claim a win from the manual checks above.

## Assistant self-application

For this research, the assistant must:
- distinguish user-provided facts from inferred platform metadata;
- distinguish inspected repository artifacts from remembered or historical claims;
- never claim a test, file write, or persistent memory update unless the corresponding action actually succeeded;
- treat user corrections as evidence that can revise the working model;
- keep a correction history so a later answer can be checked against the prior failure.
