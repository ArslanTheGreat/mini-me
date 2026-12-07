"""Studio MCP playtest backend: prompt, template substitution, verdict evidence rules."""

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
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

import mcp_playtest  # noqa: E402


class McpPlaytestTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.out = self.base / "captures"
        self.place = self.base / "Game.rbxlx"
        self.place.write_text("<roblox/>", encoding="utf-8")

    def client(self, body: str, name: str = "client.py") -> str:
        path = self.base / name
        path.write_text("import json, pathlib, sys\n" + body, encoding="utf-8")
        return f"{sys.executable} {path} {{prompt_file}} {{place}} {{out}}"

    def run_cli(self, *extra: str, cmd: str | None = None) -> int:
        argv = [str(self.place), "--out", str(self.out)]
        if cmd is not None:
            argv += ["--cmd", cmd]
        argv += list(extra)
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return mcp_playtest.main(argv)

    def write_capture(self, name: str = "shot.png") -> None:
        self.out.mkdir(parents=True, exist_ok=True)
        (self.out / name).write_bytes(b"\x89PNG fake")

    def test_the_client_receives_its_paths_in_the_environment(self) -> None:
        cmd = self.client(
            "import os\n"
            "assert pathlib.Path(os.environ['LEAD_MCP_PROMPT_FILE']).is_file()\n"
            "assert os.environ['LEAD_MCP_PLACE'] == sys.argv[2]\n"
            "pathlib.Path(os.environ['LEAD_MCP_OUT'], '01-env.png').write_bytes(b'png')\n"
            "print(json.dumps({'verdict': 'pass', 'failing': [], 'notes': 'env',"
            " 'captures': ['01-env.png'], 'console_errors': []}))\n"
        )

        self.assertEqual(self.run_cli(cmd=cmd), 0)

        payload = json.loads((self.out / "review.json").read_text(encoding="utf-8"))
        self.assertEqual(payload["verdict"], "pass")

    # ------------------------------------------------------------------ verdicts
    def test_pass_with_a_real_capture_is_accepted(self) -> None:
        cmd = self.client(
            "pathlib.Path(sys.argv[3], '01-spawn.png').write_bytes(b'png')\n"
            "print(json.dumps({'verdict': 'pass', 'failing': [], 'notes': 'walked the loop',"
            " 'captures': ['01-spawn.png'], 'console_errors': []}))\n"
        )
        self.assertEqual(self.run_cli(cmd=cmd), 0)

        payload = json.loads((self.out / "review.json").read_text(encoding="utf-8"))
        self.assertEqual(payload["verdict"], "pass")
        self.assertEqual(payload["backend"], "studio-mcp")
        self.assertEqual(len(payload["captures"]), 1)
        self.assertTrue((self.out / "review-request.md").is_file())

    def test_pass_without_a_capture_needs_review(self) -> None:
        cmd = self.client(
            "print(json.dumps({'verdict': 'pass', 'failing': [], 'notes': 'looked fine',"
            " 'captures': [], 'console_errors': []}))\n"
        )
        self.assertEqual(self.run_cli(cmd=cmd), 3)
        payload = json.loads((self.out / "review.json").read_text(encoding="utf-8"))
        self.assertEqual(payload["verdict"], "needs_review")
        self.assertIn("no capture", payload["reason"])

    def test_pass_with_a_capture_outside_out_needs_review(self) -> None:
        outside = self.base / "outside.png"
        outside.write_bytes(b"png")
        cmd = self.client(
            f"print(json.dumps({{'verdict': 'pass', 'failing': [], 'notes': 'x',"
            f" 'captures': [{str(outside)!r}], 'console_errors': []}}))\n"
        )
        self.assertEqual(self.run_cli(cmd=cmd), 3)

    def test_pass_with_console_errors_needs_review(self) -> None:
        cmd = self.client(
            "pathlib.Path(sys.argv[3], 'shot.png').write_bytes(b'png')\n"
            "print(json.dumps({'verdict': 'pass', 'failing': [], 'notes': 'x',"
            " 'captures': ['shot.png'], 'console_errors': ['Workspace.X:12: attempt to index nil']}))\n"
        )
        self.assertEqual(self.run_cli(cmd=cmd), 3)

    def test_fail_with_a_failing_line_is_a_fail(self) -> None:
        cmd = self.client(
            "print(json.dumps({'verdict': 'fail', 'failing': ['first discovery does not appear'],"
            " 'notes': 'mined three nodes, no reveal', 'captures': [], 'console_errors': []}))\n"
        )
        self.assertEqual(self.run_cli(cmd=cmd), 1)
        payload = json.loads((self.out / "review.json").read_text(encoding="utf-8"))
        self.assertEqual(payload["verdict"], "fail")
        self.assertEqual(payload["failing"], ["first discovery does not appear"])

    def test_fail_without_a_failing_line_needs_review(self) -> None:
        cmd = self.client(
            "print(json.dumps({'verdict': 'fail', 'failing': [], 'notes': 'bad',"
            " 'captures': [], 'console_errors': []}))\n"
        )
        self.assertEqual(self.run_cli(cmd=cmd), 3)

    def test_the_last_json_object_wins(self) -> None:
        cmd = self.client(
            "pathlib.Path(sys.argv[3], 'shot.png').write_bytes(b'png')\n"
            "print(json.dumps({'stage': 'starting'}))\n"
            "print('still working...')\n"
            "print(json.dumps({'verdict': 'pass', 'failing': [], 'notes': 'ok',"
            " 'captures': ['shot.png'], 'console_errors': []}))\n"
        )
        self.assertEqual(self.run_cli(cmd=cmd), 0)

    # ------------------------------------------------------------------- failures
    def test_garbage_output_is_a_backend_error(self) -> None:
        cmd = self.client("print('I could not find Studio')\n")
        self.assertEqual(self.run_cli(cmd=cmd), 5)

    def test_client_exit_code_is_a_backend_error(self) -> None:
        cmd = self.client("sys.stderr.write('MCP tools unavailable'); sys.exit(4)\n")
        self.assertEqual(self.run_cli(cmd=cmd), 5)

    def test_bad_verdict_value_is_a_backend_error(self) -> None:
        cmd = self.client(
            "print(json.dumps({'verdict': 'maybe', 'failing': [], 'captures': []}))\n"
        )
        self.assertEqual(self.run_cli(cmd=cmd), 5)

    def test_timeout_kills_the_client_and_fails(self) -> None:
        cmd = self.client("import time; time.sleep(30)\n")
        self.assertEqual(self.run_cli("--timeout", "1", cmd=cmd), 5)

    def test_missing_client_command_needs_review(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("LEAD_MCP_PLAYTEST_CMD", None)
            self.assertEqual(self.run_cli(), 3)
        request = (self.out / "review-request.md").read_text(encoding="utf-8")
        self.assertIn("no MCP client configured", request)

    def test_missing_place_is_bad_input(self) -> None:
        argv = [str(self.base / "nope.rbxlx"), "--out", str(self.out), "--cmd", "true"]
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(mcp_playtest.main(argv), 2)

    def test_missing_rubric_is_bad_input(self) -> None:
        playbook = self.base / "empty-playbook.md"
        playbook.write_text("# nothing here\n", encoding="utf-8")
        argv = [
            str(self.place), "--out", str(self.out), "--cmd", "true", "--playbook", str(playbook)
        ]
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(mcp_playtest.main(argv), 2)

    # -------------------------------------------------------------------- prompt
    def test_prompt_has_rubric_place_out_and_schema(self) -> None:
        cmd = self.client(
            "pathlib.Path(sys.argv[3], 'shot.png').write_bytes(b'png')\n"
            "print(json.dumps({'verdict': 'pass', 'failing': [], 'notes': 'ok',"
            " 'captures': ['shot.png'], 'console_errors': []}))\n"
        )
        self.assertEqual(self.run_cli("--keep-prompt", cmd=cmd), 0)

        prompt = (self.out / "mcp-prompt.md").read_text(encoding="utf-8")
        self.assertIn(str(self.place), prompt)
        self.assertIn(str(self.out), prompt)
        self.assertIn("start_stop_play", prompt)
        self.assertIn("get_console_output", prompt)
        self.assertIn("screen_capture", prompt)
        self.assertIn('"verdict": "pass" or "fail"', prompt)
        rubric_line = mcp_playtest.load_rubric(mcp_playtest.DEFAULT_PLAYBOOK)[0]
        self.assertIn(rubric_line, prompt)

    def test_template_placeholders_are_substituted(self) -> None:
        cmd = self.client(
            "pathlib.Path(sys.argv[3], 'argv.json').write_text(json.dumps(sys.argv))\n"
            "pathlib.Path(sys.argv[3], 'shot.png').write_bytes(b'png')\n"
            "print(json.dumps({'verdict': 'pass', 'failing': [], 'notes': 'ok',"
            " 'captures': ['shot.png'], 'console_errors': []}))\n"
        )
        self.assertEqual(self.run_cli("--keep-prompt", cmd=cmd), 0)

        # The child sees: script, prompt file, place, out directory.
        argv = json.loads((self.out / "argv.json").read_text(encoding="utf-8"))
        self.assertEqual(argv[1], str(self.out / "mcp-prompt.md"))
        self.assertEqual(argv[2], str(self.place))
        self.assertEqual(argv[3], str(self.out))
        self.assertFalse(any("{" in part for part in argv), argv)

    def test_prompt_is_removed_when_not_kept(self) -> None:
        cmd = self.client(
            "pathlib.Path(sys.argv[3], 'shot.png').write_bytes(b'png')\n"
            "print(json.dumps({'verdict': 'pass', 'failing': [], 'notes': 'ok',"
            " 'captures': ['shot.png'], 'console_errors': []}))\n"
        )
        self.assertEqual(self.run_cli(cmd=cmd), 0)
        leftovers = [p.name for p in self.out.glob("mcp-playtest-*.md")]
        self.assertEqual(leftovers, [])


if __name__ == "__main__":
    unittest.main()
