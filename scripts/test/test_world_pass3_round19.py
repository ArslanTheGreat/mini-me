"""World pass 3 round 19: TalkBox viewport must reject non-finite width/height values."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TalkBox.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "TalkBox.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class TalkBoxViewportTest(unittest.TestCase):
    def test_viewport_width_and_height_are_finite(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local function finiteNumber(")
            end = src.index("\nend", start) + 4
            helper = src[start:end]
            self.assertIn("type(value) ~= \"number\" or value ~= value", helper, path)
            self.assertIn("value == math.huge or value == -math.huge", helper, path)
            self.assertIn("return fallback", helper, path)
            block = src[src.index("local function viewport()"):src.index("local function short(text)")]
            # NPC pass 15 round 17 (e9c04cee) reads ViewportSize inside pcall.
            self.assertIn("local okSize, size = pcall(function()", block, path)
            self.assertIn("return workspace.CurrentCamera and workspace.CurrentCamera.ViewportSize or nil", block, path)
            self.assertIn("if not okSize or size == nil then", block, path)
            self.assertIn("size = Vector2.new(1280, 720)", block, path)
            self.assertIn("local ok, sx, sy = pcall(function()", block, path)
            self.assertIn("return size.X, size.Y", block, path)
            self.assertIn("local w = if ok then finiteNumber(sx, 1280) else 1280", block, path)
            self.assertIn("local h = if ok then finiteNumber(sy, 720) else 720", block, path)
            self.assertIn("return HudLayout.viewport(w, h)", block, path)

    def test_talk_layout_fallback_and_camera_rebind_stay(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn("Vector2.new(1280, 720)", src, path)
            self.assertIn("local function place()", src, path)
            self.assertIn("local function viewport()", src, path)
            self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
