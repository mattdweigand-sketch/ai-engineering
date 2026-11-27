#!/usr/bin/env python3
"""Read the identity of this instruction pack without changing it or contacting GitHub."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from typing import Literal, TypedDict


class PackIdentity(TypedDict):
    pack_version: str
    release_tag: str
    pack_root: str
    source: Literal["checkout", "folder"]
    revision: str | None
    dirty: bool | None
    release_match: bool | None
    note: str


def read_pack_git_output(pack_root: Path, *arguments: str) -> str | None:
    """Discard inherited Git overrides so hook environments cannot select the target repo."""
    environment = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    environment["GIT_OPTIONAL_LOCKS"] = "0"
    try:
        result = subprocess.run(
            ["git", "-C", str(pack_root), *arguments],
            capture_output=True, text=True, check=False,
            env=environment,
        )
    except OSError:
        return None
    return result.stdout.strip() if result.returncode == 0 else None


def read_pack_identity(pack_root: Path) -> PackIdentity:
    """Use only this pack's Git root so a nested copy cannot borrow its target's revision."""
    pack_root = pack_root.resolve()
    version = (pack_root / "VERSION").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)", version):
        raise ValueError("VERSION must contain one major.minor.patch release number")
    identity: PackIdentity = {
        "pack_version": version, "release_tag": f"v{version}", "pack_root": str(pack_root),
        "source": "folder", "revision": None, "dirty": None, "release_match": None,
        "note": "Version label only. Local edits and release contents are unverified.",
    }
    git_root = read_pack_git_output(pack_root, "rev-parse", "--show-toplevel")
    if git_root is None or Path(git_root).resolve() != pack_root:
        return identity
    identity["source"] = "checkout"
    identity["revision"] = read_pack_git_output(pack_root, "rev-parse", "--verify", "HEAD")
    status = read_pack_git_output(pack_root, "status", "--porcelain", "--untracked-files=all")
    identity["dirty"] = bool(status) if status is not None else None
    release_revision = read_pack_git_output(pack_root, "rev-parse", "--verify", f"refs/tags/v{version}^{{commit}}")
    if identity["revision"] is not None and release_revision is not None and status is not None:
        identity["release_match"] = identity["revision"] == release_revision and not identity["dirty"]
    identity["note"] = "Local Git metadata only. A missing tag or unavailable status leaves release_match unknown."
    return identity


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print the complete readback as JSON")
    args = parser.parse_args()
    try:
        identity = read_pack_identity(Path(__file__).resolve().parents[1])
    except (OSError, ValueError) as error:
        print(f"Cannot read pack version: {error}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(identity, indent=2))
    else:
        revision = identity["revision"] or "unavailable"
        dirty = {True: "modified", False: "clean", None: "local edits unverified"}[identity["dirty"]]
        print(f"pack-version {identity['pack_version']} ({identity['release_tag']}) | {identity['source']} | revision {revision} | {dirty}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
