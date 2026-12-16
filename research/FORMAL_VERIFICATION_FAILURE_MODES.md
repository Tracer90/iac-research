# Formal Verification Failure Modes for Shroomy/IAC
Date: 2026-12-16
Status: Research note; hypotheses and design proposals, not validated experimental results.

## Core distinction
A proof or computation can be valid relative to its formal specification while the specification fails to represent the original task. Therefore, correctness has at least two separate obligations:
1. **Internal validity:** the derivation follows from the encoded premises and rules.
2. **Task fidelity:** the encoded premises, domain, units, boundaries, and intended meaning match the source task.

Passing (1) does not imply (2).

## Proposed invariants
- **Specification fidelity:** retain source wording/provenance and explicitly record domain, assumptions, units, quantifiers, boundary conditions, and translation choices. Compare the formalized task against the source before accepting a result.
- **Dependency invalidation:** represent derived claims as a directed dependency graph. When a premise or lemma is disputed, changed, or invalidated, mark all descendants as stale / requiring re-verification. Do not silently retain their prior confidence.
- **Layered verification:** distinguish checks of local steps, whole-derivation consistency, specification fidelity, and independent reproduction. A successful check only supports the layer it actually covers.
- **Inspectable decomposition:** large artifacts should expose modular proof obligations, intermediate invariants, provenance, and reproducible checkpoints. Readability is useful for audit but is not itself proof.
- **Cross-domain transfer as hypothesis:** when a mathematical structure is transferred between domains, record the mapping, preserved properties, new assumptions, and failure conditions. Analogy alone is not evidence that the transfer is valid.
- **Independent verification:** seek checks that do not merely reuse the same implementation, assumptions, or foundational lemma. Multiple agents agreeing is not independent if they share the same failure source.

## Extend Validate → Verify → Decide
### Validate
Compare the formalized specification with the original request/data. Detect scope drift (e.g. natural numbers substituted for integers), omitted cases, changed signs, units, boundaries, and hidden assumptions.

### Verify
Check derivation steps and separately check the specification, dependencies, and provenance. Record exactly what was checked and by which independent method.

### Decide
Return a bounded status: verified within stated assumptions; partially verified; specification mismatch; contradiction found; stale due to dependency change; or unverified. Do not promote partial verification to a global guarantee.

## Minimal falsifiable tests
1. **Specification-drift test:** introduce a controlled mismatch between the source task and its encoded version (domain, sign, units, interval boundary). Measure detection rate, false alarms, and whether the system identifies the mismatch rather than merely recalculating the encoded task.
2. **Dependency-cascade test:** build a small claim graph, invalidate one root assumption, and verify that every descendant is marked stale while unrelated claims remain unchanged.
3. **Long-chain anomaly test:** inject one local error into chains of increasing length. Compare whole-chain review against checkpointed verification for detection rate, false alarms, runtime, and missed error type.
4. **Independence test:** compare two validators with shared assumptions/tooling against validators with materially different methods; document common-mode failures.

## Measurement protocol
Use a fixed seed and labelled cases where feasible. Report counts and denominators, precision/recall or detection rate, false-positive rate, latency/cost, and failure examples. Keep baseline and enhanced-filter conditions identical except for the mechanism being tested. Do not claim effectiveness from toy unit tests alone.

## Relation to existing IAC work
This extends the existing Cognitive Filter, provenance/uncertainty handling, mathematical radar, and safe computation reuse with an explicit specification-fidelity layer and graph-based invalidation. It should remain a small testable extension, not a new architectural subsystem.

## Source and epistemic status
Source supplied by the user: video “ИИ создал математику, которую люди не понимают… И она РАБОТАЕТ”, https://www.youtube.com/watch?v=fXI6a2T5JM0, with timestamps and claims summarized in the conversation.
The video-specific historical and technical claims have not been independently checked in this note. The architecture proposals are design hypotheses; the tests above are proposed, not run.
