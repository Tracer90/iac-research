# ABC Conjecture: proof-status audit and IAC research bridge
Date: 2026-12-23
Status: literature/code audit; no independent mathematical re-proof performed.

## Executive summary

OpenAI's 2026-12-11 preprint, *The abc conjecture*, claims an effective proof of the classical abc conjecture and related results. The accompanying OpenAI Lean repository reports formalizations covering the classical statement, an explicit bound, higher-dimensional variants, and number-field versions.

Andrew Sutherland (MIT) independently reports that the checked Lean solution modules build and pass kernel replay. He explicitly distinguishes checking the formalized statements from checking whether those statements fully match the papers' claims. Therefore the strongest responsible status for this audit is:

- **Observed:** a public preprint and Lean implementation claim a proof.
- **Externally checked:** the cited Lean modules passed the reported technical checks on the stated revision.
- **Not established by this audit:** a full independent mathematical review of every paper-to-code correspondence, every theorem dependency, and the complete human-readable argument.
- **Not claimed:** that Shroomy/IAC has contributed to or independently verified the proof.

## Primary sources

1. OpenAI, *The abc conjecture*, dated 2026-12-11: https://github.com/openai/math/tree/main/preprints/The-abc-conjecture-December-11-2026
2. OpenAI Lean scope document: https://github.com/openai/math/blob/main/lean/docs/383.md
3. Andrew Sutherland (MIT), *The abc conjecture: verification status*, updated 2026-12-15: https://math.mit.edu/~drew/abc/
4. Classical context: Encyclopedia of Mathematics, https://encyclopediaofmath.org/wiki/ABC_conjecture
5. Scholze–Stix, *Why abc is still a conjecture* (2018), historical caution about the Mochizuki proof controversy: https://www.math.uni-bonn.de/people/scholze/WhyABCisStillaConjecture.pdf

## Mathematical statement

For pairwise coprime positive integers a,b,c with a+b=c, define rad(n) as the product of the distinct prime divisors of n. The abc conjecture says that for every epsilon > 0 there is a constant K_epsilon such that c <= K_epsilon * rad(abc)^(1+epsilon).

Intuition: additive structure (a+b=c) constrains the multiplicative structure (the distinct prime divisors of abc) strongly enough that c cannot be arbitrarily large relative to rad(abc)^(1+epsilon).

## What the sources support

- The OpenAI preprint states an explicit threshold involving a very large tower-type bound and derives an effective inequality.
- The preprint also describes a separate argument bounding the number of dyadic height intervals containing exceptional triples; the paper says this count alone does not exclude an exceptional triple at an arbitrarily distant height, so the effective inequality is used to obtain the explicit bound.
- The Lean scope document says the formalization covers the classical abc statement and versions over number fields, as well as related higher-dimensional claims.
- The MIT verification page reports successful builds and kernel replay for 1,189 modules at the specified revision, with no failures in the listed replay checks. It says all checked theorem declarations depend only on propext, Classical.choice, and Quot.sound.
- The same MIT page warns that formal proof checking verifies the statements in the challenge files; whether those statements say exactly what the papers claim is a separate question.

## IAC application: specification fidelity is the critical bridge

This case directly instantiates the project's existing distinction:

1. **Paper claim:** what the manuscript says is proved.
2. **Formal specification:** exact Lean proposition, definitions, assumptions, and quantifiers.
3. **Proof artifact:** the theorem term accepted by Lean's kernel.
4. **Correspondence argument:** why the formal proposition and definitions faithfully encode the paper's intended theorem.
5. **Community status:** independent expert review, reproducibility, and eventual mathematical acceptance.

These layers must not be collapsed. A kernel-checked proof is strong evidence for the encoded proposition, not a substitute for checking that the encoding captures the intended claim.

## Candidate IAC hypothesis (not a result)

**H-ABC-01:** A provenance-preserving specification-fidelity audit that compares manuscript claims, formal declarations, assumptions, definitions, and dependency paths can detect material paper-to-code mismatches that are not detected by proof-kernel replay alone.

### Falsifiable prediction

On a blinded set of theorem packages with independently reviewed paper/formalization pairs, the audit will identify at least one seeded or naturally occurring material mismatch that kernel replay alone cannot detect, while keeping false alarms below a pre-registered threshold.

### Minimal experiment

- Select a small set of public formalized theorems with readable papers and machine-checkable proofs.
- Have an independent reviewer define the intended claim and material assumptions before testing.
- Compare three conditions: A) kernel/build status only; B) a specification-fidelity checklist; C) B plus a fresh-session independent verifier.
- Blind condition labels and score missed mismatches, false alarms, dependency invalidation, abstentions, and review cost.
- Include negative controls where paper and formal statement are intentionally aligned.
- Do not use the ABC case itself as both the motivating example and the sole test case; avoid tuning to it.

## Connection to the existing A/B/C experiment

The current 16-case Specification Fidelity protocol should remain its own experiment. This ABC audit is a motivating real-world case and a source of candidate test patterns, not a replacement for the frozen 16 cases. Do not mix its qualitative literature findings with benchmark scores.

## Hypothesis diary

- Date: 2026-12-23
- ID: H-ABC-01
- Status: hypothesis / literature-derived research proposal; untested
- Rationale: MIT's verification page explicitly separates successful formal proof checks from paper-to-statement correspondence.
- Prediction: layered provenance/specification audit can catch correspondence errors invisible to kernel replay, with measurable false-alarm costs.
- Next test: independently annotate a small set of theorem/paper pairs, freeze criteria, then run blinded A/B/C comparison.
- Results: none yet. No independent review or experiment is claimed.