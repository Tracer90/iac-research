# Bidirectional Verification Invariant — 2026-12-17

## Invariant

A claim, metric, test result, or implementation status is not adequately verified by checking only the forward derivation or by repeating the same reasoning. Where feasible, verify both:

- **Forward trace:** requirement/specification → method/code → inputs → execution → output → conclusion.
- **Backward trace:** conclusion/output → raw logs and artifacts → execution/configuration → exact source revision and inputs → original requirement and intended meaning.

The two traces should meet at the same identified artifacts and assumptions. A mismatch is a finding, not something to silently reconcile.

## Why this matters

A chain of documents can reproduce an earlier mistake consistently. A result can be internally calculated correctly but answer the wrong question, use the wrong dataset, rely on caller-controlled trust, or be described as executed when it was only proposed. Forward and backward tracing target different failure modes.

## Minimal protocol

1. **Freeze the claim.** State exactly what is being asserted and what evidence would falsify it.
2. **Trace forward.** Identify the requirement, implementation, input, command, environment, output, and interpretation.
3. **Trace backward independently.** Start from the claimed result. Find the raw output, establish how it was produced, identify exact source/data versions, then compare them with the original requirement.
4. **Probe alternatives.** Ask what else could produce the same result; check for leakage, circular validation, copied evidence, stale versions, selection bias, missing cases, and untrusted self-attestation where relevant.
5. **Compare traces.** Record each missing link or mismatch explicitly. Do not infer missing provenance from a filename, README, later report, or matching narrative.
6. **Bound the decision.** Mark as verified only the specific claim supported by the evidence. Otherwise use `partial`, `unverified`, `diverged`, `blocked`, or `not implemented`.
7. **Preserve the baseline.** Keep original artifacts immutable; store reruns, corrections, and diffs as separate records.

## Run-manifest minimum

- claim/result ID and exact claim
- epistemic status and falsification criterion
- source repository, branch, commit and relevant file hashes
- original requirement/specification revision
- dataset/fixture hash, split and seed/configuration
- exact command, working directory, runtime/dependency versions
- execution timestamp, exit status, raw stdout/stderr
- output hash and comparison method/tolerance
- forward-trace findings, backward-trace findings, unresolved gaps
- whether the evidence is contemporaneous, archived, reproduced, or merely documented

## Independence warning

A reverse pass is not independent if it uses the same derived summary, same assumptions, or same copied source as the forward pass. Prefer raw artifacts and independently reconstructable calculations. For high-impact claims, use a second implementation, held-out data, external source, or adversarial counterexample when feasible.

## Application to current archive recovery

- The NOESIS historical metrics snapshots remain unverified in provenance; their differences cannot be resolved by selecting the newer or larger file.
- The archived Shroomy/IAC synthetic benchmarks are `archived-unrerun` until the exact source/results pairing is reproduced.
- The relation-filter case pack is a proposed benchmark, not evidence of real-LLM performance.
- The historical Cognitive Filter audit and later fix report do not prove the current branch has the fixes; check the current source revision and rerun targeted tests before asserting current status.
- Synthetic routing outputs do not establish actual model-routing performance.

## Status vocabulary

- `documented`: stated in a document; execution not established.
- `archived-unrerun`: preserved output/source exists, but not rerun here.
- `reproduced`: rerun under recorded conditions matches within a stated criterion.
- `diverged`: rerun differs; preserve both outputs and investigate.
- `partial`: some links in the trace are supported, others missing.
- `unverified`: evidence insufficient for the claim.
- `blocked`: verification cannot proceed because a named dependency is unavailable.
- `not-implemented`: only a proposal/specification is found; no implementation evidence established.

## Stop rule

Do not repeat checks without new evidence, a new hypothesis, a changed source revision, or a specific unresolved discrepancy. One documented forward/backward pass is the default; escalate only when the discrepancy or risk warrants it.

## Scope

This is a research invariant and protocol. Adding this document does not mean the protocol has been implemented in code or that any historical experiment has been rerun.
