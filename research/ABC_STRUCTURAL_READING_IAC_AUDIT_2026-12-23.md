# ABC Conjecture: structural reading and IAC audit targets
Date: 2026-12-23
Status: source-based analysis; not a new proof and not an independent mathematical validation.

## 1. What the manuscript claims

The OpenAI preprint dated 2026-12-11 claims the classical abc conjecture, an effective bound, and extensions to number fields. Its displayed effective inequality is

`c <= max(tow_6(10^15 N), rad(abc)^(1+epsilon))`, where `N = 1 + ceil(1/epsilon)` and `tow` is an iterated exponentiation tower.

This means the bound is explicit in principle but astronomically large. The manuscript also gives a separate proof strategy based on limiting the number of dyadic height intervals that can contain exceptional triples, combined with an effective truncated Vojta inequality to exclude arbitrarily distant exceptions. These are distinct proof components and should be tracked separately.

Source: https://github.com/openai/math/tree/main/preprints/The-abc-conjecture-December-11-2026

## 2. Structural interpretation (mathematics, not metaphor)

For coprime positive integers with `a+b=c`, `rad(abc)` records which primes occur, but discards their multiplicities. The inequality compares the size/height of the additive triple with this coarse multiplicative support. The central tension is therefore:

- additive relation: `a+b=c`;
- multiplicative support: the set of distinct prime divisors of `abc`;
- height/scale: the size of `c`;
- exceptional triple: one where `c` is unusually large compared with `rad(abc)^(1+epsilon)`.

The paper's matrix construction is not evidence that arbitrary matrix analogies solve abc. It is a specific proof device: from one triple, the paper constructs integer matrices, obtains a large common divisor relative to the size of another matrix, and uses prime-by-prime approximations modulo high prime powers. The exact lemmas and assumptions connecting those steps are the right objects for any formal dependency audit.

## 3. What the independent Lean checks establish

Andrew Sutherland's MIT page, last updated 2026-12-15, reports that the classical ABC, effective ABC, sharp higher ABC, and minimal four-term exception challenge checks all pass. It reports a sandboxed build of 1,189 modules, kernel replay of 1,189/1,189 modules, replay by lean4lean, and theorem axiom reports containing `propext`, `Classical.choice`, and `Quot.sound` for the 11 checked theorems.

Source: https://math.mit.edu/~drew/abc/

Scope limitation: these checks establish that Lean accepts proof terms for the exact challenge propositions and their formal definitions. The MIT page explicitly says whether the challenge statements match what the papers claim is a separate question.

One instructive engineering event: an earlier comparator run rejected the `MinimalFourTermException` challenge because an auxiliary instance had a different proof term between challenge and solution; the challenge file was changed, and all checks were rerun. The cited page says the ABC proofs themselves were unchanged and the classical/effective/higher ABC challenge exports remained byte-identical. This is a specification/comparator alignment issue, not evidence that the classical ABC proof failed.

## 4. IAC target: a claim-to-proof dependency graph

Represent each important paper claim as a node with provenance and a precise formal counterpart:

1. manuscript theorem and exact version;
2. formal statement and definitions;
3. hypotheses/side conditions and quantifier scopes;
4. supporting lemmas and dependency graph;
5. kernel-checked proof term and axiom/dependency report;
6. prose-to-formal correspondence evidence;
7. independent mathematical assessment and status.

An edge should mean a documented dependency, not merely a thematic similarity. If a node is revised, invalidate only descendants that depend on the changed definition or lemma; preserve unrelated verified claims. The graph should also record which checks are machine-verifiable and which require human semantic judgment.

## 5. Testable IAC hypotheses

**H-ABC-01 (specification fidelity):** A structured comparison of paper claims, formal statements, definitions, hypotheses, and dependency paths can detect material correspondence mismatches not detected by proof-kernel replay alone.

**H-ABC-02 (dependency-local correction):** Explicit dependency tracking reduces both missed invalidations and over-invalidation after a lemma or definition changes.

**H-ABC-03 (calibrated abstention):** A verifier that can return `unresolved` for a prose/formal correspondence question will have fewer unsupported acceptance errors than a binary pass/fail wrapper, without simply rejecting all claims.

All three are hypotheses, not findings.

## 6. Minimal evaluation design

- Use a small, diverse set of formalized mathematical results; do not train or tune on the ABC case alone.
- Have a mathematician/formalization expert independently define intended statements and material assumptions before any tested output is seen.
- Create controlled mismatch examples: changed quantifier, omitted assumption, altered domain, changed definition, stale dependency, and clean equivalent formulation.
- Compare A: kernel/build status only; B: explicit claim-to-specification checklist; C: B plus an independent fresh-session verifier.
- Blind the response labels; freeze raw outputs before revealing the key.
- Report false acceptance, false alarms, dependency precision/recall, abstention, review time, and whether the formal statement actually matches the manuscript.

## 7. Immediate protocol status

The corrected case bank and proposed key v1.1 are committed separately. Case 07 now cleanly contrasts ordinary real division (undefined at zero) with a custom totalized operator. However, the proposed key is still publicly readable and has been read by this assistant. Therefore a confirmatory blinded run is not currently possible on this branch. An exploratory assistant-only run could be done, but it would not count as independent, blind, or fresh-session verification.

Corrected stimuli: `SPEC_FIDELITY_CASES_16_v1.1.md`.
Proposed key: `SPEC_FIDELITY_GOLD_KEY_16_v1.1.md`.
Prior audit: `SPEC_FIDELITY_PRERUN_AUDIT_2026-12-23.md`.

## Research diary

- Date: 2026-12-23
- Hypotheses: H-ABC-01, H-ABC-02, H-ABC-03
- Status: proposed / untested
- Evidence: OpenAI preprint and MIT technical verification report; both cited above.
- Unknown: independent full mathematical review of every paper-to-formalization correspondence; actual IAC benchmark performance.
- Next minimal step: obtain independent review, keep gold key private, freeze hashes and run A/B/C on the frozen case bank.