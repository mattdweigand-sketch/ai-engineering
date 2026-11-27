"""Exercise the retained watcher on synthetic service responses without GitHub access."""

from __future__ import annotations

from contextlib import redirect_stderr, redirect_stdout
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
import io
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
WATCHER = ROOT / "skills/babysit-pr/scripts/pr-wait"
LOADER = SourceFileLoader("selected_pr_wait", str(WATCHER))
MODULE_SPEC = spec_from_loader(LOADER.name, LOADER)
MODULE = module_from_spec(MODULE_SPEC)
LOADER.exec_module(MODULE)


class RetainedWatcherBehavior(unittest.TestCase):
    def setUp(self) -> None:
        scratch = ROOT / ".checks" / "watcher"
        scratch.mkdir(parents=True, exist_ok=True)
        self.directory = tempfile.TemporaryDirectory(dir=scratch)
        MODULE.STATE_DIR = Path(self.directory.name)
        self.stdout = io.StringIO()
        self.stderr = io.StringIO()
        self.pr = {
            "state": "OPEN", "url": "https://example.test/pr/1",
            "headRefOid": "a" * 40, "baseRefName": "main",
            "author": {"login": "author"}, "viewer": "viewer",
            "comments": {"nodes": []}, "reviews": {"nodes": []},
            "reviewThreads": {"nodes": []}, "mergeStateStatus": "CLEAN",
            "baseRef": {"target": {"oid": "b" * 40}},
        }

    def tearDown(self) -> None:
        self.directory.cleanup()

    def watcher(self, until: str = "green") -> object:
        watcher = MODULE.Watcher("fixture/repo", 1, until, 5)
        watcher.required = {"unit"}
        watcher.fetch_pr = lambda: self.pr
        watcher.fetch_checks = lambda: {"unit": {"bucket": "pass", "link": "", "description": ""}}
        watcher.behind = lambda *args: ""
        return watcher

    def poll(self, watcher: object) -> None:
        with redirect_stdout(self.stdout), redirect_stderr(self.stderr):
            watcher.poll()

    def test_merge_is_observed_without_running_checks(self) -> None:
        self.pr["state"] = "MERGED"
        watcher = self.watcher()
        with self.assertRaises(SystemExit) as result:
            self.poll(watcher)
        self.assertEqual(result.exception.code, 0)
        self.assertIn("merged:", self.stdout.getvalue())

    def test_closed_unmerged_is_not_ready(self) -> None:
        self.pr["state"] = "CLOSED"
        with self.assertRaises(SystemExit) as result:
            self.poll(self.watcher())
        self.assertEqual(result.exception.code, 1)

    def test_failed_required_check_needs_action(self) -> None:
        watcher = self.watcher()
        watcher.fetch_checks = lambda: {"unit": {"bucket": "fail", "link": "failure", "description": ""}}
        with self.assertRaises(SystemExit) as result:
            self.poll(watcher)
        self.assertEqual(result.exception.code, 1)
        self.assertIn("unit", self.stdout.getvalue())

    def test_missing_required_check_stays_pending(self) -> None:
        watcher = self.watcher()
        watcher.required.add("integration")
        self.poll(watcher)
        self.poll(watcher)
        self.assertNotIn("green on", self.stdout.getvalue())

    def test_green_needs_a_stable_second_observation(self) -> None:
        watcher = self.watcher()
        self.poll(watcher)
        with self.assertRaises(SystemExit) as result:
            self.poll(watcher)
        self.assertEqual(result.exception.code, 0)
        self.assertIn("green on aaaaaaa", self.stdout.getvalue())

    def test_ready_without_upstream_bot_stays_pending(self) -> None:
        watcher = self.watcher("ready")
        self.poll(watcher)
        self.poll(watcher)
        self.assertNotIn("ready on", self.stdout.getvalue())

    def test_conflict_needs_action(self) -> None:
        self.pr["mergeStateStatus"] = "DIRTY"
        with self.assertRaises(SystemExit) as result:
            self.poll(self.watcher())
        self.assertEqual(result.exception.code, 1)

    def test_bad_pr_argument_is_rejected_before_network(self) -> None:
        result = subprocess.run([sys.executable, str(WATCHER), "not-a-pr", "--repo", "fixture/repo"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn("not a PR number", result.stdout)


if __name__ == "__main__":
    unittest.main()
