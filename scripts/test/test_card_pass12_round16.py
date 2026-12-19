"""Pass 12 round 16: the floating card back gets a quiet binder spine line."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


class CardPass12Round16(unittest.TestCase):
    def test_back_spine(self) -> None:
        body = COMP.read_text(encoding="utf-8")
        clean = (
            '\tlocal backSpine = Instance.new("Frame")\n'
            '\tbackSpine.Name = "Back spine line"\n'
            '\tbackSpine.AnchorPoint = Vector2.new(0.5, 0.5)\n'
            '\tbackSpine.Position = UDim2.fromScale(0.14, 0.5)\n'
            '\tbackSpine.Size = UDim2.fromScale(0.012, 0.76)\n'
            '\tbackSpine.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n'
            '\tbackSpine.BackgroundTransparency = 0.82\n'
            '\tbackSpine.BorderSizePixel = 0\n'
            '\tbackSpine.ZIndex = 0\n'
            '\tbackSpine.Parent = back'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('backRimEdge.Parent = backRim'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local backInset = Instance.new("Frame")'))
        self.assertEqual(body.count('"Back spine line"'), 1)
        self.assertEqual(COMP.read_text(encoding="utf-8"), MAP_COMP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
