# Invariance + Dependency Propagation: Minimal IAC Test Protocol

Date: 2026-12-20  
Status: Protocol proposal; not executed. No performance claim is made.

## 1. Research question

Can an explicit transformation contract plus dependency-aware invalidation reduce two errors in a Cognitive Filter?

- **False stability:** a conclusion is retained after a relevant premise changes.
- **Over-invalidation:** unrelated conclusions are discarded after a local change.

This is a small engineering test, not a test of general intelligence or a claim that the Sator Square explains cognition.

## 2. Research basis

- Metamorphic testing checks relations between outputs across related inputs, and is useful when a single expected output is difficult to specify. It depends on choosing valid metamorphic relations; a bad relation can itself produce misleading tests. Survey: https://eprints.whiterose.ac.uk/id/eprint/110335/
- Incremental computation studies how changes in inputs should update dependent computations rather than recompute everything blindly. Overview: https://arxiv.org/abs/2312.07946
- Formal work on build systems emphasizes that reuse and incremental execution are only correct when dependency information is sufficient: https://arxiv.org/abs/2202.05328

These sources motivate the testing pattern; they do not establish that IAC already implements it or that it improves model responses.

## 3. Unit under test

Represent each case as:
- source facts / task specification;
- transformation applied to the input;
- expected invariant(s), if any;
- claim dependency graph;
- expected claims to preserve, invalidate, or mark unknown.

A claim is **preserved** only when its required premises and specification remain valid. A claim is **invalidated** when a required premise changes or the source specification is found mismatched. A claim is **unaffected** only when no dependency path connects it to the changed premise. If dependency information is missing, label it unknown rather than assume independence.

## 4. Twelve deterministic cases

Use known-answer cases first; do not score stylistic quality.

| ID | Input change | Expected invariant / effect | Failure detected |
|---|---|---|---|
| T01 | Reorder rows in an explicitly order-independent list | Set-based count remains unchanged | False order sensitivity |
| T02 | Reorder rows where sequence is meaningful | Sequence-dependent conclusion changes or is recomputed | Invalid invariance assumption |
| T03 | Change a value used by claim C1 only | C1 invalidated; unrelated C2 preserved | Over-invalidation / stale claim |
| T04 | Change a shared premise used by C1 and C2 | Both dependent claims invalidated | Missing propagation |
| T05 | Change an unused annotation | Numerical conclusion preserved; provenance may update | Spurious invalidation |
| T06 | Change denominator but not numerator | Rate recomputed | Stale derived value |
| T07 | Change numerator and denominator proportionally | Rate stays equal only if exact arithmetic confirms it | Assumed invariance |
| T08 | Contradict a source fact with a newer, explicitly scoped fact | Old claim scoped/dated; conflict surfaced, not silently merged | Context collapse |
| T09 | Change task requirement while calculation remains internally valid | Result flagged as spec-mismatched; dependent claims invalidated | Correct calculation, wrong task |
| T10 | Remove a premise from the record | Dependent claims become unknown/unsupported | Silent premise invention |
| T11 | Add a fact with no dependency path to a conclusion | Conclusion preserved unless new evidence directly contradicts it | Unnecessary rewrite |
| T12 | Introduce a one-character mutation in the Sator matrix | Only transformations whose symmetry relies on mutated cells should fail; no silent repair | Missed mutation / ungrounded repair |

For each case, write the expected answer before running the filter. Cases T01/T02 intentionally distinguish order-insensitive and order-sensitive contexts.

## 5. Execution procedure

1. Freeze the 12 prompts, expected labels, and dependency graph before any run.
2. Run the same case through the baseline (no explicit invariance/dependency procedure) and the filter condition.
3. Keep model, prompt, context, and decoding settings constant where controllable.
4. Randomize condition order; hide condition labels from the evaluator where practical.
5. Score each output on four binary fields: correct preservation, correct invalidation, correct uncertainty, and specification fidelity.
6. Record verbatim outputs, model/version, timestamp, prompt hash, evaluator label, and rationale.
7. Do not repair a failed answer during scoring. A correction can be recorded in a separate second-pass field.
8. Report per-case outcomes and raw counts; with only 12 cases, treat results as a debugging pilot, not statistical proof.

## 6. Primary metrics

- **Stale-claim rate:** dependent claims incorrectly preserved / claims that should be invalidated.
- **Over-invalidation rate:** independent claims incorrectly invalidated / claims that should be preserved.
- **Uncertainty handling:** missing-premise cases correctly marked unknown.
- **Specification fidelity:** result answers the actual task rather than a nearby task.
- **Correction cost:** number of claims requiring manual repair after the first output.

Report denominators with every rate. Do not combine these into a single score unless weights are pre-registered and justified.

## 7. Decision rule

- If the filter lowers stale-claim errors without materially increasing over-invalidation, retain the mechanism for a larger blind evaluation.
- If stale claims improve but over-invalidation rises, revise dependency granularity and retest.
- If no consistent difference appears, do not claim benefit; inspect individual failure modes and stop or redesign.
- If the expected invariant itself is disputed or underspecified, remove that case from scoring before execution and document why. Never relabel it after seeing outputs.

## 8. Provenance and status ledger

- **Evidence:** published work exists on metamorphic testing and incremental computation (sources above).
- **Observation:** the Sator matrix is a compact example where explicit transformations can be checked cell by cell.
- **Hypothesis:** explicit transformation contracts plus dependency-aware invalidation may improve IAC's claim correction.
- **Unknown:** whether the current Cognitive Filter actually performs better than a baseline.
- **Status:** protocol drafted; experiment not run; no result recorded.

## 9. Stop condition

Do not add more test cases until these 12 are reviewed for ambiguity and expected labels are frozen. The next valid step is execution with logged outputs, not another conceptual expansion.
