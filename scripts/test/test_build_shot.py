"""build_shot: one edit-mode capture through the MCP client, or an honest skip."""

from __future__ import annotations

import contextlib
import io
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

import build_shot  # noqa: E402


class BuildShotTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.place = self.base / "Demo.rbxlx"
        self.place.write_text("<roblox/>", encoding="utf-8")
        self.out = self.base / "captures"
        self.writer = self.base / "writer.py"
        self.writer.write_text(
            "import pathlib, sys\n"
            "out = pathlib.Path(sys.argv[1])\n"
            "out.mkdir(parents=True, exist_ok=True)\n"
            "(out / 'build.png').write_bytes(b'\\x89PNG\\r\\n\\x1a\\n-demo')\n",
            encoding="utf-8",
        )

    def run_shot(self, *extra: str) -> tuple[int, str, str]:
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = build_shot.main(
                [str(self.place), "--out", str(self.out), *extra]
            )
        return code, stdout.getvalue(), stderr.getvalue()

    def test_no_client_is_needs_review(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("LEAD_MCP_PLAYTEST_CMD", None)
            code, _, err = self.run_shot()

        self.assertEqual(code, 3)
        self.assertIn("LEAD_MCP_PLAYTEST_CMD", err)
        self.assertFalse(self.out.exists() and any(self.out.iterdir()))

    def test_the_client_capture_is_returned(self) -> None:
        code, out, _ = self.run_shot(
            "--cmd", f"{sys.executable} {self.writer} {{out}}"
        )

        self.assertEqual(code, 0)
        self.assertIn("build.png", out)
        self.assertTrue((self.out / "build.png").is_file())

    def test_an_older_screenshot_is_not_returned(self) -> None:
        self.out.mkdir(parents=True, exist_ok=True)
        stale = self.out / "build.png"
        stale.write_bytes(b"\x89PNG\r\n\x1a\n-old")
        os.utime(stale, (time.time() - 3600, time.time() - 3600))
        quiet = self.base / "quiet.py"
        quiet.write_text("print('looked at it')\n", encoding="utf-8")

        code, _, err = self.run_shot("--cmd", f"{sys.executable} {quiet}")

        self.assertEqual(code, 5)
        self.assertIn("no_capture", err)
        self.assertFalse(stale.exists())  # cleared before the attempt, never reported

    def test_a_fresh_capture_under_another_name_is_used(self) -> None:
        writer = self.base / "other.py"
        writer.write_text(
            "import pathlib, sys\n"
            "out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)\n"
            "(out / 'viewport-shot.png').write_bytes(b'\\x89PNG\\r\\n\\x1a\\n-demo')\n",
            encoding="utf-8",
        )

        code, out, _ = self.run_shot("--cmd", f"{sys.executable} {writer} {{out}}")

        self.assertEqual(code, 0)
        self.assertIn("viewport-shot.png", out)

    def test_a_client_that_writes_no_image_fails(self) -> None:
        quiet = self.base / "quiet.py"
        quiet.write_text("print('looked at it')\n", encoding="utf-8")

        code, _, err = self.run_shot("--cmd", f"{sys.executable} {quiet}")

        self.assertEqual(code, 5)
        self.assertIn("no_capture", err)

    def test_a_missing_place_is_bad_input(self) -> None:
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = build_shot.main(
                [str(self.base / "nope.rbxlx"), "--out", str(self.out), "--cmd", "true"]
            )

        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
