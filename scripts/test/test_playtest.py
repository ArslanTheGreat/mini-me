"""Playtest harness: capture review behaviour and launcher well-formedness.

The PowerShell launcher and the Luau harness need Windows and Roblox Studio, so they are
only checked for structure here. review_captures.py is exercised end to end with synthetic
recordings and a fake vision backend.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
PLAYTEST = ROOT / "scripts" / "playtest"
sys.path.insert(0, str(PLAYTEST))

import review_captures as rc  # noqa: E402

PLAYBOOK = """# Test Playbook

## Done Means

All of the following must be true.

- [ ] The core loop completes in under 45 seconds.
- [ ] A first gem is discovered within 60 seconds and can be assigned
      to a deposit from the inventory.
- [ ] No P0/P1 defects are visible.

## Next Section

- [ ] This line is outside Done Means and must not be part of the rubric.
"""


class PlaytestReviewTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.playbook = self.base / "playbook.md"
        self.playbook.write_text(PLAYBOOK, encoding="utf-8")
        self.out = self.base / "run"
        (self.out / "frames").mkdir(parents=True)
        (self.out / "playtest.mp4").write_bytes(b"\x00" * 256)
        self.frames = []
        for index in range(1, 4):
            frame = self.out / "frames" / f"frame_{index:03d}.png"
            frame.write_bytes(b"\x89PNG\r\n\x1a\n" + bytes([index]))
            self.frames.append(frame)
        self.manifest = self.out / "manifest.json"
        self.write_manifest()

    def write_manifest(self, **overrides) -> None:
        data = {
            "place": {"path": "build/hidden-gems.rbxlx", "sha256": "abc123", "bytes": 10},
            "harness": {"kind": "run-in-roblox", "result": "PASS", "exitCode": 0},
            "recording": {"video": "playtest.mp4", "fps": 30, "seconds": 120},
            "frames": {
                "everySeconds": 5,
                "files": [f"frames/{frame.name}" for frame in self.frames],
            },
            "logs": {"excerpt": ["[1.0] PASS data model loaded"]},
        }
        data.update(overrides)
        self.manifest.write_text(json.dumps(data), encoding="utf-8")

    def run_review(self, *extra: str) -> tuple[int, str, str]:
        argv = ["--playbook", str(self.playbook), *extra, str(self.manifest)]
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = rc.main(argv)
        return code, out.getvalue(), err.getvalue()

    def backend(self, body: str, name: str = "backend.py") -> str:
        path = self.base / name
        path.write_text(body, encoding="utf-8")
        return path

    # ------------------------------------------------------------------- inputs
    def test_no_backend_writes_the_request_and_exits_3(self) -> None:
        with mock.patch.dict(os.environ, {"LEAD_VISION_CMD": ""}):
            code, out, err = self.run_review()
        self.assertEqual(code, rc.EXIT_NEEDS_REVIEW)
        self.assertIn("needs visual review:", out)
        request = (self.out / "review-request.md").read_text(encoding="utf-8")
        self.assertIn("core loop completes in under 45 seconds", request)
        # The wrapped rubric line is joined back together.
        self.assertIn("assigned to a deposit from the inventory", request)
        self.assertNotIn("outside Done Means", request)
        for frame in self.frames:
            self.assertIn(frame.name, request)
        self.assertIn("Return JSON only", request)
        self.assertFalse((self.out / "review.json").exists())
        self.assertIn("LEAD_VISION_CMD", err)

    def test_missing_video_is_a_bad_input(self) -> None:
        (self.out / "playtest.mp4").unlink()
        with mock.patch.dict(os.environ, {"LEAD_VISION_CMD": ""}):
            code, _, err = self.run_review()
        self.assertEqual(code, rc.EXIT_BAD_INPUT)
        self.assertIn("no_video", err)
        self.assertFalse((self.out / "review-request.md").exists())

    def test_missing_frame_is_a_bad_input(self) -> None:
        self.frames[1].unlink()
        with mock.patch.dict(os.environ, {"LEAD_VISION_CMD": ""}):
            code, _, err = self.run_review()
        self.assertEqual(code, rc.EXIT_BAD_INPUT)
        self.assertIn("no_frame", err)

    def test_manifest_without_place_hash_is_rejected(self) -> None:
        self.write_manifest(place={"path": "x"})
        with mock.patch.dict(os.environ, {"LEAD_VISION_CMD": ""}):
            code, _, err = self.run_review()
        self.assertEqual(code, rc.EXIT_BAD_INPUT)
        self.assertIn("place.sha256", err)

    def test_broken_json_is_rejected(self) -> None:
        self.manifest.write_text("{not json", encoding="utf-8")
        with mock.patch.dict(os.environ, {"LEAD_VISION_CMD": ""}):
            code, _, err = self.run_review()
        self.assertEqual(code, rc.EXIT_BAD_INPUT)
        self.assertIn("bad_manifest", err)

    def test_playbook_without_rubric_is_rejected(self) -> None:
        self.playbook.write_text("# Nothing here\n", encoding="utf-8")
        with mock.patch.dict(os.environ, {"LEAD_VISION_CMD": ""}):
            code, _, err = self.run_review()
        self.assertEqual(code, rc.EXIT_BAD_INPUT)
        self.assertIn("no_rubric", err)

    # ------------------------------------------------------------------ backend
    def test_backend_pass_is_re_emitted_and_saved(self) -> None:
        script = self.backend(
            "import json, sys\n"
            "print(json.dumps({'verdict': 'pass', 'failing': [], "
            "'notes': 'saw %d frames' % (len(sys.argv) - 2)}))\n"
        )
        command = f"{sys.executable} {script} {{prompt_file}} {{images}}"
        with mock.patch.dict(os.environ, {"LEAD_VISION_CMD": command}):
            code, out, _ = self.run_review()
        self.assertEqual(code, rc.EXIT_PASS)
        payload = json.loads(out)
        self.assertEqual(payload["verdict"], "pass")
        self.assertEqual(payload["notes"], "saw 3 frames")
        saved = json.loads((self.out / "review.json").read_text(encoding="utf-8"))
        self.assertEqual(saved["verdict"], "pass")
        self.assertEqual(len(saved["frames"]), 3)

    def test_backend_fail_is_reported_with_failing_lines(self) -> None:
        script = self.backend(
            "import json\n"
            "print(json.dumps({'verdict': 'fail', "
            "'failing': ['first gem not visible in frame_002.png'], 'notes': 'halo'}))\n",
            name="fail_backend.py",
        )
        command = f"{sys.executable} {script} {{prompt_file}}"
        with mock.patch.dict(os.environ, {"LEAD_VISION_CMD": command}):
            code, out, _ = self.run_review()
        self.assertEqual(code, rc.EXIT_FAIL)
        payload = json.loads(out)
        self.assertEqual(payload["failing"], ["first gem not visible in frame_002.png"])
        self.assertEqual(payload["verdict"], "fail")

    def test_backend_without_json_is_an_error_not_a_verdict(self) -> None:
        script = self.backend("print('looks fine to me')\n", name="vague.py")
        command = f"{sys.executable} {script} {{prompt_file}}"
        with mock.patch.dict(os.environ, {"LEAD_VISION_CMD": command}):
            code, _, err = self.run_review()
        self.assertEqual(code, rc.EXIT_BACKEND)
        self.assertIn("backend_error", err)
        self.assertFalse((self.out / "review.json").exists())

    def test_backend_with_bad_verdict_value_is_an_error(self) -> None:
        script = self.backend(
            "import json\nprint(json.dumps({'verdict': 'maybe'}))\n", name="maybe.py"
        )
        command = f"{sys.executable} {script} {{prompt_file}}"
        with mock.patch.dict(os.environ, {"LEAD_VISION_CMD": command}):
            code, _, err = self.run_review()
        self.assertEqual(code, rc.EXIT_BACKEND)
        self.assertIn("verdict must be pass or fail", err)

    def test_missing_backend_command_is_an_error(self) -> None:
        with mock.patch.dict(os.environ, {"LEAD_VISION_CMD": "/nonexistent/vision {prompt_file}"}):
            code, _, err = self.run_review()
        self.assertEqual(code, rc.EXIT_BACKEND)
        self.assertIn("vision command not found", err)

    def test_frame_limit_samples_evenly(self) -> None:
        with mock.patch.dict(os.environ, {"LEAD_VISION_CMD": ""}):
            code, _, _ = self.run_review("--max-frames", "2")
        self.assertEqual(code, rc.EXIT_NEEDS_REVIEW)
        request = (self.out / "review-request.md").read_text(encoding="utf-8")
        self.assertIn("frame_001.png", request)
        self.assertIn("frame_003.png", request)


class LauncherStructureTests(unittest.TestCase):
    """Checks that need no Windows: the files are complete and say what they must."""

    def test_powershell_launcher_is_complete(self) -> None:
        text = (PLAYTEST / "run_playtest.ps1").read_text(encoding="utf-8")
        for marker in (
            "[CmdletBinding(SupportsShouldProcess = $true)]",
            "WhatIfPreference",
            "-WhatIf",
            "[string]$PlacePath",
            "[int]$Minutes = 3",
            "[int]$FrameSeconds = 5",
            "-f', 'gdigrab",
            "libx264",
            "manifest.json",
            "LEAD_SMOKE_RESULT",
            "ConvertTo-Json",
            "run-in-roblox",
        ):
            self.assertIn(marker, text, marker)
        self.assertNotIn("TODO", text)
        self.assertNotIn("PLACEHOLDER", text)

    def test_luau_harness_is_complete(self) -> None:
        text = (PLAYTEST / "StudioSmokeTest.server.luau").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("--!strict"), "harness must be strict Luau")
        for marker in (
            'CollectionService:GetTagged(CHECKPOINT_TAG)',
            "RunService:Run()",
            "CaptureService",
            "pcall",
            "task.wait",
            "Humanoid",
            "LEAD_SMOKE_RESULT: PASS",
            "LEAD_SMOKE_RESULT: FAIL",
        ):
            self.assertIn(marker, text, marker)
        self.assertNotIn("TODO", text)

    def test_readme_states_the_windows_caveat(self) -> None:
        text = (PLAYTEST / "README.md").read_text(encoding="utf-8")
        self.assertIn("Not verified on Windows yet", text)
        self.assertIn("run_playtest.ps1", text)
        self.assertIn("review_captures.py", text)
        self.assertIn("needs visual review", text)


if __name__ == "__main__":
    unittest.main()
