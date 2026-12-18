#!/usr/bin/env python3
"""Prepare the legacy Cognitive Filter test module from a user-supplied ZIP.

This deliberately does not download archives or invent a replacement for skills.py.
It extracts a supplied project ZIP into .audit/extracted after rejecting unsafe paths,
then confirms that the expected module exists.
"""
from __future__ import annotations

import argparse
import zipfile
from pathlib import Path, PurePosixPath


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

        skills_members = [
            m for m in members
            if not m.is_dir() and PurePosixPath(m.filename.replace("\\", "/")).name == "skills.py"
        ]
        if not skills_members:
            parser.error("archive contains no skills.py; no files extracted")

        destination.mkdir(parents=True, exist_ok=True)
        # Extract the archive while ensuring every resolved target stays in destination.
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

    found = list(destination.rglob("skills.py"))
    print(f"Extracted archive to: {destination}")
    print(f"Found skills.py candidates: {len(found)}")
    for path in found:
        print(f"  {path}")
    if len(found) != 1:
        print("STOP: expected exactly one skills.py; resolve duplicates before running regression tests.")
        return 2

    expected = (Path(__file__).resolve().parents[1] / ".audit" / "extracted").resolve()
    if found[0].parent.resolve() != expected:
        print("NOTE: skills.py is nested in the extracted archive; test import path may need an explicit adjustment.")
    print("Next: python -m unittest discover -s tests -v")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
