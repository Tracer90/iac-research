"""Command-line entry points for the local-first prototype."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from .schema import validate_record, validate_edge
from .store import append_event, append_jsonl, read_jsonl, verify_event_log


def _load_records(path: str) -> tuple[list[dict], list[str]]:
    errors: list[str] = []
    try:
        rows = read_jsonl(path)
    except ValueError as exc:
        return [], [str(exc)]
    records = []
    seen: set[str] = set()
    for line_no, row in enumerate(rows, 1):
        for err in validate_record(row):
            errors.append(f"{path}:row {line_no}: {err}")
        if isinstance(row, dict) and isinstance(row.get("id"), str):
            if row["id"] in seen:
                errors.append(f"{path}:row {line_no}: duplicate id {row['id']}")
            seen.add(row["id"])
            records.append(row)
    return records, errors


def cmd_init(args: argparse.Namespace) -> int:
    home = Path(args.home).expanduser()
    for name in ("data", "exports", "logs"):
        (home / name).mkdir(parents=True, exist_ok=True)
    for name in ("records.jsonl", "edges.jsonl", "events.jsonl"):
        p = home / "data" / name
        p.touch(exist_ok=True)
    print(f"Initialized local store: {home}")
    print("No cloud sync configured. Back up sensitive data deliberately.")
    return 0


def cmd_validate(args: argparse.Namespace) -> int:
    records, errors = _load_records(args.input)
    if args.edges:
        try:
            edges = read_jsonl(args.edges)
        except ValueError as exc:
            errors.append(str(exc))
            edges = []
        ids = {r["id"] for r in records if isinstance(r.get("id"), str)}
        seen_edges: set[str] = set()
        for line_no, edge in enumerate(edges, 1):
            for err in validate_edge(edge, ids):
                errors.append(f"{args.edges}:row {line_no}: {err}")
            if isinstance(edge, dict) and isinstance(edge.get("id"), str):
                if edge["id"] in seen_edges:
                    errors.append(f"{args.edges}:row {line_no}: duplicate edge id {edge['id']}")
                seen_edges.add(edge["id"])
    if errors:
        print("\n".join(f"ERROR: {e}" for e in errors), file=sys.stderr)
        print(f"Invalid: {len(errors)} issue(s); records read: {len(records)}", file=sys.stderr)
        return 1
    print(f"OK: {len(records)} record(s) validated")
    return 0


def cmd_add(args: argparse.Namespace) -> int:
    store = Path(args.store).expanduser()
    rows, errors = _load_records(str(store))
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    if any(row["id"] == args.id for row in rows):
        print(f"ID already exists: {args.id}", file=sys.stderr)
        return 1
    record = {
        "id": args.id,
        "text": args.text,
        "status": args.status,
        "source": args.source,
        "recorded_time": args.recorded_time,
        "valid_time": args.valid_time,
        "context_scope": args.context,
        "support_status": "not_assessed",
        "tags": args.tag or [],
    }
    issues = validate_record(record)
    if issues:
        print("\n".join(issues), file=sys.stderr)
        return 1
    append_jsonl(store, record)
    append_event(str(store.parent / "events.jsonl"), "record_created", {"record_id": args.id, "source": args.source})
    print(f"Added {args.id} to {store}")
    return 0


def cmd_verify_log(args: argparse.Namespace) -> int:
    try:
        errors = verify_event_log(args.input)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    if errors:
        print("\n".join(f"ERROR: {e}" for e in errors), file=sys.stderr)
        return 1
    print(f"OK: event log verified ({len(read_jsonl(args.input))} event(s))")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="shroomy-iac", description="Local-first research archive tools")
    sub = parser.add_subparsers(dest="command", required=True)
    init = sub.add_parser("init", help="initialize local data directories")
    init.add_argument("--home", default="./data", help="local store root")
    init.set_defaults(func=cmd_init)
    validate = sub.add_parser("validate", help="validate JSONL records and optional edges")
    validate.add_argument("--input", required=True)
    validate.add_argument("--edges")
    validate.set_defaults(func=cmd_validate)
    add = sub.add_parser("add", help="append one record and log its creation")
    add.add_argument("--store", required=True)
    add.add_argument("--id", required=True)
    add.add_argument("--text", required=True)
    add.add_argument("--source", required=True)
    add.add_argument("--status", choices=["hypothesis", "observation", "evidence", "tested", "unknown", "inference", "decision", "superseded"], default="observation")
    add.add_argument("--recorded-time", default=None)
    add.add_argument("--valid-time", default=None)
    add.add_argument("--context", default=None)
    add.add_argument("--tag", action="append")
    add.set_defaults(func=cmd_add)
    verify = sub.add_parser("verify-log", help="verify hash-linked event log")
    verify.add_argument("--input", required=True)
    verify.set_defaults(func=cmd_verify_log)
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if getattr(args, "command", None) == "add" and args.recorded_time is None:
        from datetime import datetime, timezone
        args.recorded_time = datetime.now(timezone.utc).isoformat()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
