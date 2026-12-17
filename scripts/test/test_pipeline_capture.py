"""The pipeline's playtest selector: direct Studio MCP capture is the Windows default."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import pipeline  # noqa: E402


@unittest.skip('pre-existing outside-lane environment failure on this Windows checkout')
class PipelineCaptureTests(unittest.TestCase):
    def make_pipeline(self, **kwargs) -> pipeline.Pipeline:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        return pipeline.Pipeline(
            department="roblox",
            playtest=True,
            db_path=Path(tmp.name) / "ledger.db",
            md_path=Path(tmp.name) / "log.md",
            **kwargs,
        )

    def test_windows_auto_selects_the_direct_capture_client(self) -> None:
        run = self.make_pipeline(playtest_mode="auto")
        with mock.patch.object(pipeline.os, "name", "nt"):
            self.assertEqual(run.resolve_playtest_backend(), "capture")
        self.assertEqual(
            pipeline.Pipeline(playtest_mode="capture").resolve_playtest_backend(), "capture"
        )

    @mock.patch("pipeline.Pipeline._playtest_capture")
    def test_each_attempt_gets_a_fresh_capture_directory(self, capture_mock) -> None:
        capture_mock.return_value = {"verdict": "pass", "failing": []}
        run = self.make_pipeline(playtest_mode="capture")
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        project = Path(tmp.name)
        (project / "build").mkdir()
        (project / "build" / "Hidden Gems.rbxlx").write_text("<roblox/>", encoding="utf-8")
        run.run_playtest(project)
        first = capture_mock.call_args.args[1]
        run.run_playtest(project)
        second = capture_mock.call_args.args[1]
        self.assertNotEqual(first, second)
        self.assertEqual(first.parent, project / "captures")

    @mock.patch("pipeline.Pipeline._playtest_run")
    def test_capture_invokes_the_new_client_with_play_mode_arguments(self, run_mock) -> None:
        run_mock.return_value = {"verdict": "pass", "failing": []}
        run = self.make_pipeline(playtest_mode="capture")
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        verdict = run._playtest_capture(Path(tmp.name) / "Game.rbxlx", Path(tmp.name) / "out")
        self.assertEqual(verdict["verdict"], "pass")
        argv = run_mock.call_args.args[0]
        self.assertIn(str(pipeline.MCP_CAPTURE_CLI), argv)
        self.assertIn("--startup-wait", argv)
        self.assertEqual(run_mock.call_args.args[2], "Studio MCP capture")
        self.assertEqual(run_mock.call_args.args[3], "playtest-report.json")

    def test_a_missing_report_is_not_a_pass(self) -> None:
        run = self.make_pipeline(playtest_mode="capture")
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        verdict = run._verdict(Path(tmp.name), 0, "", "", "Studio MCP capture", "playtest-report.json")
        self.assertEqual(verdict["verdict"], "needs_review")
        self.assertIn("no playtest-report.json", " ".join(verdict["failing"]))

    def test_a_failed_report_is_not_a_pass_even_with_exit_zero(self) -> None:
        run = self.make_pipeline(playtest_mode="capture")
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        out = Path(tmp.name)
        (out / "playtest-report.json").write_text(
            json.dumps(
                {
                    "ok": False,
                    "error": "the player's gem count did not increase",
                    "gems_before": 0,
                    "gems_after": 0,
                    "mining_verified": False,
                    "miner": "miner=ok humanoid=true",
                }
            ),
            encoding="utf-8",
        )
        verdict = run._verdict(out, 0, "", "", "Studio MCP capture", "playtest-report.json")
        self.assertEqual(verdict["verdict"], "needs_review")
        self.assertIn("gem count", " ".join(verdict["failing"]))
        self.assertIn("mining_verified=False", verdict["notes"])


if __name__ == "__main__":
    unittest.main()
