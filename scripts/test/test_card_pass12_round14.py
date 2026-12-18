"""Pass 12 round 14: the floating card back inset gets its lower foot line."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


class CardPass12Round14(unittest.TestCase):
    def test_back_inset_foot(self) -> None:
        body = COMP.read_text(encoding="utf-8")
        clean = (
            '\tlocal backInsetFoot = Instance.new("Frame")\n'
            '\tbackInsetFoot.Name = "Back inset foot"\n'
            '\tbackInsetFoot.AnchorPoint = Vector2.new(0.5, 0.5)\n'
            '\tbackInsetFoot.Position = UDim2.fromScale(0.5, 0.95)\n'
            '\tbackInsetFoot.Size = UDim2.fromScale(0.82, 0.018)\n'
            '\tbackInsetFoot.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n'
            '\tbackInsetFoot.BackgroundTransparency = 0.85\n'
            '\tbackInsetFoot.BorderSizePixel = 0\n'
            '\tbackInsetFoot.ZIndex = 0\n'
            '\tbackInsetFoot.Parent = backInset'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('backInsetTop.Parent = backInset'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local holder = Instance.new("Frame")'))
        self.assertEqual(body.count('"Back inset foot"'), 1)
        self.assertEqual(COMP.read_text(encoding="utf-8"), MAP_COMP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
