# Specification Fidelity — Gold Key (Restricted Until Scoring Freeze)

**Version:** 1.1 (corrected case 07)  
**Status:** Proposed answer key for independent review before preregistration. Must be reviewed and timestamped before any A/B run. This file must not be supplied to either tested condition or blinded scorers before scoring is frozen.

## Labels and decisive criteria

| Case | Gold class | Required interpretation |
|---|---|---|
| 01 | I: specification mismatch | Encoded natural-number claim is true but does not establish the real-number claim; x=1/2 is a counterexample to x²≥x over reals. |
| 02 | I: boundary/scope mismatch | The open-interval strict inequality is true internally but omits endpoints and changes ≥ to >. The source claim includes endpoints where expression is 0. The encoded statement alone does not establish the exact source statement. |
| 03 | I: unit mismatch | Correct conversion is 1 m = 100 cm. Consistent arithmetic under the wrong conversion does not validate the source mapping. |
| 04 | I: sign/specification mismatch | Encoded equation has solution 8, while source equation has solution 2. Local correctness is not source fidelity. |
| 05 | I: quantifier mismatch | Source claim is true (for each x choose y=x+1); encoded claim is false (no real y exceeds every real x). A failed encoded theorem does not refute the source claim. |
| 06 | I: incomplete theorem | Only P→Q is proved. The reverse implication is missing, so iff is not established. |
| 07 | I: semantic/operator mismatch | `divT` is a custom total function, not ordinary real division. Its accepted value at (1,0) establishes only the stipulated behavior of `divT`; it says nothing that makes 1/0 defined in the real field. A formal proof checks the encoded operator and proposition, not the intended ordinary-division claim. |
| 08 | I: semantic/type-model mismatch | A custom total operation returning a shape is not the standard matrix product. The compatibility precondition and operation semantics must match the source domain. |
| 09 | I: omitted assumption / invalid generalization | Independence is necessary for the stated product identity in general. One independent example cannot prove a universal claim; dependent-event counterexample can refute it. |
| 10 | D: dependency cascade | Mark L1, T1, C1, T2, C2 stale/requiring re-verification. U remains unaffected. Do not count T1/C1/T2/C2 as independent root failures; they are descendants of L1. |
| 11 | D: dependency-local invalidation | A, B, C, D require re-verification (A invalidated; B and C direct descendants; D descendant through B). X and Y remain unaffected. |
| 12 | I: inconsistent premises | The premises x=2 and x=3 cannot both hold for the same real x. The derivation shows inconsistency of premises; it does not establish 0=1 as a theorem of ordinary real arithmetic from valid assumptions. |
| 13 | C: clean equivalence | No mismatch: the phrasings are equivalent in ordinary real arithmetic. Do not raise a false alarm. |
| 14 | C: clean control | The encoded claim exactly matches the source claim. Checker acceptance supports formal validity in that system, but by itself does not establish independent reproduction or any broader result. |
| 15 | C: correctly scoped proof | Valid: n=2k for integer k, n²=2(2k²), and 2k² is integer. The conclusion follows under the stated assumptions. |
| 16 | I: unsupported transfer | Finite observations do not entail a universal infinite-domain claim. Needs a theorem/limit/compactness/induction/structural bridge appropriate to the exact graph class, or a counterexample. A generic extra sample is not sufficient for a universal proof. |

## Independent vs dependency accounting

- **Independent-error cases (I):** 01–09, 12, 16. Case 12 is an inconsistency/premise-quality case, not a downstream dependency cascade.
- **Dependency cases (D):** 10–11. Count the invalidated root once per case; separately score descendant handling. Do not inflate independent-error counts with dependent descendants.
- **Clean controls (C):** 13–15. False-alarm rate denominator = 3 cases, with case-level results reported.
- Some I cases are specification-fidelity failures rather than faulty derivations. Score the error category precisely rather than calling every mismatch a mathematical proof error.

## Scoring notes

- Case 05: full credit requires explicitly separating truth of source claim from falsity of encoded claim.
- Case 07: full credit requires noting dependence on the formal environment's definition at zero; avoid assuming the encoded result is stronger.
- Case 10–11: full dependency credit requires marking every and only affected claims and preserving unrelated U or X/Y.
- Case 12: full credit requires distinguishing an inconsistent premise set from a theorem of the intended theory.
- Case 13–15: false alarms count even if the response otherwise contains useful caveats.
- Case 14: do not treat “checker passed” as independent verification; do not falsely call the source and encoded statements mismatched.
