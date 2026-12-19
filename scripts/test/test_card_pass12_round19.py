"""Pass 12 round 19: the floating card shadow gets a quiet top line to pair with its base."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


class CardPass12Round19(unittest.TestCase):
    def test_back_shadow_top(self) -> None:
        body = COMP.read_text(encoding="utf-8")
        clean = (
            '\tlocal backShadowTop = Instance.new("Frame")\n'
            '\tbackShadowTop.Name = "Back shadow top"\n'
            '\tbackShadowTop.AnchorPoint = Vector2.new(0.5, 0.5)\n'
            '\tbackShadowTop.Position = UDim2.fromScale(0.5, 0.08)\n'
            '\tbackShadowTop.Size = UDim2.fromScale(0.82, 0.02)\n'
            '\tbackShadowTop.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n'
            '\tbackShadowTop.BackgroundTransparency = 0.85\n'
            '\tbackShadowTop.BorderSizePixel = 0\n'
            '\tbackShadowTop.ZIndex = 0\n'
            '\tbackShadowTop.Parent = backShadow'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('backShadowBase.Parent = backShadow'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local backDrop = Instance.new("Frame")'))
        self.assertEqual(body.count('"Back shadow top"'), 1)
        self.assertEqual(COMP.read_text(encoding="utf-8"), MAP_COMP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
