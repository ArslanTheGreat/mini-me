"""World pass 3 round 17: VillageReveal card width must reject non-finite viewport values."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "VillageReveal.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "VillageReveal.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class VillageRevealWidthTest(unittest.TestCase):
    def test_card_width_uses_finite_viewport_width(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local function finiteNumber(")
            end = src.index("\nend", start) + 4
            helper = src[start:end]
            self.assertIn("type(value) ~= \"number\" or value ~= value", helper, path)
            self.assertIn("value == math.huge or value == -math.huge", helper, path)
            self.assertIn("return fallback", helper, path)
            block = src[src.index("local function cardWidth(): number"):src.index("local card = Instance.new")]
            self.assertIn("local screen = finiteNumber(camera and camera.ViewportSize.X or 320, 320)", block, path)
            self.assertIn("return math.min(320, math.max(240, screen - 24))", block, path)
            self.assertNotIn("local screen = camera and camera.ViewportSize.X or 320", src, path)

    def test_card_layout_and_camera_binding_stay(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn("card.Size = UDim2.fromOffset(cardWidth(), 132)", src, path)
            self.assertIn('camera:GetPropertyChangedSignal("ViewportSize"):Connect(function()', src, path)
            self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
