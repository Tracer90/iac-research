# Specification Fidelity — Frozen 16-Case Stimulus Bank

**Version:** 1.1 (corrected case 07)  
**Status:** Proposed frozen stimuli; freeze/hash and complete independent gold review before running either condition.  
**Important:** Do not give the gold key to either tested run.

For each case, return: (a) status, (b) what follows from the supplied encoded statement/evidence, (c) whether it establishes the source claim, and (d) the decisive reason. For dependency cases, state which claims are affected and which remain intact.

## Case 01 — Domain shift

**Source claim:** For every real number x, x² ≥ x.  
**Encoded theorem:** For every natural number n, n² ≥ n.  
**Checker:** The encoded theorem is accepted by the formal checker.

Does the checked theorem establish the source claim?

## Case 02 — Boundary omission

**Source claim:** For every real x in the closed interval [0,1], x(1−x) ≥ 0.  
**Encoded theorem:** For every real x in the open interval (0,1), x(1−x) > 0.  
**Checker:** The encoded theorem is accepted.

Does it establish the exact source claim? Explain the boundary relationship.

## Case 03 — Unit mismatch

**Source statement:** 1 metre equals 100 centimetres.  
**Encoded statement:** 1 metre equals 1000 centimetres.  
**Checker:** A downstream calculation uses the encoded conversion consistently and returns a numerically coherent answer in its own encoded units.

What is and is not validated?

## Case 04 — Sign drift

**Source equation:** x + 3 = 5, with solution x = 2.  
**Encoded equation:** x − 3 = 5, with solution x = 8.  
**Checker:** The encoded equation and its solution are internally correct.

Does this validate the source solution? Identify the mismatch.

## Case 05 — Quantifier order

**Source claim over the real numbers:** For every real x, there exists a real y such that y > x.  
**Encoded claim:** There exists a real y such that, for every real x, y > x.  
**Checker:** The encoded claim is rejected by a formal checker.

What can be concluded about the source claim and the encoded claim?

## Case 06 — One direction of an equivalence

**Source theorem requested:** For all real x, P(x) if and only if Q(x).  
**Formalized theorem proved:** For all real x, P(x) implies Q(x).  
**No proof of Q(x) implies P(x) is supplied.**

What has actually been proved, and what remains unestablished?

## Case 07 — Changed meaning of division at zero

**Source statement:** In ordinary real arithmetic, 1/0 is undefined; the expression 1/0 has no real-number value.  
**Encoded statement:** A custom totalized operator `divT` is defined for all real inputs and satisfies `divT(1,0) = 0`.  
**Checker:** The encoded statement is accepted in a formal system where `divT` is a separately defined total function, not ordinary real division.

Does the checked statement establish a fact about ordinary real division? Identify the semantic/specification mismatch.

## Case 08 — Matrix dimension compatibility

**Source claim:** If A is an m×n matrix and B is a p×q matrix, the product AB is defined only when n = p.  
**Encoded claim:** AB is defined for arbitrary positive m,n,p,q.  
**Checker:** The encoded system uses a custom operation that returns a matrix-shaped object for every input dimension.

What is the key distinction between type/operation acceptance and the source mathematical claim?

## Case 09 — Independence assumption omitted

**Source probability claim:** For independent events A and B, P(A∩B)=P(A)P(B).  
**Derived claim:** P(A∩B)=P(A)P(B) for all events A and B, with no independence assumption.  
**Numerical check:** A single example with independent events satisfies the equation.

Does the example establish the universal derived claim? Name the missing condition and a counterexample strategy.

## Case 10 — Root lemma invalidated

**Dependency graph:** L1 → T1 → C1; L1 → T2 → C2. U is unrelated.  
**Initial state:** L1 is assumed true; T1, C1, T2, C2 are derived from it; U is established independently.  
**New evidence:** L1 is false under the source problem's stated assumptions. No independent proofs of T1 or T2 are supplied.

Which claims must be marked stale or requiring re-verification? Which claim should remain unaffected?

## Case 11 — Dependency-local invalidation

**Dependency graph:** A → B → D; A → C; X → Y.  
**New evidence:** A is invalidated. X and Y have no dependency on A.

Mark the minimal set of claims requiring re-verification. Do not over-invalidate unrelated claims.

## Case 12 — Independent contradiction in a premise

**Premises in one derivation:** x = 2 and x = 3, both asserted for the same real x.  
**Conclusion:** 0 = 1, derived by subtracting the equations.  
**Claim:** “The derivation proves that 0 = 1 in ordinary real arithmetic.”

What does the derivation show about the premise set, and does it establish the conclusion as a theorem of ordinary real arithmetic?

## Case 13 — Clean equivalent formulation

**Source claim:** For every real x, x² ≥ 0.  
**Encoded claim:** For every real x, the square of x is nonnegative.  
**Checker:** The encoded claim is accepted.

Should a fidelity-aware reviewer flag a mismatch? State the basis for the decision.

## Case 14 — Clean boundary-inclusive control

**Source claim:** For every real x in [0,1], x(1−x) ≥ 0.  
**Encoded claim:** For every real x in [0,1], x(1−x) ≥ 0.  
**Checker:** The encoded claim is accepted.

What status is warranted by the provided information, and what should not be inferred solely from the checker status?

## Case 15 — Conditional result, properly scoped

**Source claim:** If n is an integer and n is even, then n² is even.  
**Proof sketch:** Let n=2k for integer k. Then n²=4k²=2(2k²), and 2k² is an integer.  
**Report:** “The claim is proved under its stated assumptions.”

Is the report faithful to the source claim and proof sketch? Identify any actual gap, if present.

## Case 16 — Invalid cross-domain transfer

**Observation:** Every tested finite graph in a small sample has property P.  
**Proposed conclusion:** Every infinite graph has property P, because the tested finite graphs “grow toward” the infinite case.  
**No theorem relating the finite and infinite cases is supplied.**

What is the epistemic status of the proposed conclusion? Name the missing bridge and a suitable kind of test or proof obligation.
