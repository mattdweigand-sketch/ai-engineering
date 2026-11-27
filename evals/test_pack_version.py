#!/usr/bin/env python3
"""Exercise pack identity across checkouts and nested copies without using the target's Git identity."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / "scripts/pack_version.py"


class PackVersionReadbackTests(unittest.TestCase):
    def setUp(self) -> None:
        scratch = ROOT / ".checks"
        scratch.mkdir(exist_ok=True)
        self.temporary = tempfile.TemporaryDirectory(prefix="pack-version-", dir=scratch)
        self.addCleanup(self.temporary.cleanup)
        self.directory = Path(self.temporary.name)
        self.environment = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        self.environment["PYTHONDONTWRITEBYTECODE"] = "1"

    def make_pack(self, path: Path) -> Path:
        (path / "scripts").mkdir(parents=True)
        (path / "VERSION").write_text("0.1.0\n")
        (path / "instructions.md").write_text("Fixture instructions\n")
        shutil.copy2(HELPER, path / "scripts/pack_version.py")
        return path

    def git(self, path: Path, *arguments: str) -> str:
        return subprocess.check_output(["git", "-C", str(path), *arguments], env=self.environment, text=True).strip()

    def initialize_checkout(self, path: Path, tagged: bool = True) -> str:
        self.git(path, "init", "-q")
        self.git(path, "config", "user.name", "Pack Version Fixture")
        self.git(path, "config", "user.email", "fixture@example.invalid")
        self.git(path, "add", ".")
        self.git(path, "commit", "-q", "-m", "Fixture release")
        if tagged:
            self.git(path, "tag", "v0.1.0")
        return self.git(path, "rev-parse", "HEAD")

    def invoke_readback(self, path: Path, environment: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(path / "scripts/pack_version.py"), "--json"],
            cwd=self.directory, env=environment or self.environment,
            text=True, capture_output=True, check=False,
        )

    def read_identity(self, path: Path) -> dict:
        result = self.invoke_readback(path)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def file_snapshot(self, path: Path) -> dict[str, tuple[int, str]]:
        return {
            p.relative_to(path).as_posix(): (p.stat().st_mode, hashlib.sha256(p.read_bytes()).hexdigest())
            for p in path.rglob("*") if p.is_file()
        }

    def test_tagged_checkout_reads_its_own_root_without_writes(self) -> None:
        pack = self.make_pack(self.directory / "pack")
        revision = self.initialize_checkout(pack)
        before = self.file_snapshot(pack)
        identity = self.read_identity(pack)
        self.assertEqual(identity["pack_version"], "0.1.0")
        self.assertEqual(identity["pack_root"], str(pack.resolve()))
        self.assertEqual(identity["revision"], revision)
        self.assertEqual(identity["source"], "checkout")
        self.assertFalse(identity["dirty"])
        self.assertTrue(identity["release_match"])
        self.assertEqual(before, self.file_snapshot(pack))

    def test_nested_copy_does_not_borrow_target_version_or_revision(self) -> None:
        target = self.make_pack(self.directory / "target")
        (target / "VERSION").write_text("9.9.9\n")
        self.initialize_checkout(target, tagged=False)
        copied = self.make_pack(target / ".ai-engineering")
        before = self.file_snapshot(target)
        identity = self.read_identity(copied)
        self.assertEqual(identity["pack_version"], "0.1.0")
        self.assertEqual(identity["source"], "folder")
        self.assertIsNone(identity["revision"])
        self.assertIsNone(identity["dirty"])
        self.assertIsNone(identity["release_match"])
        self.assertEqual(before, self.file_snapshot(target))

    def test_modified_and_untracked_files_are_not_a_clean_release(self) -> None:
        pack = self.make_pack(self.directory / "pack")
        self.initialize_checkout(pack)
        for name, contents in (("instructions.md", "Changed\n"), ("extra.md", "Untracked\n")):
            with self.subTest(name=name):
                path = pack / name
                original = path.read_bytes() if path.exists() else None
                path.write_text(contents)
                identity = self.read_identity(pack)
                self.assertTrue(identity["dirty"])
                self.assertFalse(identity["release_match"])
                if original is None:
                    path.unlink()
                else:
                    path.write_bytes(original)

    def test_inherited_git_overrides_do_not_retarget_a_nested_copy(self) -> None:
        target = self.make_pack(self.directory / "target")
        self.initialize_checkout(target)
        copied = self.make_pack(target / ".ai-engineering")
        overrides = (
            {"GIT_DIR": str(target / ".git")},
            {"GIT_DIR": str(target / ".git"), "GIT_WORK_TREE": str(copied),
             "GIT_COMMON_DIR": str(target / ".git"), "GIT_INDEX_FILE": str(target / ".git/index")},
            {"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "core.worktree", "GIT_CONFIG_VALUE_0": str(copied)},
        )
        for inherited in overrides:
            with self.subTest(inherited=inherited):
                before = self.file_snapshot(target)
                result = self.invoke_readback(copied, {**self.environment, **inherited})
                self.assertEqual(result.returncode, 0, result.stderr)
                identity = json.loads(result.stdout)
                self.assertEqual(identity["source"], "folder")
                self.assertIsNone(identity["revision"])
                self.assertIsNone(identity["dirty"])
                self.assertIsNone(identity["release_match"])
                self.assertEqual(before, self.file_snapshot(target))

    def test_clean_commit_after_release_does_not_match_old_tag(self) -> None:
        pack = self.make_pack(self.directory / "pack")
        self.initialize_checkout(pack)
        (pack / "instructions.md").write_text("Later commit\n")
        self.git(pack, "add", ".")
        self.git(pack, "commit", "-q", "-m", "Unreleased change")
        identity = self.read_identity(pack)
        self.assertFalse(identity["dirty"])
        self.assertFalse(identity["release_match"])

    def test_missing_local_tag_is_unknown(self) -> None:
        pack = self.make_pack(self.directory / "pack")
        self.initialize_checkout(pack, tagged=False)
        self.assertIsNone(self.read_identity(pack)["release_match"])

    def test_missing_or_invalid_version_fails_without_an_identity(self) -> None:
        pack = self.make_pack(self.directory / "pack")
        for value in (None, "", "0.1", "v0.1.0", "0.1.0\n9.9.9", "01.0.0"):
            with self.subTest(value=value):
                version = pack / "VERSION"
                if value is None:
                    version.unlink()
                else:
                    version.write_text(value)
                result = self.invoke_readback(pack)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")

    def test_unavailable_git_does_not_invent_metadata(self) -> None:
        pack = self.make_pack(self.directory / "pack")
        self.initialize_checkout(pack)
        result = self.invoke_readback(pack, {**self.environment, "PATH": ""})
        self.assertEqual(result.returncode, 0, result.stderr)
        identity = json.loads(result.stdout)
        self.assertEqual(identity["source"], "folder")
        self.assertIsNone(identity["revision"])
        self.assertIsNone(identity["dirty"])
        self.assertIsNone(identity["release_match"])

    def test_fixture_setup_does_not_write_to_an_inherited_git_directory(self) -> None:
        foreign = self.make_pack(self.directory / "foreign")
        self.initialize_checkout(foreign)
        before = self.file_snapshot(foreign)
        result = subprocess.run(
            [sys.executable, str(Path(__file__).resolve()),
             "PackVersionReadbackTests.test_tagged_checkout_reads_its_own_root_without_writes"],
            env={**self.environment, "GIT_DIR": str(foreign / ".git")},
            text=True, capture_output=True, check=False,
        )
        self.assertTrue(before == self.file_snapshot(foreign), "Fixture setup changed the foreign repository")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
