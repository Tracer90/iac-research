#!/usr/bin/env python3
"""Safely extract a supplied legacy project ZIP for Cognitive Filter regression tests.

Accepts either a legacy skills.py module or a skills/ package with __init__.py.
It never downloads code or fabricates a replacement runtime.
"""
from __future__ import annotations

import argparse
import zipfile
from pathlib import Path, PurePosixPath


def is_runtime_path(path: PurePosixPath) -> bool:
    return path.name == "skills.py" or (
        path.name == "__init__.py" and len(path.parts) >= 2 and path.parts[-2] == "skills"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", required=True, help="Path to the original project ZIP")
    parser.add_argument(
        "--destination",
        default=".audit/extracted",
        help="Extraction directory (default: .audit/extracted)",
    )
    args = parser.parse_args()

    archive = Path(args.archive).expanduser().resolve()
    destination = Path(args.destination).resolve()
    if not archive.is_file():
        parser.error(f"archive not found: {archive}")
    if not zipfile.is_zipfile(archive):
        parser.error(f"not a valid ZIP archive: {archive}")

    with zipfile.ZipFile(archive) as zf:
        members = zf.infolist()
        unsafe = []
        for member in members:
            name = member.filename.replace("\\", "/")
            p = PurePosixPath(name)
            if p.is_absolute() or ".." in p.parts:
                unsafe.append(member.filename)
        if unsafe:
            parser.error("unsafe ZIP paths rejected: " + ", ".join(unsafe[:5]))

        runtime_members = [
            m for m in members
            if not m.is_dir() and is_runtime_path(PurePosixPath(m.filename.replace("\\", "/")))
        ]
        if not runtime_members:
            parser.error("archive contains neither skills.py nor skills/__init__.py; no files extracted")

        destination.mkdir(parents=True, exist_ok=True)
        for member in members:
            relative = PurePosixPath(member.filename.replace("\\", "/"))
            target = (destination / Path(*relative.parts)).resolve()
            if target != destination and destination not in target.parents:
                parser.error(f"unsafe extraction target rejected: {member.filename}")
            if member.is_dir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(zf.read(member))

    found = []
    for path in destination.rglob("skills.py"):
        found.append(("module", path, path.parent))
    for path in destination.rglob("skills/__init__.py"):
        found.append(("package", path, path.parent.parent))
    print(f"Extracted archive to: {destination}")
    print(f"Found legacy runtime candidates: {len(found)}")
    for kind, file_path, import_root in found:
        print(f"  {kind}: {file_path} (import root: {import_root})")
    if len(found) != 1:
        print("STOP: expected exactly one runtime candidate; resolve duplicates before testing.")
        return 2

    print("Runtime payload found. The regression tests will verify whether its API matches.")
    print("Next: python -m unittest discover -s tests -v")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
