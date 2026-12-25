#!/usr/bin/env python3
"""Neutral paired runner for Specification Fidelity experiments.

This runner deliberately does not implement or simulate A/B/C. Each condition
must be supplied as an explicit command adapter. Inputs are shared byte-for-byte;
raw outputs are written before labels are loaded for scoring.

Input cases JSONL: {"case_id":"case-001","input":{...}}
Labels JSONL (kept separate until scoring): {"case_id":"case-001","expected":...}
Each adapter receives one JSON object on stdin and must emit one JSON object on
stdout. Adapter commands are shell-tokenized with shlex, never shell=True.

Example (after adapters exist):
python tests/specification_fidelity_runner.py \
  --cases path/to/frozen_cases.jsonl --labels path/to/heldout_labels.jsonl \
  --out results/run-001 --key-out private/run-001-key.json --condition A="python adapters/baseline.py" \
  --condition B="python adapters/evidence_temporal.py" \
  --condition C="python adapters/correction_replay.py"

This is a runner scaffold, not evidence that the packaged core supports B/C.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import secrets
import shlex
import subprocess
import sys
import time
from pathlib import Path
from typing import Any


def canonical_bytes(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path}:{line_no}: invalid JSON: {exc}") from exc
        if not isinstance(row, dict):
            raise ValueError(f"{path}:{line_no}: each line must be a JSON object")
        rows.append(row)
    if not rows:
        raise ValueError(f"{path}: no rows")
    return rows


def run_adapter(command: str, payload: dict[str, Any], timeout: float) -> dict[str, Any]:
    argv = shlex.split(command)
    if not argv:
        raise ValueError("empty adapter command")
    completed = subprocess.run(
        argv,
        input=json.dumps(payload, ensure_ascii=False),
        text=True,
        capture_output=True,
        timeout=timeout,
        check=False,
        env={**os.environ, "PYTHONHASHSEED": "0"},
    )
    if completed.returncode != 0:
        return {
            "runner_error": "adapter_nonzero_exit",
            "returncode": completed.returncode,
            "stderr": completed.stderr[-4000:],
            "stdout": completed.stdout[-4000:],
        }
    try:
        value = json.loads(completed.stdout)
    except json.JSONDecodeError:
        return {
            "runner_error": "adapter_stdout_not_single_json",
            "stdout": completed.stdout[-4000:],
            "stderr": completed.stderr[-4000:],
        }
    if not isinstance(value, dict):
        return {"runner_error": "adapter_output_not_object", "value": value}
    return value


def parse_conditions(values: list[str]) -> dict[str, str]:
    result: dict[str, str] = {}
    for item in values:
        if "=" not in item:
            raise ValueError(f"condition must be NAME=COMMAND, got {item!r}")
        name, command = item.split("=", 1)
        name, command = name.strip(), command.strip()
        if not name or not command or name in result:
            raise ValueError(f"invalid or duplicate condition: {item!r}")
        result[name] = command
    if len(result) < 2:
        raise ValueError("supply at least two conditions")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", required=True, type=Path)
    parser.add_argument("--labels", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--key-out", required=True, type=Path, help="private condition-key path outside the blinded result directory")
    parser.add_argument("--condition", action="append", default=[], metavar="NAME=COMMAND")
    parser.add_argument("--timeout", type=float, default=30.0)
    parser.add_argument("--seed", type=int, default=20261225, help="frozen seed for reproducible paired execution order")
    args = parser.parse_args()

    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    conditions = parse_conditions(args.condition)
    cases = read_jsonl(args.cases)
    ids = [row.get("case_id") for row in cases]
    if any(not isinstance(case_id, str) or not case_id for case_id in ids):
        raise SystemExit("every case must have a non-empty string case_id")
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate case_id in cases")
    if any("input" not in row for row in cases):
        raise SystemExit("every case must contain input")

    if args.key_out.resolve().is_relative_to(args.out.resolve()):
        raise SystemExit("--key-out must be outside --out so the scorer cannot see the condition key")
    if args.key_out.exists():
        raise SystemExit(f"refusing to overwrite existing key file: {args.key_out}")
    args.out.mkdir(parents=True, exist_ok=False)
    aliases = {name: "condition-" + secrets.token_hex(4) for name in conditions}
    case_bytes = b"".join(canonical_bytes(row) + b"\n" for row in cases)
    manifest = {
        "runner": "specification_fidelity_paired_runner_v1",
        "status": "raw_outputs_only_unscored",
        "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "python": sys.version.split()[0],
        "cases_sha256": sha256_bytes(case_bytes),
        "case_count": len(cases),
        "labels_path_not_read_until_scoring": str(args.labels),
        "blind_condition_ids": list(aliases.values()),
        "adapter_command_sha256": {aliases[name]: sha256_bytes(command.encode("utf-8")) for name, command in conditions.items()},
        "timeout_seconds": args.timeout,
        "schedule_seed": args.seed,
        "limitations": [
            "adapter commands define condition behavior; runner does not validate their semantics",
            "labels are not loaded or scored in this run",
            "determinism depends on each adapter and its external dependencies",
            "no package rebuilding or version freezing is performed by this runner",
        ],
    }
    (args.out / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Keep the mapping outside the blinded results folder.
    args.key_out.parent.mkdir(parents=True, exist_ok=True)
    args.key_out.write_text(json.dumps({alias: name for name, alias in aliases.items()}, indent=2) + "\n", encoding="utf-8")
    errors = 0
    # Randomize case order and condition order within each pair. The fixed seed
    # makes the schedule reproducible; labels are never consulted.
    rng = random.Random(args.seed)
    shuffled_cases = list(cases)
    rng.shuffle(shuffled_cases)
    schedule: list[tuple[str, str, dict[str, Any]]] = []
    for case in shuffled_cases:
        pair = list(conditions.items())
        rng.shuffle(pair)
        for condition, command in pair:
            schedule.append((condition, command, case))
    manifest["execution_schedule"] = [
        {"blind_condition_id": aliases[condition], "case_id": case["case_id"]}
        for condition, _command, case in schedule
    ]
    handles = {
        condition: (args.out / f"raw_{aliases[condition]}.jsonl").open("w", encoding="utf-8")
        for condition in conditions
    }
    try:
        for condition, command, case in schedule:
            alias = aliases[condition]
            start = time.perf_counter_ns()
            try:
                output = run_adapter(command, {"case_id": case["case_id"], "input": case["input"]}, args.timeout)
            except (OSError, subprocess.TimeoutExpired, ValueError) as exc:
                output = {"runner_error": type(exc).__name__, "message": str(exc)}
            elapsed_ns = time.perf_counter_ns() - start
            if "runner_error" in output:
                errors += 1
            row = {
                "case_id": case["case_id"],
                "output": output,
                "elapsed_ns": elapsed_ns,
                "output_sha256": sha256_bytes(canonical_bytes(output)),
            }
            handles[condition].write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
    finally:
        for handle in handles.values():
            handle.close()

    # Save raw-output digests before scoring or label access.
    manifest["raw_output_sha256"] = {}
    for condition in conditions:
        output_path = args.out / f"raw_{aliases[condition]}.jsonl"
        manifest["raw_output_sha256"][output_path.name] = sha256_bytes(output_path.read_bytes())
    (args.out / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    (args.out / "RUN_COMPLETE_UNSCORED").write_text(
        "Raw outputs captured. No labels read; no scores computed.\n", encoding="utf-8"
    )
    print(json.dumps({
        "status": "raw_outputs_only_unscored",
        "case_count": len(cases),
        "blind_condition_ids": list(aliases.values()),
        "adapter_errors": errors,
        "output_dir": str(args.out),
        "cases_sha256": manifest["cases_sha256"],
        "note": "Do not interpret as an experiment result until versions are frozen and blinded scoring is performed.",
    }, indent=2, ensure_ascii=False))
    return 0 if errors == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
