#!/usr/bin/env python3
"""Check the selected skill collection, peer links, provenance, and retained helper."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

from pack_version import read_pack_identity


def markdown_navigation_text(content: str) -> str:
    """Exclude fenced examples so their sample links are not treated as dependencies."""
    result = []
    fence = None
    for line in content.splitlines():
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker:
            char = marker.group(1)[0]
            if fence is None:
                fence = char
            elif fence == char:
                fence = None
            continue
        if fence is None:
            result.append(line)
    return "\n".join(result)


def check_engineering_collection(root: Path) -> list[str]:
    """Keep copied skills and their dependency links inside one portable collection."""
    errors = []
    try:
        manifest = json.loads((root / "_meta/sources.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        return [f"Cannot read source manifest: {error}"]
    components = manifest.get("components")
    if not isinstance(components, list) or not components:
        return ["Source manifest needs a nonempty component array"]
    expected = {"ai-engineering"}
    for row in components:
        name = row.get("component")
        if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            errors.append("Source manifest has an invalid component name")
            continue
        if name in expected:
            errors.append(f"Duplicate source component {name}")
        expected.add(name)
        if row.get("source") not in {"pstack", "tstack"}:
            errors.append(f"{name} has an unknown source")
        for source_file in row.get("source_files", []):
            if not re.fullmatch(r"[0-9a-f]{64}", source_file.get("sha256", "")):
                errors.append(f"{name} has an invalid upstream file hash")
    local_components = manifest.get("local_components", [])
    if not isinstance(local_components, list):
        errors.append("Source manifest local_components must be an array")
        local_components = []
    for name in local_components:
        if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            errors.append("Source manifest has an invalid local component name")
        elif name in expected:
            errors.append(f"Duplicate source or local component {name}")
        else:
            expected.add(name)
    for name in ("pstack", "tstack"):
        if not re.fullmatch(r"[0-9a-f]{40}", manifest.get("sources", {}).get(name, {}).get("commit", "")):
            errors.append(f"Missing source commit for {name}")
        license_path = root / "skills/ai-engineering/licenses" / f"{name}.txt"
        if not license_path.is_file() or "MIT License" not in license_path.read_text():
            errors.append(f"Missing full MIT notice for {name}")

    skills = root / "skills"
    actual = {path.parent.name for path in skills.glob("*/SKILL.md")}
    if actual != expected:
        errors.append(f"Component mismatch, missing {sorted(expected - actual)}, extra {sorted(actual - expected)}")
    for path in skills.glob("*/SKILL.md"):
        content = path.read_text()
        front = re.match(r"\A---\n(.*?)\n---", content, re.S)
        if front is None:
            errors.append(f"{path.parent.name} has no frontmatter")
            continue
        if not re.search(rf"^name: {re.escape(path.parent.name)}$", front.group(1), re.M):
            errors.append(f"{path.parent.name} has a mismatched skill name")
        if not re.search(r"^description:\s*\S", front.group(1), re.M):
            errors.append(f"{path.parent.name} has no description")
        if "disable-model-invocation:" in front.group(1):
            errors.append(f"{path.parent.name} still has unsupported source metadata")
        if "references/host.md)" not in content:
            errors.append(f"{path.parent.name} has no host contract link")

    link_pattern = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^)\n]+)\)")
    for path in root.rglob("*.md"):
        if {".git", ".checks"}.intersection(path.relative_to(root).parts):
            continue
        for link in link_pattern.findall(markdown_navigation_text(path.read_text())):
            try:
                parsed = urlsplit(link.strip().strip("<>"))
            except ValueError:
                errors.append(f"{path.relative_to(root)} has a malformed link")
                continue
            if parsed.scheme or parsed.netloc:
                continue
            target = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
            boundary = skills.resolve() if skills in path.parents else root.resolve()
            if target != boundary and boundary not in target.parents:
                errors.append(f"{path.relative_to(root)} links outside its package to {link}")
            elif not target.exists():
                errors.append(f"{path.relative_to(root)} has a missing link {link}")

    watcher = skills / "babysit-pr/scripts/pr-wait"
    original = next((file["sha256"] for row in components if row["component"] == "babysit-pr"
                     for file in row["source_files"] if file["path"].endswith("/scripts/pr-wait")), None)
    if not watcher.is_file() or hashlib.sha256(watcher.read_bytes()).hexdigest() != original:
        errors.append("The retained pr-wait helper differs from its pinned upstream bytes")
    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors = check_engineering_collection(root)
    try:
        read_pack_identity(root)
    except (OSError, ValueError) as error:
        errors.append(f"Cannot read pack version: {error}")
    for name in ("AGENTS.md", "CONTEXT.md", "evals/CONTEXT.md"):
        path = root / name
        if not path.is_file() or not path.read_text(encoding="utf-8").strip():
            errors.append(f"Missing or empty entry contract {name}")
    contract = root / "evals/CONTEXT.md"
    if contract.is_file():
        headings = set(contract.read_text(encoding="utf-8").splitlines())
        for heading in ("Inputs", "Process", "Outputs", "Human check"):
            if f"## {heading}" not in headings:
                errors.append(f"Check contract needs {heading}")
    map_check = subprocess.run([sys.executable, str(root / "scripts/rebuild_map.py"), "--check"], capture_output=True, text=True)
    if map_check.returncode:
        errors.append(map_check.stderr.strip() or "Source-index check failed")
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    count = len(list((root / "skills").glob("*/SKILL.md")))
    print(f"PASS {count} skills, pack version, local peer links, source metadata, notices, unchanged watcher bytes, and source-index freshness")
    print("Not checked: agent decisions, external link availability, Markdown anchors, or live GitHub state")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
