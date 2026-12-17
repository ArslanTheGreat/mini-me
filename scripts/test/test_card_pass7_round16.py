"""Pass 7 round 16: the billboard card back gets a visible inner rim line."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass7Round16(unittest.TestCase):
    def test_card_back_rim_line(self) -> None:
        body = src()
        clean = (
            '\tlocal backRim = Instance.new("Frame")\n'
            '\tbackRim.Name = "Back rim line"\n'
            '\tbackRim.AnchorPoint = Vector2.new(0.5, 0.5)\n'
            '\tbackRim.Position = UDim2.fromScale(0.5, 0.5)\n'
            '\tbackRim.Size = UDim2.fromScale(0.985, 0.99)\n'
            '\tbackRim.BackgroundTransparency = 1\n'
            '\tbackRim.BorderSizePixel = 0\n'
            '\tbackRim.ZIndex = 0\n'
            '\tbackRim.Parent = back\n'
            '\tlocal backRimCorner = Instance.new("UICorner")\n'
            '\tbackRimCorner.CornerRadius = UDim.new(0.07, 0)\n'
            '\tbackRimCorner.Parent = backRim\n'
            '\tlocal backRimEdge = Instance.new("UIStroke")\n'
            '\tbackRimEdge.Name = "Back rim edge"\n'
            '\tbackRimEdge.Color = Color3.fromRGB(110, 103, 92)\n'
            '\tbackRimEdge.Thickness = 1\n'
            '\tbackRimEdge.Transparency = 0.55\n'
            '\tbackRimEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border\n'
            '\tbackRimEdge.Parent = backRim'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("backEdge.Parent = back"), body.index("local backRim ="))
        self.assertLess(body.index("backRimEdge.Parent = backRim"), body.index('backInset.Name = "Back inset"'))
        self.assertEqual(body.count('"Back rim line"'), 1)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
