"""The stdio Studio MCP client: handshake, tool sequence, input schema and saved images.

There is no Studio on this Linux runner, so the transport is exercised against a small fake
server that speaks the same JSON-RPC shape. The production path is still the real
``%LOCALAPPDATA%\\Roblox\\mcp.bat``; the fake only proves our client's framing and control flow.
"""

from __future__ import annotations

import base64
import json
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

import studio_mcp_capture as capture  # noqa: E402

PNG = base64.b64encode(
    b"\x89PNG\r\n\x1a\n"
    b"\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00"
    b"\x1f\x15\xc4\x89\x00\x00\x00\rIDATx\x9cc\xf8\xcf\xc0\xf0\x1f\x00\x05\x00\x01"
    b"\xff\x89\x99=\x1d\x00\x00\x00\x00IEND\xaeB`\x82"
).decode()


FAKE_SERVER = textwrap.dedent(
    """
    import json
    import sys

    state = {"started": False, "mined": False}

    TOOLS = [
        {"name": "list_roblox_studios", "inputSchema": {"properties": {}}},
        {"name": "get_studio_state", "inputSchema": {"properties": {"studio_id": {}}}},
        {"name": "start_stop_play", "inputSchema": {"properties": {"is_start": {}, "studio_id": {}}}},
        {"name": "execute_luau", "inputSchema": {"properties": {"code": {}, "datamodel_type": {}, "studio_id": {}}}},
        {"name": "character_navigation", "inputSchema": {"properties": {"x": {}, "y": {}, "z": {}, "speed_multiplier": {}, "datamodel_type": {}, "studio_id": {}}}},
        {"name": "user_keyboard_input", "inputSchema": {"properties": {"actions": {"items": {"properties": {"action": {}, "key_code": {}, "wait_time": {}}}}, "datamodel_type": {}, "studio_id": {}}}},
        {"name": "user_mouse_input", "inputSchema": {"properties": {"actions": {"items": {"properties": {"action": {}, "x": {}, "y": {}, "button": {}, "wait_time": {}}}}, "datamodel_type": {}, "studio_id": {}}}},
        {"name": "screen_capture", "inputSchema": {"properties": {"capture_id": {}, "studio_id": {}}}},
        {"name": "get_console_output", "inputSchema": {"properties": {"studio_id": {}}}},
    ]

    def text(value):
        return {"content": [{"type": "text", "text": value}]}

    def handle(message):
        method = message.get("method")
        rid = message.get("id")
        params = message.get("params") or {}
        if method == "initialize":
            return {"jsonrpc": "2.0", "id": rid, "result": {"protocolVersion": "2024-11-05", "capabilities": {}}}
        if method == "notifications/initialized":
            return None
        if method == "tools/list":
            return {"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}}
        if method != "tools/call":
            return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": "unknown"}}
        name = params.get("name")
        args = params.get("arguments") or {}
        if name == "list_roblox_studios":
            return {"jsonrpc": "2.0", "id": rid, "result": text(json.dumps({"studios": [{"id": "studio-1", "name": "Hidden Gems test"}]}))}
        if name == "get_studio_state":
            return {"jsonrpc": "2.0", "id": rid, "result": text("play_state=" + ("Play" if state["started"] else "Edit"))}
        if name == "start_stop_play":
            state["started"] = bool(args.get("is_start"))
            if not state["started"]:
                state["mined"] = False
            return {"jsonrpc": "2.0", "id": rid, "result": text("ok")}
        if name == "character_navigation":
            return {"jsonrpc": "2.0", "id": rid, "result": text("arrived")}
        if name == "user_keyboard_input":
            state["mined"] = True
            return {"jsonrpc": "2.0", "id": rid, "result": text("keys sent")}
        if name == "user_mouse_input":
            state["mined"] = True
            return {"jsonrpc": "2.0", "id": rid, "result": text("clicked")}
        if name == "execute_luau":
            code = str(args.get("code", ""))
            if "character=ok" in code:
                return {"jsonrpc": "2.0", "id": rid, "result": text("character=ok pos=4.0,3.0,6.0 pickaxe=true")}
            if "miner=ok" in code:
                return {"jsonrpc": "2.0", "id": rid, "result": text("miner=ok humanoid=true pos=7.0,3.0,8.0")}
            if "gems=" in code:
                gems = 5 if state["mined"] else 0
                return {"jsonrpc": "2.0", "id": rid, "result": text("gems=%d collection=%d last=none" % (gems, 1 if state["mined"] else 0))}
            if "EquipTool" in code:
                return {"jsonrpc": "2.0", "id": rid, "result": text("equipped=Pickaxe")}
            return {"jsonrpc": "2.0", "id": rid, "result": text("noop")}
        if name == "screen_capture":
            return {"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "image", "data": "%PNG%", "mimeType": "image/png"}]}}
        if name == "get_console_output":
            return {"jsonrpc": "2.0", "id": rid, "result": text("[Mica] strikes the Common vein")}
        return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": "unknown tool"}}

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        message = json.loads(line)
        reply = handle(message)
        if reply is not None:
            print(json.dumps(reply), flush=True)
    """
).replace("%PNG%", PNG)


class StudioMcpCaptureTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.out = self.base / "captures"
        self.fake = self.base / "fake_mcp.py"
        self.fake.write_text(FAKE_SERVER, encoding="utf-8")

    def test_handshake_walks_mines_and_saves_screenshots(self) -> None:
        code = capture.main(
            [
                "--place",
                str(self.base / "Hidden Gems.rbxlx"),
                "--out",
                str(self.out),
                "--mcp-cmd",
                f"{sys.executable} {self.fake}",
                "--timeout",
                "8",
                "--startup-wait",
                "0",
            ]
        )
        self.assertEqual(code, capture.EXIT_PASS)
        report = json.loads((self.out / "playtest-report.json").read_text(encoding="utf-8"))
        self.assertTrue(report["ok"])
        self.assertTrue(report["mining_verified"])
        self.assertTrue(report["equipped_ok"])
        self.assertTrue(report["miner_ok"])
        self.assertEqual(report["studio_id"], "studio-1")
        self.assertEqual(report["gems_before"], 0)
        self.assertEqual(report["gems_after"], 5)
        self.assertEqual(len(report["captures"]), 3)
        for path in report["captures"]:
            self.assertTrue(Path(path).is_file())
            self.assertTrue(Path(path).read_bytes().startswith(capture.PNG_MAGIC))
        steps = {row["step"]: row for row in report["steps"]}
        self.assertTrue(steps["walk_1"]["ok"])
        self.assertTrue(steps["mine_hold_e"]["ok"])
        self.assertEqual(steps["status_before"]["result"], "gems=0 collection=0 last=none")

    def test_a_non_image_payload_is_not_saved_as_a_capture(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        result = {
            "content": [
                {"type": "image", "data": "bm90IGFuIGltYWdl", "mimeType": "image/png"}
            ]
        }
        self.assertEqual(capture.save_capture(result, Path(tmp.name), "fake"), [])

    def test_a_different_open_place_is_rejected_unless_overridden(self) -> None:
        rows = [{"id": "studio-1", "name": "Some Other Game"}]
        with self.assertRaises(capture.MCPError):
            capture.choose_studio(rows, "", "/tmp/Hidden Gems.rbxlx")
        self.assertEqual(
            capture.choose_studio(rows, "", "/tmp/Hidden Gems.rbxlx", allow_any=True)["id"],
            "studio-1",
        )

    def test_help_formats_the_windows_percent_path(self) -> None:
        help_text = capture.build_parser().format_help()
        self.assertIn("%LOCALAPPDATA%\\Roblox\\mcp.bat", help_text)

    def test_keyboard_actions_follow_the_tool_schema(self) -> None:
        tool = {
            "name": "user_keyboard_input",
            "inputSchema": {
                "properties": {
                    "actions": {
                        "items": {
                            "properties": {
                                "action": {"type": "string"},
                                "key_code": {"type": "string"},
                                "wait_time_ms": {"type": "number"},
                            }
                        }
                    }
                }
            },
        }
        actions = capture.keyboard_actions(tool, 0.8)
        self.assertEqual(actions[0], {"action": "keyDown", "key_code": "E"})
        self.assertEqual(actions[1], {"action": "wait", "wait_time_ms": 800})
        self.assertEqual(actions[2], {"action": "keyUp", "key_code": "E"})

    def test_capture_workflow_uses_the_mcp_client_not_the_edit_recorder(self) -> None:
        workflow = (ROOT / ".github/workflows/roblox-capture.yml").read_text(encoding="utf-8")
        self.assertIn("studio_mcp_capture.py", workflow)
        self.assertNotIn("run_playtest.ps1", workflow)
        self.assertIn("roblox-studio", workflow)
        self.assertIn("mcp.bat", (ROOT / "docs/visual-capture.md").read_text(encoding="utf-8"))

    def test_no_connected_studio_is_a_backend_failure(self) -> None:
        server = self.base / "empty_mcp.py"
        server.write_text(
            textwrap.dedent(
                """
                import json, sys
                for line in sys.stdin:
                    msg = json.loads(line)
                    if msg.get("method") == "initialize":
                        print(json.dumps({"jsonrpc": "2.0", "id": msg["id"], "result": {}}), flush=True)
                    elif msg.get("method") == "tools/list":
                        print(json.dumps({"jsonrpc": "2.0", "id": msg["id"], "result": {"tools": [{"name": "screen_capture", "inputSchema": {"properties": {}}}]}}), flush=True)
                    elif msg.get("method") == "tools/call":
                        print(json.dumps({"jsonrpc": "2.0", "id": msg["id"], "result": {"content": [{"type": "text", "text": "{\\"studios\\": []}"}]}}), flush=True)
                """
            ),
            encoding="utf-8",
        )
        code = capture.main(
            [
                "--out",
                str(self.out),
                "--mcp-cmd",
                f"{sys.executable} {server}",
                "--timeout",
                "5",
                "--startup-wait",
                "0",
                "--studio-wait",
                "0",
            ]
        )
        self.assertEqual(code, capture.EXIT_BACKEND)
        report = json.loads((self.out / "playtest-report.json").read_text(encoding="utf-8"))
        self.assertFalse(report["ok"])
        self.assertIn("no Studio instance", report["error"])


if __name__ == "__main__":
    unittest.main()
