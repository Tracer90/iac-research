# Shroomy/IAC on Android (Termux-first)

**Status:** implementation scaffold; not yet executed on a physical phone. This path deliberately uses Python's standard library first, avoiding heavy dependencies and network services.

## What this provides

- Local JSONL record store with provenance/context/time fields.
- Typed links separated into **candidate** and **evidence** layers.
- Deterministic validation and a tamper-evident append-only event chain (integrity signal, not truth proof).
- Offline tests and exportable plain-text data.
- A bridge from phone experiments to GitHub: work locally, test, then commit/push from Termux when network and credentials permit.

## Install

Install Termux from a trusted source you already use; avoid mixing Termux and add-on apps from incompatible sources. Open Termux and run:

```sh
pkg update && pkg upgrade
pkg install python git
git clone https://github.com/Tracer90/iac-research.git
cd iac-research
git checkout feature/termux-local-infrastructure-dec-2026
python -m unittest discover -s tests -v
python -m iac_core.cli init --home "$HOME/.local/share/shroomy-iac"
python -m iac_core.cli validate --input examples/records.jsonl
```

If cloning the repository fails because of network restrictions, download the branch ZIP in a browser and extract it, then run the test commands from the extracted directory. The app/browser path is a fallback, not an automatic bypass of network controls.

## Minimal local workflow

```sh
python -m iac_core.cli init
python -m iac_core.cli add --store data/records.jsonl --id note-001 --text "Observed relation" --source "chat:2026-12-18" --status observation
python -m iac_core.cli validate --input data/records.jsonl
python -m iac_core.cli verify-log --input data/events.jsonl
```

The example is intentionally small. Do not copy synthetic examples into the canonical archive as if they were historical observations.

## Data layout

- `data/records.jsonl`: records; one JSON object per line.
- `data/candidates.jsonl`: proposed relations awaiting review (future extension).
- `data/events.jsonl`: append-only hash-linked record-change events.
- `exports/`: manual, user-controlled exports.
- `research/`: research notes and provenance, not runtime state.

Keep the canonical store in Termux's private app storage, not a public shared folder. Back up encrypted or otherwise access-controlled copies; a hash chain detects changes relative to a trusted head but does not encrypt data or prove claims true.

## Bridges and boundaries

1. **Phone ↔ repository:** Git commits and explicit exports; no silent sync.
2. **Chats ↔ archive:** import only with source ID/date and a duplicate-lineage marker where known. Repeated copies are not independent evidence.
3. **Candidate graph ↔ evidence graph:** candidate links stay provisional until reviewed.
4. **Old schema ↔ new schema:** preserve unknown fields/times; do not invent missing values.
5. **Offline ↔ online:** local-first operation is the default. Network search is optional and its result must retain URL, access date, excerpt/hash where appropriate, and source status.

No root access, hidden API, credential scraping, or circumvention of platform access controls is required. This is a bridge around unnecessary architectural dependence on cloud services, not a promise to bypass restrictions.

## Next stages

- Add import adapters only after identifying actual archive formats and testing duplicate detection.
- Add a repository inventory validator that reads the current branch tree and compares it with the artifact registry.
- Add a retrieval benchmark only after freezing a small held-out query set and human-reviewed labels.
- Add optional SQLite FTS5 when the JSONL baseline is stable; avoid embedding/vector dependencies until a measured need exists.

## Current limitations

This commit introduces the scaffold and tests; it does not install software on the user's phone, access Termux, import the chat/OneDrive archive, or prove performance. Those actions require running the commands in the phone environment.
