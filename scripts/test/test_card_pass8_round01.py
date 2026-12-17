"""Pass 8 round 1: the billboard card gets an outer neutral shadow for distance separation."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass8Round01(unittest.TestCase):
    def test_back_shadow_before_drop(self) -> None:
        body = src()
        clean = (
            '\tlocal backShadow = Instance.new("Frame")\n'
            '\tbackShadow.Name = "Back shadow"\n'
            '\tbackShadow.AnchorPoint = Vector2.new(0.5, 0.5)\n'
            '\tbackShadow.Position = UDim2.fromScale(0.5, 0.5)\n'
            '\tbackShadow.Size = UDim2.fromScale(1.14, 1.12)\n'
            '\tbackShadow.BackgroundColor3 = Color3.fromRGB(8, 7, 9)\n'
            '\tbackShadow.BackgroundTransparency = 0.72\n'
            '\tbackShadow.BorderSizePixel = 0\n'
            '\tbackShadow.ZIndex = 0\n'
            '\tbackShadow.Parent = gui\n'
            '\tlocal backShadowCorner = Instance.new("UICorner")\n'
            '\tbackShadowCorner.CornerRadius = UDim.new(0.1, 0)\n'
            '\tbackShadowCorner.Parent = backShadow'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index(clean), body.index('local backDrop = Instance.new("Frame")'))
        self.assertEqual(body.count('"Back shadow"'), 1)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
