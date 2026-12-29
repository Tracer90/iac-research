# Shroomy/IAC Continuity Cues — Signal Logistics and Verification

**Updated:** 2026-12-25  
**Status:** working navigation note, not a theory claim or experiment result.

## Purpose

Recover the active research thread quickly across chats. This file is a set of compact triggers that point to the current state and next valid action. It does not replace source notes, code, or result ledgers.

## Primary trigger phrases

- **"synchronization"** → treat as iterative discrepancy correction between model and reality, not perfect agreement or proof of understanding.
- **"signal logistics"** → preserve source/provenance; decompose; route; reassemble; verify reconstruction fidelity. Routing/evaluation are separate operations.
- **"oracle / prediction"** → log predictions before outcomes; retain alternatives and abstention; compare with independent evidence; coherence is not truth.
- **"false alarm"** → count false acceptance, false rejection, abstention, misses, and review cost separately. Never optimize recall alone.
- **"rare signal"** → rarity is not invalidity. Do not discard unless there is independent evidence of invalidity; preserve unresolved signals.
- **"context shift"** → context is a fallible routing feature. Test misleading context and distribution shift; avoid routing confidence without a fallback.
- **"specification fidelity"** → compare output with the original task, including domain, assumptions, quantifiers, units, signs, boundaries, and intended scope.
- **"dependency cascade"** → when a premise changes, mark descendants stale/review-required; preserve unrelated claims; if dependencies are unknown, mark impact unknown rather than assume independence.
- **"blind A/B"** → freeze tasks, labels, prompts, versions, scoring, and resource limits before execution; keep evaluator blind where practical; never tune on held-out cases.
- **"continue / pick up project"** → first recover this note and linked evidence; inspect repository state; state what exists vs what is proposed; execute the smallest unfinished action.

## Current research state

### Signal logistics
- Implementation scaffold, unit tests, initial synthetic benchmark, and one bounded synthetic challenge are present on branch `research/signal-logistics-diffusion-2026-12-25`.
- Initial unit-test report: 5 tests passed in an isolated runtime; not GitHub Actions.
- Synthetic results are plumbing/failure-mode probes only. The generator encodes the intended properties; they do not establish real-world superiority or validate a cognitive theory.
- Main branch has not been merged from this draft PR.

### Verification thread
- `research/AI_MATHEMATICS_RELEASE_PRESSURE.md` distinguishes target fidelity, internal validity, dependency integrity, external correspondence, independent reproduction, and assimilation review.
- `research/FORMAL_VERIFICATION_FAILURE_MODES.md` describes task fidelity separately from internal validity.
- `research/INVARIANCE_DEPENDENCY_PROPAGATION_TEST_PROTOCOL.md` has 12 deterministic cases and is explicitly **not executed**.
- A 16-case blind A/B Specification Fidelity test was discussed as prepared, but its exact frozen case file/labels were not located during this continuation. Do not claim it exists or has run until verified. Reconstruct only from documented requirements and mark it as a new version if needed.

## Epistemic status rules

Use these labels in notes and outputs:
- **Observation:** directly seen in source, run output, or logged event.
- **Evidence:** externally sourced support with provenance and scope.
- **Hypothesis:** falsifiable explanation or proposed mechanism.
- **Tested:** a specified test was executed; include conditions and raw counts.
- **Verified:** only for the precise claim/scope whose obligations were met.
- **Unknown / unverified:** evidence is missing, conflicting, stale, or not independently checked.

Do not turn a successful unit test into a claim about real-task performance. Do not turn a synthetic benchmark into evidence of general superiority. Do not treat a fetched repository file as proof that its proposed experiment ran.

## Next action

Create/freeze an execution-ready blind paired A/B protocol for specification fidelity using 16 cases (or explicitly version a reconstruction), then run only if a real, reproducible baseline and enhanced-filter condition can be executed and outputs logged separately. Keep the answer key hidden from the system under test. If the current chat environment cannot isolate the key or run the actual Cognitive Filter, record the blocker instead of simulating a completed experiment.

## Minimal handoff prompt

"Resume Shroomy/IAC from the Continuity Cues note. First inspect the current branch and research artifacts. Separate existing evidence, hypotheses, and unrun protocols. Continue the smallest unfinished step: freeze a blind paired A/B Specification Fidelity pilot with independent labels, provenance, dependency tracking, and abstention. Do not tune on held-out cases, invent execution results, or expand synthetic tests. Report exact changes, commands, results, blockers, and next action."
