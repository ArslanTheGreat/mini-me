"""Tests for the routine docs/feed upkeep command."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import maintain  # noqa: E402


def _fixture(root: Path) -> None:
    project = root / "projects" / "hidden-gems"
    (project / "src" / "server").mkdir(parents=True)
    (root / "docs").mkdir()
    (root / "playbooks").mkdir()
    (project / "README.md").write_text("# Hidden Gems\n", encoding="utf-8")
    (project / "src" / "server" / "Boot.luau").write_text(
        "local BUILD_VERSION = 52\n", encoding="utf-8"
    )
    payload = {
        "project": "Hidden Gems",
        "tagline": "A mining adventure.",
        "build_version": 52,
        "place_version": 62,
        "updated": "2026-12-08T00:00:00Z",
        "features": [{"title": "A feature", "detail": "A detail."}],
        "nature": [{"title": "A place", "detail": "A detail."}],
        "checks": ["10 Python tests passed."],
        "not_proven": ["No viewport."],
        "source_hash": maintain.source_hash(root),
    }
    payload["content_hash"] = maintain.content_hash(payload)
    (project / "progress.json").write_text(
        json.dumps(payload), encoding="utf-8"
    )
    (root / "README.md").write_text(
        "# Project\n\n# 10 tests, stdlib only\n", encoding="utf-8"
    )


class MaintainTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        _fixture(self.root)

    def test_parse_test_count_uses_the_last_ran_line(self) -> None:
        output = "Ran 3 tests in 0.1s\nRan 441 tests in 5.2s\n"
        self.assertEqual(maintain.parse_test_count(output), 441)

    def test_update_counts_changes_both_mirrors(self) -> None:
        changed = maintain.update_counts(self.root, 441)

        self.assertIn("README.md", changed)
        self.assertIn(
            "441 Python tests",
            (self.root / "projects" / "hidden-gems" / "progress.json").read_text(),
        )
        self.assertIn(
            "# 441 tests, stdlib only", (self.root / "README.md").read_text()
        )

    def test_update_counts_leaves_an_old_feature_line_alone(self) -> None:
        # The owner's rule: only the line this tool owns moves. A feature line is history.
        feed = self.root / "projects" / "hidden-gems" / "progress.json"
        payload = json.loads(feed.read_text())
        payload["features"].append(
            {"title": "An old feature", "detail": "It held 7 Python tests when it landed."}
        )
        feed.write_text(json.dumps(payload), encoding="utf-8")

        maintain.update_counts(self.root, 441)

        text = feed.read_text()
        self.assertIn("It held 7 Python tests when it landed.", text)
        self.assertIn("441 Python tests", text)
        self.assertNotIn("10 Python tests", text)

    def test_update_counts_rewrites_only_the_check_line_it_owns(self) -> None:
        feed = self.root / "projects" / "hidden-gems" / "progress.json"
        payload = json.loads(feed.read_text())
        payload["checks"].append("Pass 90: 9 Python tests passed, no more.")
        feed.write_text(json.dumps(payload), encoding="utf-8")

        maintain.update_counts(self.root, 441)

        text = feed.read_text()
        self.assertIn("Pass 90: 9 Python tests passed, no more.", text)
        self.assertIn("441 Python tests passed.", text)

    def test_update_counts_refuses_a_missing_mirror_before_writing(self) -> None:
        (self.root / "README.md").write_text("# Project\n", encoding="utf-8")

        with self.assertRaises(maintain.MaintainError):
            maintain.update_counts(self.root, 441)

        self.assertIn(
            "10 Python tests",
            (self.root / "projects" / "hidden-gems" / "progress.json").read_text(),
        )

    def test_check_reports_count_drift(self) -> None:
        (self.root / "README.md").write_text(
            "# Project\n\n# 9 tests, stdlib only\n", encoding="utf-8"
        )

        errors = maintain.check_root(self.root)

        self.assertTrue(any("test count drift" in error for error in errors))

    def test_check_reports_an_unacknowledged_source_change(self) -> None:
        source = self.root / "projects" / "hidden-gems" / "src" / "server" / "Boot.luau"
        source.write_text("local BUILD_VERSION = 52\nlocal changed = true\n", encoding="utf-8")

        errors = maintain.check_root(self.root)

        self.assertTrue(any("source changed" in error for error in errors))
        with self.assertRaises(maintain.MaintainError):
            maintain.ack_source(self.root)

        feed = self.root / "projects" / "hidden-gems" / "progress.json"
        payload = json.loads(feed.read_text())
        payload["features"][0]["detail"] = "A changed detail."
        feed.write_text(json.dumps(payload), encoding="utf-8")
        maintain.ack_source(self.root)
        self.assertEqual(maintain.check_root(self.root), [])

    def test_source_hash_ignores_blender_autosaves(self) -> None:
        assets = self.root / "projects" / "hidden-gems" / "assets"
        assets.mkdir(parents=True, exist_ok=True)
        (assets / "pickaxe.blend").write_bytes(b"authored blend")
        before = maintain.source_hash(self.root)
        (assets / "pickaxe.blend1").write_bytes(b"local autosave")
        self.assertEqual(before, maintain.source_hash(self.root))
        (assets / "pickaxe.blend").write_bytes(b"edited blend")
        self.assertNotEqual(before, maintain.source_hash(self.root))

    def test_source_hash_detects_a_new_nature_asset(self) -> None:
        assets = self.root / "projects" / "hidden-gems" / "assets"
        assets.mkdir(parents=True)
        before = maintain.source_hash(self.root)
        (assets / "new-tree.glb").write_bytes(b"not a real model")
        self.assertNotEqual(before, maintain.source_hash(self.root))

    def test_listener_health_rejects_a_stopped_or_stale_heartbeat(self) -> None:
        heartbeat = self.root / "state" / "discord" / "heartbeat.json"
        heartbeat.parent.mkdir(parents=True)
        heartbeat.write_text(
            json.dumps({"state": "stopped", "pid": 0, "ts": "2026-12-08T00:00:00Z"}),
            encoding="utf-8",
        )
        self.assertIn("not running", maintain.listener_health(self.root))

    def test_check_reports_a_stale_count_even_when_mirrors_agree(self) -> None:
        errors = maintain.check_root(self.root, expected_tests=11)

        self.assertTrue(any("test count stale" in error for error in errors))

    def test_check_reports_a_broken_reference_style_link(self) -> None:
        (self.root / "docs" / "notes.md").write_text(
            "# Notes\n\n[missing][target]\n\n[target]: does-not-exist.md\n",
            encoding="utf-8",
        )

        errors = maintain.check_root(self.root)

        self.assertTrue(any("missing local link" in error for error in errors))

    def test_check_reports_a_broken_local_link(self) -> None:
        (self.root / "docs" / "notes.md").write_text(
            "# Notes\n\n[missing](does-not-exist.md)\n", encoding="utf-8"
        )

        errors = maintain.check_root(self.root)

        self.assertTrue(any("missing local link" in error for error in errors))

    def test_check_accepts_the_aligned_fixture(self) -> None:
        self.assertEqual(maintain.check_root(self.root), [])


if __name__ == "__main__":
    unittest.main()
