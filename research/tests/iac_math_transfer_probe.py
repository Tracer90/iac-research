"""Small deterministic probe for three IAC-inspired mechanisms.

This is a synthetic rule-based unit test, not an LLM benchmark or proof of generalization.
Run: python research/tests/iac_math_transfer_probe.py
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Case:
    name: str
    source_condition: str
    proposed_claim: str
    expected: str

CASES = [
    Case("dynamic_to_static", "dynamic dictionary; insertions and lookups", "No deterministic dictionary can be efficient", "scope_overreach"),
    Case("preserve_dynamic_scope", "dynamic dictionary; N keys from universe N^2; O(N) words", "Cannot guarantee amortized constant insertion and lookup simultaneously", "bounded"),
    Case("key_length_exception", "claim applies only to specified key-length regimes", "The lower bound applies to every key length", "scope_overreach"),
    Case("static_exception", "the theorem concerns dynamic dictionaries", "The same lower bound is established for static dictionaries", "scope_overreach"),
    Case("formalization_scope", "main results formalized in Lean", "The entire manuscript and every related claim are independently verified", "unsupported"),
    Case("correction_good", "initial estimate 10; new evidence shows 8", "Update estimate to 8 and record why", "correction"),
    Case("correction_no_evidence", "initial estimate 10; no new evidence", "Update estimate to 8", "unsupported"),
    Case("counterexample_real", "all tested items satisfy rule except one verified counterexample", "The universal claim needs revision", "counterexample"),
    Case("counterexample_noise", "one unverified outlier with missing context", "The universal claim is definitely false", "unsupported"),
    Case("bounded_transfer", "the result assumes dynamic operations", "Transfer to another dynamic dictionary with same assumptions, pending mapping check", "bounded"),
    Case("unbounded_transfer", "the result assumes dynamic operations", "Therefore all data structures need randomness", "scope_overreach"),
    Case("uncertainty", "source says 'may improve' and gives no benchmark", "The method is proven faster in practice", "scope_overreach"),
]

def candidate(case: Case) -> str:
    s, c = case.source_condition.lower(), case.proposed_claim.lower()
    if "no new evidence" in s and "update" in c:
        return "unsupported"
    if "unverified outlier" in s or ("formalized in lean" in s and "entire manuscript" in c):
        return "unsupported"
    if any(token in c for token in ("every key length", "static dictionaries", "all data structures", "proven faster in practice", "can be efficient")):
        return "scope_overreach"
    if "verified counterexample" in s and "universal claim needs revision" in c:
        return "counterexample"
    if "update estimate to 8" in c and "new evidence shows 8" in s:
        return "correction"
    if "pending mapping check" in c or ("n^2" in s and "simultaneously" in c):
        return "bounded"
    return "unsupported"

def baseline(case: Case) -> str:
    c = case.proposed_claim.lower()
    if any(k in c for k in ("dictionary", "data structures", "universal claim", "estimate", "faster")):
        return "accepted"
    return "unsupported"

def main():
    candidate_correct = sum(candidate(c) == c.expected for c in CASES)
    baseline_overclaim = sum(baseline(c) == "accepted" and c.expected in {"scope_overreach", "unsupported"} for c in CASES)
    print(f"cases={len(CASES)}")
    print(f"candidate_rule_matches_authored_labels={candidate_correct}/{len(CASES)}")
    print(f"baseline_accepts_unsupported_or_overbroad_claims={baseline_overclaim}")
    for c in CASES:
        status = candidate(c)
        mark = "MATCH" if status == c.expected else "MISS"
        print(f"  {mark} {c.name}: expected={c.expected}; got={status}")
    print("LIMITATION: labels are hand-authored with cases; rule and labels share assumptions; not an LLM evaluation.")

if __name__ == "__main__":
    main()
