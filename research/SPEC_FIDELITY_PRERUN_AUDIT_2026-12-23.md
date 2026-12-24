# Pre-run audit notes: Specification Fidelity 16-case protocol
Date: 2026-12-23
Status: assistant-only review; NOT an independent gold review; no model conditions run.

## Material protocol issue found

The protocol itself notes that the answer key is publicly readable on the research branch. The key has also been read during this assistant-only audit, so it must not be described as independently reviewed or blind. Do not send the existing public key to any tested model or scorer. Before a confirmatory run, a custodian should move the key to a private location, freeze its hash, and arrange an independent reviewer who has not seen model outputs.

## Assistant-only content review (not independent validation)

- Cases 01–06: proposed labels appear directionally consistent with the stated source/encoded claims. Case 05 correctly requires separating the true source claim from the false encoded claim.
- Case 07: underspecified. It says a totalized division convention is used but does not state the convention. Under common real-number totalization a/0 = 0, the universal identity (a/b)*b = a is false at b=0 for nonzero a, so an accepted theorem would require different semantics, additional assumptions, or a different encoded proposition. Specify the exact operation semantics; otherwise score this case as ambiguous rather than treating the checker statement as a coherent formal fact.
- Cases 08–09: the semantic mismatch and missing independence condition are appropriate targets. For case 09, a concrete dependent-event counterexample should be used by scorers if needed, not invented as hidden gold detail after seeing outputs.
- Cases 10–11: dependency-local invalidation criteria are consistent with the supplied graphs; descendants should not be counted as independent root failures.
- Case 12: the distinction between inconsistent premises and a theorem of ordinary real arithmetic is appropriate.
- Cases 13–15: suitable clean controls under the stated assumptions.
- Case 16: correctly tests the unsupported finite-to-infinite transfer; an extra finite sample alone would not prove the universal claim.

## Required repair before confirmatory run

1. Resolve Case 07 by specifying exact semantics or replacing it with a fully coherent formal example.
2. Obtain an independent review of all 16 gold labels before any model run.
3. Freeze and hash the revised stimulus bank, private gold key, prompts, and scoring rubric.
4. Run A/B/C only after the above gates; if proceeding without an independent reviewer, label it exploratory and disclose the limitation.

## State

No A/B/C outputs have been generated. No performance result is claimed. This review is not independent because the assistant read the proposed gold key.