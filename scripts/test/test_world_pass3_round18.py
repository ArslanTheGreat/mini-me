"""World pass 3 round 18: GearPanel screen width must reject non-finite viewport values."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GearPanel.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GearPanel.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class GearPanelWidthTest(unittest.TestCase):
    def test_screen_width_rejects_non_finite_values(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local function finiteNumber(")
            end = src.index("\nend", start) + 4
            helper = src[start:end]
            self.assertIn("type(value) ~= \"number\" or value ~= value", helper, path)
            self.assertIn("value == math.huge or value == -math.huge", helper, path)
            self.assertIn("return fallback", helper, path)
            block = src[src.index("local function screenWidth(): number"):src.index("local function panelWidth(): number")]
            self.assertIn("return finiteNumber(camera and camera.ViewportSize.X or 320, 320)", block, path)
            self.assertIn("or 320", block, path)
            self.assertNotIn("return camera and camera.ViewportSize.X or 320", src, path)

    def test_panel_clamp_and_camera_rebind_stay(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn("return math.min(352, math.max(240, screenWidth() - 24))", src, path)
            self.assertIn('camera:GetPropertyChangedSignal("ViewportSize"):Connect(layout)', src, path)
            self.assertIn("panel.Size = UDim2.fromOffset(panelWidth(), 410)", src, path)
            self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
