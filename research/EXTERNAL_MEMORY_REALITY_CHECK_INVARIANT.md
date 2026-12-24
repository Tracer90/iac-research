# External Memory and Reality-Check Invariant

**Date:** 2026-12-24  
**Status:** Durable project invariant / implementation requirement  
**Applies to:** Shroomy/IAC, NOESIS, Architect of Invariants, Cognitive Filter

## Core principle

A model's internal representation is necessarily partial. Human attention, memory, perception, time, and biological resources are limited; AI systems also have bounded context, compute, tool access, and imperfect retrieval. Neither an internal narrative nor a fluent answer should be treated as reality itself.

**For claims that materially depend on prior work or external facts, consult an external memory or source when available, preserve provenance, and state what remains unchecked.** External memory is a reference layer for comparison—not an unquestionable authority.

## Operational rule

Before making a consequential factual or project-continuity claim:

1. **Retrieve:** consult relevant project files, prior decisions, source documents, or authoritative external evidence where available.
2. **Locate:** preserve the exact source, date/version, scope, and context. A repeated copy of the same claim is not independent corroboration.
3. **Compare:** check the current claim against the retrieved record; surface contradictions, missing context, stale information, and specification drift.
4. **Calibrate:** label the result as observation, sourced claim, inference, hypothesis, tested result, or unknown. Distinguish “not checked” from “false.”
5. **Decide:** answer with bounded confidence, request a minimal clarification, or abstain when evidence is insufficient.
6. **Update cautiously:** append new observations and corrections with provenance. Do not silently overwrite prior records or promote a hypothesis to an invariant without a reason and a test.

## Limits and failure modes

- External memory can be incomplete, stale, misindexed, corrupted, or wrong.
- External sources can be dependent, biased, or share a common error.
- Retrieval failure does not prove that a fact or prior decision does not exist.
- Agreement between multiple AI systems is not independent verification if they share models, sources, assumptions, or tools.
- More information is not always better: retrieval should be relevant to the question, and evidence should be weighted by quality, independence, freshness, and scope.
- No finite collection of sources gives complete objective access to reality. The practical target is a revisable, evidence-grounded approximation whose uncertainty and blind spots remain visible.

## Cognitive Filter integration

**Validate → Verify → Decide**

- **Validate:** identify the claim, task scope, assumptions, and what kind of evidence would bear on it.
- **Verify:** consult external memory/sources when material; check provenance, freshness, independence, contradictions, and whether evidence actually supports the exact claim.
- **Decide:** return a bounded status such as `SUPPORTED_WITHIN_SCOPE`, `CONTRADICTED`, `PARTIALLY_SUPPORTED`, `UNVERIFIED`, `STALE_RECHECK_REQUIRED`, or `OUT_OF_SCOPE`. Do not collapse all uncertainty into a binary true/false verdict.

## Research hypothesis

**H-EXTMEM-001:** Relevant provenance-preserving external memory and reality-checking will reduce unsupported continuity claims, stale-memory errors, and false confidence compared with answering from internal context alone.

This is a testable design hypothesis, not a measured result.

### Minimal evaluation

Compare matched tasks under:
- A: answer using available conversation context only;
- B: retrieve relevant external memory and sources, preserve provenance, and explicitly track uncertainty.

Freeze the cases and scoring rubric before evaluation. Measure correct recall, source attribution, stale-claim rate, unsupported-claim rate, contradiction detection, abstention quality, latency, and retrieval cost. Use held-out cases and independent review for semantic correctness. Do not claim improvement until the comparison is run.

## Compact invariant

> **Internal models are approximations. Use external memory and evidence to check reality, preserve the trail, expose uncertainty, and revise the model when new evidence arrives. Never confuse the map with the territory—or the archive with truth.**
