# Shroomy/IAC Research

A research archive and evolving prototype for context-aware relational memory. Research claims, hypotheses, and implementation status are intentionally kept separate.

## Current implementation paths

- [Android/Termux local-first guide](mobile/README_TERMUX.md)
- [Core package](iac_core/)
- [Unit tests](tests/test_core.py)
- [Synthetic record and edge fixtures](examples/)

## Quick start (Python 3.10+; standard library only)

```sh
python -m unittest discover -s tests -v
python -m iac_core.cli validate --input examples/records.jsonl --edges examples/edges.jsonl
python -m iac_core.cli init --home "$HOME/.local/share/shroomy-iac"
```

On Android, follow the Termux guide. The local store is the first bridge; GitHub sync and archive imports remain explicit operations, not silent background mutation.

## Important boundaries

- Candidate links are not evidence links.
- A graph path is not proof of a claim.
- Recorded time and validity time are different.
- A hash chain can expose tampering relative to a trusted head; it cannot prove truth, completeness, or source independence.
- Example records are synthetic and must not be presented as historical archive facts.
- This is a prototype scaffold, not yet a tested full archive index or a proven cognitive architecture.

See the research map and artifact registry in `research/` for current status and provenance.
