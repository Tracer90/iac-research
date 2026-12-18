# Phone-first infrastructure plan — 2026-12-18

## Decision

Use an offline-capable, standard-library Python core on Android/Termux as the first executable bridge. Avoid a large dependency stack until actual data and measured failure modes justify it.

## Layers

1. **Capture:** explicit CLI/manual import; every record has a source and recorded time. Unknown validity time remains null.
2. **Record contract:** status, context, provenance, validity time, support status, tags.
3. **Relation model:** candidate layer is provisional; evidence layer requires reviewed endpoints and a stated relation type.
4. **Integrity log:** append-only events linked by hashes. This is tamper-evidence only, not a truth oracle or encryption.
5. **Validation:** deterministic checks for required fields, status vocabulary, duplicate IDs, edge endpoints and candidate/evidence separation.
6. **Storage:** JSONL first for portability and inspectability. SQLite/FTS5 can be introduced after baseline needs are measured.
7. **Sync bridge:** explicit Git commit/export. Never store credentials in the repository or sync personal data by default.
8. **Evaluation:** frozen held-out questions, reviewed labels, and comparisons among lexical baseline, static graph, and context/provenance-aware graph.

## Current implementation

Implemented in this branch:
- Standard-library record and edge validator.
- JSONL read/write helpers.
- Append-only hash-linked event log and verification.
- CLI: init, add, validate, verify-log.
- Synthetic fixtures and unit tests.
- Termux setup instructions and CI workflow.

Not yet verified:
- Tests have not been executed on the user's phone.
- CI status is not known until GitHub Actions runs.
- No real archive imported.
- No duplicate lineage resolution, recursive repository scan, chat connector, semantic retrieval, or benchmark has been implemented.
- No automatic background sync or cross-device merge protocol.

## Bridges to build in order

### Bridge A — local phone ↔ versioned project
Run tests locally; commit code only. Keep personal notes and archive data outside the repository unless intentionally sanitized.

### Bridge B — source archive ↔ canonical records
Write importers one format at a time. Preserve original file identity, source location, timestamp as supplied, and content hash. Mark copied/derived content as lineage-related; do not count copies as independent evidence.

### Bridge C — repository inventory ↔ artifact registry
Fetch a recursive tree for an exact branch commit; compare paths and recorded blobs against registry rows; produce missing, stale, and dangling-reference reports. This requires a tree-listing API or local git clone and is not implemented by the current core.

### Bridge D — candidate relations ↔ accepted evidence graph
Create candidate edges with rationale and provenance. Require a review decision before promotion; preserve rejected and unresolved candidates rather than silently deleting them.

### Bridge E — research ↔ falsifiable evaluation
Freeze source-grounded records and held-out questions before comparing methods. Report accuracy, unsupported joins, source attribution, stale-context errors, latency and manual review cost. No performance claim until results exist.

## Security and practical constraints

- Prefer private Termux storage and explicit backups.
- No root access is needed.
- Do not bypass account access controls, scrape secrets, or embed tokens in scripts.
- Network restrictions should be handled by offline mode, downloaded source archives, and explicit retries—not by claiming an unverified bypass.
- GitHub repository access is not a substitute for an encrypted private archive.
