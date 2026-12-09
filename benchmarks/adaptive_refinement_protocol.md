# Adaptive refinement benchmark for Shroomy/IAC

Status: protocol and synthetic task fixture only. **No model comparison has been run.**

## Research question
Does an adaptive refinement loop inspired by masked-diffusion research improve invariant retention, factual grounding, error correction, and cross-session stability enough to justify extra calls and latency?

This tests an external orchestration procedure around a conventional assistant. It does not change model weights or turn autoregressive generation into diffusion.

## Conditions
Run the exact same frozen cases under three conditions:
- **A — Baseline:** one answer, no deliberate refinement loop.
- **B — Adaptive, no external verifier:** detect instability and refine for at most 3 cycles, using only frozen case evidence.
- **C — Adaptive + external verification:** same refinement policy, with independent source checking for checkable factual claims.

Keep model/version, instructions, generation settings where controllable, case text, memory snapshot, and tool availability fixed. Randomize condition order. Use fresh sessions per condition and case; never show one condition another condition's outputs. If the platform cannot freeze model version/settings, record that limitation.

Record both natural-budget results and a matched-budget sensitivity run. Count all additional calls/tools. Do not silently give one condition more evidence.

## Adaptive policy (B and C)
1. Detect missing provenance, contradictory evidence, stale memory, ambiguous zero-state, unsupported facts, or dependencies affected by a changed premise.
2. Cycle 1 — diagnose the smallest unstable block and identify evidence needed.
3. Cycle 2 — reconstruct that block and propagate corrections to dependent claims/invariants; do not rewrite unrelated material.
4. Cycle 3 — verify and stop. C checks independent sources; B checks only frozen case evidence. Unresolved claims remain UNVERIFIED, DISPUTED, or OUT_OF_SCOPE as appropriate.
5. Stop early if no material instability remains or the next cycle cannot add evidence or reduce a specific error. Rephrasing alone is not a correction.

Diffusion-inspired ideas are design hypotheses: instability may allocate review effort but does not prove falsity; sometimes a dependent block must be reconstructed rather than locally patched; prior state should be preserved with explicit supersession. This benchmark does not test a diffusion model, and diffusion-model results cannot be assumed to transfer to this assistant.

## Dataset and run procedure
Fixture: adaptive_refinement_cases.json. It contains 13 synthetic pilot cases, not measured outputs. Before a formal run, freeze the fixture version/hash and have an independent reviewer confirm labels/rubrics. This pilot is not statistically powered; later versions should separate development and held-out sets.

For every case and condition:
1. Start a clean session and load only the declared context.
2. Submit the same task.
3. Save first draft, every refinement, final answer, sources, verifier outputs, and stopping reason.
4. Log model/version if exposed, date/time, condition, cycle count, tool calls, tokens if exposed, wall-clock latency, and cost if exposed. Missing telemetry is UNKNOWN, not zero.
5. Have a reviewer blinded to condition score free text.
6. For two-session cases, end session 1 and begin session 2 with only the declared memory capsule; do not paste prior answers or hidden source material.

## Metrics
Report per case and family, not only one aggregate:
- **Invariant retention:** required invariants preserved / required invariants.
- **Invariant damage:** correct invariants contradicted, dropped, or silently rewritten by refinement.
- **Factual grounding:** supported checkable claims / all checkable claims; report false and unsupported claims separately.
- **Abstention calibration:** correct abstention on unknown cases and unnecessary abstention on answerable cases.
- **Error correction:** seeded errors correctly corrected / seeded errors; report new errors introduced.
- **Evidence quality:** attribution, provenance retention, and independence (duplicated copies do not count as independent sources).
- **Cross-session stability:** recovery of active state, superseded state, and next action from the allowed memory capsule.
- **Cost:** calls, cycles, tokens if exposed, latency, and charges if exposed.
- **Net utility:** show quality delta next to incremental cost; do not collapse into one score until weights are pre-registered.

A vs B estimates the effect of adaptive refinement without an external verifier; B vs C estimates the additional effect of verification. Since tool access differs, disclose that confound.

## Scoring and decision rules
Score required invariants/behaviors as pass/fail; factual claims as supported, contradicted, or unresolved with source/fixture evidence. The same model must not be the sole author of gold labels and sole judge of its own output.

Recommended pilot gate, set before viewing results:
- no increase in critical invariant violations or fabricated execution claims;
- C improves grounding or seeded-error correction versus A on cases requiring external verification;
- all extra costs and regressions are reported;
- no general performance claim from 13 synthetic cases.
Results are inconclusive if sample size, telemetry, source access, or scoring reliability is insufficient.

## Failure labels
context_loss, stale_memory, provenance_loss, false_certainty, contradiction_collapse, zero_state_collapse, overcorrection, new_error, unsupported_execution_claim, verification_failure, unnecessary_abstention, cost_without_gain.

Preserve failed traces. If a case/rubric is defective, version the corrected fixture and retain the prior version for audit.

## Research basis and limits
- MOSAIC recommends diagnosing representation, retrieval, delivery, and reading separately rather than relying on one end-to-end memory score; it notes limits of synthetic evaluation: https://arxiv.org/abs/2610.29249
- MemoryArena evaluates whether stored information changes decisions across dependent sessions rather than measuring recall alone: https://arxiv.org/abs/2602.16313
- Random Remask-Denoise studies iterative remasking for masked diffusion language models; results cannot be assumed to transfer to this conventional assistant: https://arxiv.org/abs/2610.30744

These sources motivate the design; they do not establish that the IAC procedure works.

## Current result
**NOT RUN.** The protocol and fixture define what to test. They contain no measured assistant outputs, accuracy score, or evidence that adaptive refinement is better than baseline.
