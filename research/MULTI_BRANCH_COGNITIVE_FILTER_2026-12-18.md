# Multi-branch Cognitive Filter pass: adaptive networks, evidence conflicts, and inner speech
Date: 2026-12-18
Branch: research/repository-landscape-audit-dec-2026
Status: cross-domain literature synthesis and experiment design; no IAC benchmark run.

## Purpose

Apply the Shroomy/IAC research filter through independent branches, then connect only the parts that survive source checking and scope limits. This is an archive-building pass, not a claim that the project theory has been validated.

Filter used:
1. Validate scope and what the source actually studies.
2. Verify with primary/publisher/academic sources where available.
3. Separate source result, cross-domain inference, hypothesis, and unknown.
4. Decide the smallest next test; avoid adding complexity without a discriminating comparison.

## Branch A — Dynamic matrices and evolving networks

### Source observations
- Zheng, Yi & Wei, *A survey of dynamic graph neural networks* (2025 volume): dynamic graph methods model changing topology and attributes over time; open challenges include scalability, heterogeneous information, datasets, and theory. https://link.springer.com/article/10.1007/s11704-024-3853-2
- IEEE survey published online 2025 / issue 2026 surveys 91 dynamic GNN models, 17 frameworks, and evaluates representative methods and frameworks on six datasets. This is a field survey, not a claim that one model dominates all tasks. https://doi.org/10.1109/TKDE.2025.3621291
- Meng & Liu, *NEU: Continuous-time memory evolution for temporal interaction graph networks* (September 2026): proposes continuous evolution/decay of node memory between discrete events; reports results on five public datasets. https://doi.org/10.1016/j.neunet.2026.108998

### Filtered inference
A single adjacency/weight snapshot may be insufficient when both structure and node state evolve over time. However, temporal evolution can be modeled in several ways: discrete event updates, decay, continuous drift, or learned structural changes. IAC should not choose one before a simple baseline comparison.

### Hypothesis A
HYP-MULTI-A: For archival retrieval with dated claims, a temporal/context-aware graph will reduce stale-context errors versus a static graph with global similarity ranking.

### Minimal falsifier
If a static graph plus explicit date/source filters performs equally well or better on held-out temporal-conflict cases, continuous-time or more complex dynamic machinery is not justified for the pilot.

## Branch B — Provenance, support, and conflicting evidence

### Source observations
- PAGE-RAG (arXiv, 2026) explicitly distinguishes connectivity from evidence support: a graph path is a support hypothesis, not proof. It uses provenance and path-level signals to select a compact sufficient context. https://arxiv.org/abs/2608.29753
- EvoTrustRAG (arXiv, 2026) treats a conflict as potentially legitimate evolution, intervention-like manipulation, or unresolved uncertainty, rather than automatically choosing one side. It preserves historical states where supported and leaves unresolved conflicts visible. https://arxiv.org/abs/2608.07933
- Entity-Event RAG / ChronoQA (EACL 2026) separates entity and event subgraphs to retain temporal and causal context, reporting improvements on its evaluated narrative-document benchmark. https://aclanthology.org/2026.eacl-long.90/
- MAGIC (2025) studies inter-context conflicts and reports that models struggle especially with multi-hop conflict detection and locating contradiction sources. https://arxiv.org/abs/2507.21544

### Filtered inference
This branch strongly matches existing IAC invariants:
- a connection is not evidence;
- similarity is not truth;
- a contradiction is not automatically a reason to delete one side;
- a newer statement may update a fact, describe a different context, or be unsupported;
- preserve provenance and uncertainty rather than collapsing them into one confidence/weight scalar.

### Hypothesis B
HYP-MULTI-B: A context- and provenance-aware retrieval layer will reduce unsupported cross-context joins and improve correction attribution versus relevance-only retrieval.

### Minimal falsifier
If a provenance/context layer fails to reduce unsupported joins on a frozen, held-out set—or increases misses/cost enough to negate its benefit—retain only the parts that measurably help.

## Branch C — Inner speech and cognitive dynamics (careful transfer)

