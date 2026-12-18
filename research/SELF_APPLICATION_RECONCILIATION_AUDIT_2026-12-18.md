# Self-application audit: repository data reconciliation — 2026-12-18

**Status:** source-grounded audit of selected current branch files. This is not a full repository, all-branches, chat, or OneDrive archive audit.
**Branch:** `research/repository-landscape-audit-dec-2026`
**Method:** Validate → Verify → Decide. Current file contents were fetched from the named branch; historical inventory/pilot records were compared against current blob identities and text.

## 1. Findings

### AUDIT-001 — Project map contains literal escape sequences
**Observed:** `research/PROJECT_MAP.md` contains four literal `\\n\\n` sequences in prose, so sections that were intended to be separated by blank lines are rendered as visible backslash-n text. The map also still says `Updated: 2026-12-17` despite 2026-12-18 additions.
**Status:** confirmed formatting/maintenance defect in the fetched file.
**Action:** replace the literal escape sequences with real Markdown paragraph breaks and update the date.

### AUDIT-002 — Registry pointers lag current file revisions
**Observed current blobs:**
- `research/PROJECT_MAP.md`: `81436ceb0685050b9baf8b7ac1c2250fad71bb5a`
- `research/ARTIFACT_REGISTRY.md` before this audit update: `b2e2945024ae8ea86558b4941b3ad254aee157b4`
- `research/SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md`: `4b6e346ec1fc7f345ecf2e009768c56b1bc6b9b3`
- `research/SCHEMA_RUNTIME_COMPATIBILITY_AUDIT_2026-12-18.md`: `304a8d589a91470c972779663d717ccdd022b0bb`
- `research/GRAPH_SCHEMA_PILOT_2026-12-18.md`: `165c103515891c13cbf64bf8e7095bbdae77f85c`

**Mismatch:** the registry's MAP-001 row points to an older map blob (`2d3d8d7c46e68d985650feee9eb5c60a5bf2ac00)); SCHEMA-003 points to an older schema blob (`46970e038769630fc23f8384e4c98b15f5dc8c66`). These are stale current pointers, not proof the historical snapshot was false. The inventory's recorded tree commit and pilot source SHAs are dated snapshots; preserve them as historical identities rather than silently rewriting their provenance.

### AUDIT-003 — Audit artifact exists in map but lacks a registry row
**Observed:** the project map names `SCHEMA-RUNTIME-001` and links the schema/runtime compatibility audit, but the registry contains no dedicated row for that ID. A mention in a map is not equivalent to a registered artifact with source identity and next action.
**Action:** add a registry row with current blob SHA and retain the audit's status: structural comparison only; no code migration or runtime tests.

### AUDIT-004 — Current docs are richer than the older inventory snapshot
**Observed:** the current branch has a schema/runtime audit and a manual ten-record schema dry-run, while the repository inventory is explicitly anchored to tree commit `814dfaff10542258b1e50315b823e5f8485a995f`. Do not treat its counts or SHAs as current branch-tip facts without regenerating the recursive tree.
**Status:** snapshot age/coverage boundary confirmed; a fresh complete tree enumeration has not been run in this pass.

### AUDIT-005 — The manual pilot is not a validator
The ten-record pilot is a source-grounded manual dry-run. It does not establish that all fields/enums are machine-valid, IDs are collision-free, or runtime serialization can round-trip them. The schema/runtime audit separately identifies vocabulary mismatches and absent runtime fields. Do not describe the schema as implemented end to end.

## 2. Cross-file semantic checks

- The schema's candidate-relation queue and the runtime evidence graph remain different layers. Candidate relations must not be inserted as accepted evidence edges by default.
- `recorded_time`, `valid_time`, and record-maintenance timestamps are distinct; a missing historical time remains unknown.
- The graph/runtime status vocabulary is not interchangeable with the proposed archive status vocabulary. A mapping must be explicit and lossiness visible.
- An append-only hash chain can support log-integrity checks relative to a trusted head; it does not prove truth, completeness, or independent provenance.
- Repeated claims across copied chats/docs are not independent corroboration until source lineage is checked.
- The project map, registry, and inventory are navigation/audit artifacts with different scopes. Their counts and pointers must carry a snapshot date/commit.

## 3. Decision and next minimal tests

1. Correct the map's Markdown formatting and update its date.
2. Refresh registry pointers for current map/schema blobs and register `SCHEMA-RUNTIME-001` plus this audit.
3. Before any bulk migration, run a deterministic validator against the ten pilot records: required/optional fields, enum membership, ID uniqueness, edge endpoint existence, valid time parsing, and explicit unknowns.
4. Regenerate the recursive repository tree at the current branch tip, compare every research artifact against the registry, and report unregistered files and dangling paths.
5. Only after these checks, select a small held-out query set. No retrieval benchmark or runtime validator has been run as part of this audit.

## 4. Evidence boundary

**Confirmed in this pass:** literal formatting defect; stale current pointers in two registry rows; missing dedicated registry row for an artifact named by the map; distinction between manual pilot and runtime validation.
**Not established:** completeness of the whole repository/chat archive; ID collision rate; runtime schema compatibility; retrieval improvement; correctness of historical metrics; whether every implicit relation has been discovered.


## Post-audit deterministic check — 2026-12-18

A small deterministic scan of the current artifact-registry Markdown table found **31 registered rows and no duplicate registry IDs**. Repeated file paths in the whole document are references/mentions, not duplicate IDs; this scan did not prove that every repository file is registered. The current recursive inventory remains anchored to historical tree commit `814dfaff10542258b1e50315b823e5f8485a995f`, so path coverage must be checked against a newly fetched tree before declaring registry completeness.
