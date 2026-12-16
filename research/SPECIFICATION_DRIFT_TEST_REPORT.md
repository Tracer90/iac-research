# Specification-drift test — first synthetic run
Date: 2026-12-16
Status: Executed toy unit test; not a benchmark of the full Cognitive Filter.

## Question
Can a validator detect when a formalized task's metadata differs from the source task, rather than only checking the encoded derivation?

## Method
A deterministic Python test compares four explicit fields: domain, sign constraint, unit, and boundary convention. It uses 12 labelled cases: 9 planted mismatches and 3 unchanged controls. The baseline intentionally represents a derivation-only validator that never compares source and encoded specifications. The fidelity rule flags a case when the metadata records differ.

## Result
- Cases: 12
- Planted mismatches: 9
- Controls: 3
- Baseline detected: 0/9 mismatches; false alarms 0/3
- Explicit metadata fidelity rule detected: 9/9 mismatches; false alarms 0/3
- Assertions: PASS

## Interpretation and limits
This result is expected by construction: the baseline is defined not to inspect specification fidelity, while the added rule compares the exact metadata fields used to construct the examples. It demonstrates that the proposed distinction is implementable and that the toy test catches its seeded cases. It does **not** show that an LLM, natural-language parser, or the complete Cognitive Filter can reliably extract these fields from ambiguous real prompts. The test does not measure semantic equivalence, missed categories, latency, or generalization.

## Next meaningful test
Have two independent annotators label source/encoded pairs from realistic tasks; include paraphrases, ambiguous units, hidden assumptions, equivalent-but-differently-worded specifications, and mismatches outside the four metadata fields. Then compare a simple metadata rule with the Cognitive Filter, reporting precision, recall, false-positive rate, and adjudicated examples.
