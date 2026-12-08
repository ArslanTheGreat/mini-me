"""The visual tour: shot order, camera/navigation calls and honest partial reports.

There is no Studio on this Linux runner, so the tour is driven against a fake stdio server
with the same JSON-RPC shape. The production path is the real local MCP bridge on the
interactive ``roblox-studio`` Windows runner.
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

import tour_capture as tour  # noqa: E402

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

    state = {"started": False, "gallery": False}

    TOOLS = [
        {"name": "list_roblox_studios", "inputSchema": {"properties": {}}},
        {"name": "get_studio_state", "inputSchema": {"properties": {"studio_id": {}}}},
        {"name": "start_stop_play", "inputSchema": {"properties": {"is_start": {}, "studio_id": {}}}},
        {"name": "execute_luau", "inputSchema": {"properties": {"code": {}, "datamodel_type": {}, "studio_id": {}}}},
        {"name": "character_navigation", "inputSchema": {"properties": {"x": {}, "y": {}, "z": {}, "speed_multiplier": {}, "datamodel_type": {}, "studio_id": {}}}},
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
            return {"jsonrpc": "2.0", "id": rid, "result": text("ok")}
        if name == "character_navigation":
            return {"jsonrpc": "2.0", "id": rid, "result": text("arrived")}
        if name == "user_mouse_input":
            state["gallery"] = __GALLERY_TOGGLE__
            return {"jsonrpc": "2.0", "id": rid, "result": text("clicked")}
        if name == "execute_luau":
            code = str(args.get("code", ""))
            if "CrystalVein" in code:
                return {"jsonrpc": "2.0", "id": rid, "result": text("target=4.00,0.00,10.00")}
            if "GateRole" in code:
                return {"jsonrpc": "2.0", "id": rid, "result": text("target=-20.00,0.00,0.00")}
            if "WildsGate" in code:
                return {"jsonrpc": "2.0", "id": rid, "result": text("target=0.00,0.00,35.00")}
            if "modal.Visible" in code:
                if __GALLERY_STATE_ERROR__:
                    return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32000, "message": "gallery state unavailable"}}
                return {"jsonrpc": "2.0", "id": rid, "result": text("visible=" + ("true" if state["gallery"] else "false"))}
            if "MuseGalleryButton" in code:
                return {"jsonrpc": "2.0", "id": rid, "result": text("__GALLERY_BUTTON__")}
            if "MuseGallery" in code and "TextButton" in code:
                return {"jsonrpc": "2.0", "id": rid, "result": text("button=900,20,44,44")}
            if "DayPhase" in code:
                return {"jsonrpc": "2.0", "id": rid, "result": text("phase=0.52 clock=12.60")}
            if "dist=" in code:
                return {"jsonrpc": "2.0", "id": rid, "result": text("dist=1.00")}
            if "pickaxe=" in code:
                return {"jsonrpc": "2.0", "id": rid, "result": text("character=ok pos=0.0,3.0,0.0 pickaxe=true")}
            if "CameraType" in code:
                return {"jsonrpc": "2.0", "id": rid, "result": text("camera=ok")}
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
        reply = handle(json.loads(line))
        if reply is not None:
            print(json.dumps(reply), flush=True)
    """
).replace("%PNG%", PNG)


class TourCaptureTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.out = self.base / "tour"
        self.fake = self.base / "fake_mcp.py"

    def write_fake(
        self,
        gallery_button: str = "button=24,304,300,44",
        gallery_toggle: str = "not state[\"gallery\"]",
        gallery_state_error: bool = False,
    ) -> None:
        self.fake.write_text(
            FAKE_SERVER.replace("__GALLERY_BUTTON__", gallery_button)
            .replace("__GALLERY_TOGGLE__", gallery_toggle)
            .replace("__GALLERY_STATE_ERROR__", "True" if gallery_state_error else "False"),
            encoding="utf-8",
        )

    def run_tour(self) -> int:
        return tour.main(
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
                "--nav-timeout",
                "2",
                "--shots",
                str(tour.DEFAULT_SHOTS),
            ]
        )

    def test_tour_captures_the_six_named_shots_in_order(self) -> None:
        self.write_fake()
        code = self.run_tour()
        self.assertEqual(code, tour.EXIT_PASS)
        report = json.loads((self.out / "tour-report.json").read_text(encoding="utf-8"))
        self.assertTrue(report["ok"])
        self.assertEqual(report["studio_id"], "studio-1")
        self.assertEqual(len(report["shots"]), 6)
        self.assertEqual(
            [shot["id"] for shot in report["shots"]],
            ["01-spawn", "02-quarry", "03-vein", "04-gallery", "05-gate", "06-wilds"],
        )
        self.assertEqual(len(report["captures"]), 6)
        for path in report["captures"]:
            self.assertTrue(Path(path).is_file())
            self.assertTrue(Path(path).read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))
        gallery = report["shots"][3]
        self.assertTrue(gallery["ok"])
        self.assertEqual(gallery["click"], "clicked")
        self.assertEqual(gallery["close"], "clicked")
        vein = report["shots"][2]
        self.assertTrue(vein["navigation"]["arrived"])
        self.assertEqual(vein["navigation"]["target"], [4.0, 0.0, 10.0])
        wilds = report["shots"][5]
        self.assertEqual(wilds["navigation"]["target"], [0.0, 0.0, 35.0])
        self.assertIn("phase=0.52", report["phase"])

    def test_a_missing_gallery_button_is_a_partial_tour_not_a_pass(self) -> None:
        self.write_fake("not-found")
        code = self.run_tour()
        self.assertEqual(code, tour.EXIT_NEEDS_REVIEW)
        report = json.loads((self.out / "tour-report.json").read_text(encoding="utf-8"))
        self.assertFalse(report["ok"])
        gallery = report["shots"][3]
        self.assertFalse(gallery["ok"])
        self.assertIn("gallery button", gallery["error"])
        self.assertEqual(len(report["captures"]), 5)

    def test_a_click_that_does_not_open_the_gallery_fails_the_shot(self) -> None:
        self.write_fake(gallery_toggle="False")
        code = self.run_tour()
        self.assertEqual(code, tour.EXIT_NEEDS_REVIEW)
        report = json.loads((self.out / "tour-report.json").read_text(encoding="utf-8"))
        self.assertFalse(report["ok"])
        gallery = report["shots"][3]
        self.assertFalse(gallery["ok"])
        self.assertIn("did not become visible", gallery["error"])
        self.assertEqual(len(report["captures"]), 5)

    def test_an_unreadable_gallery_state_is_not_treated_as_closed(self) -> None:
        self.write_fake(gallery_state_error=True)
        code = self.run_tour()
        self.assertEqual(code, tour.EXIT_NEEDS_REVIEW)
        report = json.loads((self.out / "tour-report.json").read_text(encoding="utf-8"))
        self.assertFalse(report["ok"])
        self.assertEqual(len(report["captures"]), 0)
        self.assertIn("gallery state", report["error"])

    def test_runner_bootstrap_configures_the_studio_label(self) -> None:
        script = (ROOT / "scripts/playtest/setup_windows_runner.ps1").read_text(
            encoding="utf-8"
        )
        self.assertIn("--labels roblox-studio", script)
        self.assertIn("config.cmd", script)
        self.assertIn("run.cmd", script)
        self.assertIn("Read-Host", script)
        self.assertIn("non-elevated", script)
        self.assertIn("dotnet", script)
        self.assertIn("Get-FileHash", script)
        self.assertNotIn("--runasservice", script)

    def test_tour_workflow_is_wired_to_the_interactive_runner(self) -> None:
        workflow = (ROOT / ".github/workflows/roblox-tour.yml").read_text(encoding="utf-8")
        self.assertIn("tour_capture.py", workflow)
        self.assertIn("roblox-studio", workflow)
        self.assertIn("workflow_dispatch", workflow)
        self.assertIn("actions/upload-artifact@v4", workflow)
        self.assertIn("gdigrab", workflow)
        self.assertIn("AppActivate", workflow)
        self.assertIn("roblox-tour-${{ github.run_id }}", workflow)
        manifest = json.loads((ROOT / "scripts/playtest/tours/hidden-gems.json").read_text(encoding="utf-8"))
        self.assertEqual(len(manifest["shots"]), 6)


if __name__ == "__main__":
    unittest.main()
