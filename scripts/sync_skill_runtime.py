#!/usr/bin/env python3
"""Check or update the project-scoped Skill mirror from its canonical source."""

from __future__ import annotations

import argparse
import hashlib
import shutil
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills" / "codex-chatgpt-collaboration"
RUNTIME = ROOT / ".codex" / "skills" / "codex-chatgpt-collaboration"


def files_under(root: Path) -> dict[Path, Path]:
    return {
        path.relative_to(root): path
        for path in root.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"
    }


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="verify file lists and bytes (default)")
    mode.add_argument("--sync", action="store_true", help="copy source files to the runtime mirror")
    args = parser.parse_args()

    if not SOURCE.is_dir():
        print(f"Canonical Skill directory not found: {SOURCE}", file=sys.stderr)
        return 2

    source_files = files_under(SOURCE)
    runtime_files = files_under(RUNTIME) if RUNTIME.exists() else {}
    stale = sorted(runtime_files.keys() - source_files.keys(), key=str)
    if stale:
        print("Stale runtime files require manual review; nothing was removed:", file=sys.stderr)
        for relative in stale:
            print(f"  {relative.as_posix()}", file=sys.stderr)
        return 1

    if args.sync:
        for relative, source in source_files.items():
            destination = RUNTIME / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, destination)
        runtime_files = files_under(RUNTIME)

    missing = sorted(source_files.keys() - runtime_files.keys(), key=str)
    mismatched = sorted(
        (
            relative
            for relative in source_files.keys() & runtime_files.keys()
            if digest(source_files[relative]) != digest(runtime_files[relative])
        ),
        key=str,
    )
    if missing or mismatched:
        print("Skill runtime mirror does not match the canonical package:", file=sys.stderr)
        for relative in missing:
            print(f"  missing: {relative.as_posix()}", file=sys.stderr)
        for relative in mismatched:
            print(f"  different: {relative.as_posix()}", file=sys.stderr)
        return 1

    print(f"Runtime mirror matches: {len(source_files)} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
