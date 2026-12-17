"""World pass 3 round 20: TravelDoorsClient screen width must reject non-finite viewport values."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TravelDoorsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "TravelDoorsClient.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class TravelDoorsClientWidthTest(unittest.TestCase):
    def test_screen_width_rejects_non_finite_viewport_width(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            block = src[src.index("local function screenWidth(): number"):src.index("local function panelWidth(): number")]
            self.assertIn("if not camera then", block, path)
            self.assertIn("return camera and camera.ViewportSize.X or 320", block, path)
            self.assertIn("local screen = camera.ViewportSize.X", block, path)
            self.assertIn('if type(screen) ~= "number" or screen ~= screen or screen == math.huge or screen == -math.huge then', block, path)
            self.assertIn("return 320", block, path)
            self.assertIn("return screen", block, path)

    def test_prompt_panel_width_and_camera_rebind_stay(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn("return math.min(340, math.max(160, screenWidth() - 24))", src, path)
            self.assertIn("promptButton.Size = UDim2.fromOffset(panelWidth(), 44)", src, path)
            self.assertIn('camera:GetPropertyChangedSignal("ViewportSize"):Connect(layout)', src, path)
            self.assertIn('workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)', src, path)
            self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