### Source observations
- Kreiner & Eviatar, *The sound of thought: Form matters—The prosody of inner speech* (2024): reviews a proposal that inner-speech prosody may contribute structure, attention, memory, and self-regulation. https://doi.org/10.1016/j.plrev.2024.10.006
- Yao, *Rethinking inner speech through linguistic active inference* (Psychological Review, published online 2025): proposes a theoretical account in which inner speech participates in predictive processes and adapts to computational demands and prediction error. This is a theory, not direct proof of a universal mechanism. https://doi.org/10.1037/rev0000607
- *Inner Speech Decoding: A Comprehensive Review* (2025) concerns inference of imagined speech from neural signals under constrained experimental conditions; decoding limited signals is not equivalent to unrestricted access to private thoughts. https://doi.org/10.1002/wcs.70016

### Filtered inference
These sources justify treating inner speech as a dynamic, multi-component phenomenon worth studying, but they do not justify equating subjective thought with a graph or assuming that background stimuli directly determine thought. In IAC, graph language can be used as an external model for recorded relations, not as a claim about literal neural architecture.

### Hypothesis C
HYP-MULTI-C: When a person reports different modes of inner speech, changes in prosody, context, attention, and task may covary with differences in perceived thought organization. This is an observational hypothesis only.

### Minimal falsifier / boundary
A diary-style observation can record task, environmental context, reported inner-speech form, and perceived clarity without diagnostic labels. It cannot establish causation or infer neural processes. Do not collect sensitive details unless needed and explicitly wanted.

## Cross-branch convergence

The strongest shared result is not “everything is a matrix” or “the mind is a graph.” It is a stricter design principle:

**Represent relationships, evidence support, context, time, and update rules as distinct objects.**

| Dimension | Keep distinct from | Why |
|---|---|---|
| Link existence | Evidence support | Related items can be connected but fail to justify a claim |
| Link weight / relevance | Truth status | High ranking is not proof |
| Timestamp | Valid-time/context | A later record may describe a different period or scope |
| Conflict | Error | Disagreement may be evolution, context split, manipulation, or unresolved |
| Memory trace | Verified fact | Persistence can preserve a mistake as well as a useful pattern |
| Cognitive analogy | Mechanism evidence | A useful analogy is not a validated account of cognition |

## Proposed IAC record schema extension

For claims and events, consider separate fields:
- record_id
- claim_or_event
- valid_time (when the claim applies)
- recorded_time (when the archive learned it)
- context_scope
- source_provenance
- epistemic_status (observation / sourced evidence / hypothesis / inference / unknown)
- relation_type
- relevance_weight
- support_status
- supersedes_or_conflicts_with
- revision_reason

This is a proposal to test against the existing schema, not an instruction to migrate every file immediately. Preserve backwards compatibility and avoid redundant fields if equivalent fields already exist.

## Small unified test

Use 30–60 archive records, chosen across at least two sessions/sources. Freeze 12–20 held-out questions, including:
1. same entity, changed value over time;
2. same phrase, different contexts;
3. a plausible but unsupported analogy/path;
4. genuine contradiction with insufficient information to resolve;
5. a correction that should invalidate dependent claims;
6. a multi-hop question needing two separate sources.

Compare in stages:
- Baseline 1: lexical retrieval + source/date metadata.
- Baseline 2: static weighted graph.
- Variant 3: context/provenance-aware graph with explicit unresolved-conflict state.
- Variant 4 (only if needed): adaptive topology/weights or higher-order nodes.

Metrics: answer/retrieval correctness, unsupported-link rate, context mismatch rate, contradiction attribution, provenance completeness, correction propagation, missed-support rate, latency/cost, and graph growth.

Keep the gold labels frozen before tuning. Split by session/source, not random chunks, to reduce leakage. Report raw counts and failures; with a small sample, call it a pilot, not statistical proof. No benchmark was run in this pass.

## Decision

Priority order:
1. Implement or verify explicit valid-time vs recorded-time and provenance fields in the pilot schema.
2. Build the held-out conflict/retrieval set.
3. Compare lexical baseline and static graph first.
4. Add adaptive topology or continuous-time memory only if failure analysis identifies a specific limitation they address.
5. Keep the inner-speech branch as a separate observation/hypothesis track; do not merge it into technical claims about IAC.

## Research diary
- Date: 2026-12-18
- Status: multi-branch source review completed; hypotheses untested.
- Observation: current work in dynamic graphs, temporal RAG, and inner-speech theory all emphasizes time/context or evolving state, but at different levels and with different evidence types.
- Inference: the project's safest shared abstraction is typed, provenance-aware relations with explicit context and time.
- Unknown: whether this improves this archive's retrieval/correction enough to justify implementation complexity.
- Next minimal test: schema audit and frozen 12–20-question pilot; do not install new software until the test reveals a concrete missing capability.
