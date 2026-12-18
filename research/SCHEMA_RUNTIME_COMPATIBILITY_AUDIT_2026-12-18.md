# Proposed Schema ↔ Runtime Graph Compatibility Audit — 2026-12-18

**Status:** source-grounded structural comparison; no code changes or runtime tests in this note.  
**Branch:** `research/repository-landscape-audit-dec-2026`  
**Sources:** `research/SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md`, `memory/evidence_graph.py`, `memory/store.py`, and `research/GRAPH_SCHEMA_PILOT_2026-12-18.md`.

## Main finding

The repository has two different layers that should not be collapsed:

1. **Research schema** — a richer proposed archive model for thoughts, concepts, hypotheses, sources, evidence, time, context, revisions, and candidate relations.
2. **Runtime prototype** — a small provenance-aware graph with a narrower record model, typed edges, dependency traversal, and append-only JSONL persistence with a hash chain.

The runtime prototype is not a full implementation of the proposed schema. That is not automatically a defect: the schema is explicitly proposed. The practical risk is failing to label which parts are implemented, partially mapped, or absent.

## Field compatibility matrix

| Proposed schema concept | Runtime representation observed | Assessment | Minimal decision |
|---|---|---|---|
| stable `id` | `MemoryRecord.record_id` | direct mapping | document ID generation/stability rules outside the dataclass |
| record `type` | `record_type`, restricted by `RECORD_TYPES` | partial; runtime types are `event/claim/source/verification/decision/procedure`, schema types are broader | define explicit type mapping; don't silently discard types |
| epistemic `status` | `status`, restricted to `VERIFIED/SUPPORTED/DISPUTED/UNVERIFIED/STALE/SUPERSEDED` | vocabulary mismatch; status semantics may not map one-to-one | create a mapping table with lossy mappings forbidden or explicit |
| `title` and `summary` | `content` | compressed into one field | decide whether title/summary need separate persisted fields |
| `source_ref` | `source_uri` | partial; one URI does not necessarily encode branch, blob SHA, source span, copy lineage, or method/version | use a structured provenance object or canonical URI + immutable revision fields |
| `recorded_time` | `observed_at` | ambiguous semantics; field name does not guarantee capture time vs event time | separate capture time from event/valid time |
| `valid_time` | no dedicated field in `MemoryRecord` | not represented in inspected dataclass | add only if required by a concrete use case; otherwise mark unavailable explicitly |
| `context_scope` | no dedicated field in `MemoryRecord` | not represented in inspected dataclass | add scoped context or a typed metadata payload |
| `scope_and_limits` | no dedicated field | not represented | keep in durable claim payload/metadata if used for decision-making |
| `confidence_basis` | no dedicated field | not represented | prefer rationale/provenance over an unsupported scalar confidence |
| `revision_reason`, `revises_or_conflicts_with` | `supersedes` relation exists; no reason field in the record/edge dataclass | partial | preserve revision rationale and exact target record |
| `conflict_status` | status `DISPUTED` plus `contradicts` relation | partial; conflict context and resolution are not first-class fields | do not equate “disputed” with a resolved contradiction |
| typed edge `from/type/to` | `source_id/relation/target_id` | direct structural mapping | define relation direction per relation type |
| edge `source_ref` and `rationale` | `MemoryEdge` contains only endpoints and relation | not represented on edge | add provenance/rationale before accepting high-impact relations |
| candidate relation queue | no candidate-edge type/store in inspected module | not represented in inspected runtime | keep a separate queue first; don't make candidate links active graph edges |
| `not_examined` vs `reviewed_no_relation` | no relation-review state in inspected module | not represented | represent review state outside the evidence graph or add a dedicated candidate/review model |
| `zero_state` | runtime supports `absent/compensated/conflicting/transition/no_op` | implemented subset; not the same as epistemic status | preserve as a separate field; do not map it to “unknown” or “false” |
| append-only history | `JsonlMemoryStore` writes sequenced hash-chained events | implemented for persisted mutations, subject to its documented threat model | hash-chain validity means log integrity relative to a trusted head, not truth or completeness |

## Relation taxonomy from legacy theory: candidate bridge

The older `axis_of_transition/sections/06_природа_связей.html` describes:
- functional and emotional channels of human connection;
- group structure/roles/hierarchy, communication/feedback, immune protection, and resource exchange/metabolism;
- role substitution when a group member exits;
- the claim that relations emerge around a system's functional needs.

These are **legacy conceptual assertions**, not verified scientific laws. They are not yet a typed relation taxonomy in the current graph schema. The useful next step is not to import the statements as facts, but to translate them into candidate relation types and testable claims, for example:

- `functional_role_of` — person/component serves a role in a specified system/context;
- `communicates_with` — an information/feedback channel exists;
- `exchanges_resource_with` — a defined resource flow exists;
- `emotionally_attuned_to` — only if the construct is operationally defined;
- `role_substitutes_for` — a replacement relation with temporal validity;
- `analogy_to` — for the skeleton/nervous-system/immune/metabolism mapping, which must not imply biological equivalence.

For each type, require a scope, observable criterion, provenance, counterexample condition, and explicit status. Do not mix descriptive relations, causal claims, and metaphors in a single untyped “connection”.

## Proposed minimal compatibility contract

Before adding dependencies or migrating data:

1. Publish one machine-readable mapping table from schema type/status/edge vocabulary to runtime vocabulary.
2. Mark each mapping `exact`, `lossy`, `unsupported`, or `not_applicable`.
3. Add tests for rejection of unknown mappings and preservation of source identity/context during conversion.
4. Keep candidate relations outside the active evidence graph until reviewed with source locators and rationale.
5. Keep log-integrity tests separate from semantic-relation tests.
6. Use branch + path + blob SHA as identity for repository artifacts; path alone is insufficient across branches.
7. Do not update statuses automatically just because a connected node changed. Instead mark dependents `needs_review` and require an explicit re-evaluation event.

## Falsifiable pilot

Given 10 source-grounded records spanning the proposed schema and runtime prototype:

- map each field both directions;
- count fields preserved exactly, preserved lossily, and dropped;
- include two conflicting sources, one superseded claim, one analogy, one unreviewed candidate link, and one unknown valid-time case;
- verify round-trip conversion does not silently convert `unknown` to false, `candidate` to accepted, or `DISPUTED` to resolved;
- record raw fixtures and test output.

**Prediction:** without an explicit mapping contract, at least one schema concept will be ambiguous or lost during conversion. This is a hypothesis, not a measured result.

**Stop rule:** if the mapping table and ten-case fixture expose no decision-relevant gap, do not expand the schema further until a real archive task demonstrates need.
