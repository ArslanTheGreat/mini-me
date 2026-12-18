"""Pass 12 round 15: the floating card back drop gets a quiet top line to pair with its base."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


class CardPass12Round15(unittest.TestCase):
    def test_back_drop_top(self) -> None:
        body = COMP.read_text(encoding="utf-8")
        clean = (
            '\tlocal backDropTop = Instance.new("Frame")\n'
            '\tbackDropTop.Name = "Back drop top"\n'
            '\tbackDropTop.AnchorPoint = Vector2.new(0.5, 0.5)\n'
            '\tbackDropTop.Position = UDim2.fromScale(0.5, 0.06)\n'
            '\tbackDropTop.Size = UDim2.fromScale(0.82, 0.02)\n'
            '\tbackDropTop.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n'
            '\tbackDropTop.BackgroundTransparency = 0.8\n'
            '\tbackDropTop.BorderSizePixel = 0\n'
            '\tbackDropTop.ZIndex = 0\n'
            '\tbackDropTop.Parent = backDrop'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('backDropBase.Parent = backDrop'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local back = Instance.new("Frame")'))
        self.assertEqual(body.count('"Back drop top"'), 1)
        self.assertEqual(COMP.read_text(encoding="utf-8"), MAP_COMP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
