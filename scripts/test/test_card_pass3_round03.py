"""Pass 3 round 3: a soft dark backing plate behind each floating billboard card lifts it off the world."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass3Round03(unittest.TestCase):
    def test_billboard_backing_plate(self) -> None:
        body = src()
        self.assertIn('local back = Instance.new("Frame")', body)
        self.assertIn('back.Name = "Card back"', body)
        self.assertIn("back.AnchorPoint = Vector2.new(0.5, 0.5)", body)
        self.assertIn("back.Position = UDim2.fromScale(0.5, 0.5)", body)
        self.assertIn("back.Size = UDim2.fromScale(1.04, 1.03)", body)
        self.assertIn("back.BackgroundColor3 = Color3.fromRGB(18, 16, 14)", body)
        self.assertIn("back.BackgroundTransparency = 0.35", body)
        self.assertIn("back.BorderSizePixel = 0", body)
        self.assertIn("back.ZIndex = 0", body)
        self.assertIn("back.Parent = gui", body)
        self.assertIn("backCorner.CornerRadius = UDim.new(0.08, 0)", body)
        self.assertIn("backCorner.Parent = back", body)
        self.assertLess(body.index("back.Parent = gui"), body.index('holder.Name = "Card holder"'))
        self.assertEqual(body.count("CardArt.draw(holder"), 1)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
