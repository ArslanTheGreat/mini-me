"""The bridge must save the place, and `preview` must build the Edit world before it saves.

The world is created by Boot only when a server runs. A fresh place therefore shows the old
StaticMap until someone builds the world in Edit and saves the place. These tests drive the
real CLI against a fake HTTP bridge, so the call order and the Edit data model are checked
without Studio.
"""

from __future__ import annotations

import base64
import json
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

import mcp_http_bridge as bridge  # noqa: E402

PNG = base64.b64encode(
    b"\x89PNG\r\n\x1a\n"
    b"\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00"
    b"\x1f\x15\xc4\x89\x00\x00\x00\rIDATx\x9cc\xf8\xcf\xc0\xf0\x1f\x00\x05\x00\x01"
    b"\xff\x89\x99=\x1d\x00\x00\x00\x00IEND\xaeB`\x82"
).decode()


def text(value: str) -> dict:
    return {"content": [{"type": "text", "text": value}]}


class FakeBridge:
    """A tiny JSON-RPC bridge that records every tool call."""

    def __init__(self, partial: bool = False) -> None:
        self.calls: list[tuple[str, dict]] = []
        self.partial = partial
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), self._handler())
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)

    @property
    def url(self) -> str:
        return f"http://127.0.0.1:{self.server.server_address[1]}"

    def start(self) -> None:
        self.thread.start()

    def stop(self) -> None:
        self.server.shutdown()
        self.server.server_close()

    def _handler(self):
        fake = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, fmt, *args):  # noqa: A003
                pass

            def do_POST(self):  # noqa: N802
                length = int(self.headers.get("Content-Length") or 0)
                message = json.loads(self.rfile.read(length) or b"{}")
                name = str((message.get("params") or {}).get("name", ""))
                arguments = (message.get("params") or {}).get("arguments") or {}
                fake.calls.append((name, arguments))
                result = fake.result(name, arguments)
                body = json.dumps(
                    {"jsonrpc": "2.0", "id": message.get("id"), "result": result}
                ).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

        return Handler

    def result(self, name: str, arguments: dict) -> dict:
        if name == "list_roblox_studios":
            return text(json.dumps({"studios": [{"id": "studio-1", "name": "Hidden Gems test"}]}))
        if name == "start_stop_play":
            return text("ok")
        if name == "execute_luau":
            code = str(arguments.get("code", ""))
            if "camera" in code:
                return text("camera=ok")
            if "static=%d hidden=%s" in code:
                return text("static=1234 hidden=false")
            if self.partial:
                return text("partial:world=5")
            return text("world=1234 static=renamed version=58")
        if name == "screen_capture":
            return {"content": [{"type": "image", "data": PNG, "mimeType": "image/png"}]}
        if name == "save_place":
            return text("saved")
        if name == "get_console_output":
            return text("")
        return text("ok")


class BridgeSaveTests(unittest.TestCase):
    def test_save_place_is_not_blocked(self) -> None:
        class Client:
            def __init__(self) -> None:
                self.called: list[str] = []

            def call_tool(self, name: str, arguments: dict) -> dict:
                self.called.append(name)
                return text("saved")

        client = Client()
        instance = bridge.Bridge(client, "token")
        result = instance.handle("tools/call", {"name": "save_place", "arguments": {}})
        self.assertEqual(client.called, ["save_place"])
        self.assertEqual(result["content"][0]["text"], "saved")


class PreviewCommandTests(unittest.TestCase):
    def setUp(self) -> None:
        self.fake = FakeBridge()
        self.fake.start()
        self.addCleanup(self.fake.stop)
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def run_preview(self, *extra: str) -> int:
        return bridge.main(
            [
                "preview",
                "--url",
                self.fake.url,
                "--token",
                "token",
                "--out",
                self.tmp.name,
                "--settle",
                "0",
                "--gap",
                "0",
                *extra,
            ]
        )

    def test_preview_builds_in_edit_captures_and_saves(self) -> None:
        code = self.run_preview()
        self.assertEqual(code, 0)
        names = [name for name, _ in self.fake.calls]
        self.assertEqual(
            names,
            [
                "list_roblox_studios",
                "start_stop_play",
                "execute_luau",
                "execute_luau",
                "screen_capture",
                "execute_luau",
                "screen_capture",
                "save_place",
                "execute_luau",
                "get_console_output",
            ],
        )
        edit_calls = [
            arguments
            for name, arguments in self.fake.calls
            if name == "execute_luau"
        ]
        self.assertTrue(edit_calls)
        self.assertTrue(all(call["datamodel_type"] == "Edit" for call in edit_calls))
        report = json.loads((Path(self.tmp.name) / "preview-report.json").read_text())
        self.assertTrue(report["ok"])
        self.assertEqual(report["save"], "ok")
        self.assertEqual(report["verify"], "static=1234 hidden=false")
        self.assertEqual(len(report["shots"]), 2)
        for shot in report["shots"]:
            self.assertTrue(Path(shot["files"][0]).is_file())

    def test_no_save_builds_and_captures_only(self) -> None:
        code = self.run_preview("--no-save")
        self.assertEqual(code, 0)
        names = [name for name, _ in self.fake.calls]
        self.assertNotIn("save_place", names)
        report = json.loads((Path(self.tmp.name) / "preview-report.json").read_text())
        self.assertTrue(report["ok"])
        self.assertIsNone(report["save"])

    def test_partial_build_is_not_saved(self) -> None:
        self.fake.partial = True
        code = self.run_preview()
        self.assertEqual(code, 2)
        names = [name for name, _ in self.fake.calls]
        self.assertNotIn("save_place", names)
        report = json.loads((Path(self.tmp.name) / "preview-report.json").read_text())
        self.assertFalse(report["ok"])
        self.assertIn("partial:world=5", report["error"])


if __name__ == "__main__":
    unittest.main()
