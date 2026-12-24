# Semantic Specification Drift Probe — 2026-12-16

## Purpose
Extend the earlier metadata-only specification drift test with a small semantic probe. It checks whether known equivalent threshold formulations normalize to the same predicate, whether changed comparators/values are detected, and whether ambiguous or unsupported cases are left unresolved.

## Test design
- 18 hand-authored cases: 7 equivalent (including exact controls), 5 mismatches, 3 ambiguous, 3 outside the prototype's supported scope.
- Baseline: exact-string comparison only.
- Candidate: transparent rule-based predicate normalizer for a narrow threshold grammar, with explicit ambiguity and abstention.
- Labels are authored alongside cases. This is a unit test of a small parser, not an independent evaluation of an LLM or the full IAC Cognitive Filter.

## Expected interpretation
The exact-string baseline should fail on legitimate paraphrases and cannot represent uncertainty. The rule prototype should normalize the supported paraphrases, flag changed comparators/values, and abstain where its grammar cannot safely interpret the pair.

## Important limitation
A passing test primarily demonstrates that the implementation matches its own small labeled set. It does **not** show general semantic understanding, robust handling of natural language, or improvement over a real model. The cases and expected labels need independent review before treating this as evidence.

## Reproduction
```bash
python research/tests/semantic_drift_test.py
```

## Next decision gate
Do not expand the parser yet. First review the cases/labels and compare this rule prototype against a real model with the same blinded examples, including adversarial paraphrases and unseen cases. Keep unsupported cases as abstentions rather than forcing a verdict.


## Initial implementation check
A local execution of a mirror of the rule logic matched all 18 authored labels (18/18) after fixing a comparator-precedence bug: “no more than 7” was initially misread as “more than 7.” This is useful as a regression check, but it is not an execution of the exact GitHub file: direct repository cloning was unavailable in the runtime. Run the reproduction command in a repository checkout to confirm the committed artifact itself.
