"""Pass 12 round 19: the billboard back drop gets a quiet top line."""

from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"
TESTS = ROOT / "scripts" / "test"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass12Round19(unittest.TestCase):
    def test_back_drop_top_line(self) -> None:
        body = src(COMP)
        clean = '\tlocal backDropTop = Instance.new("Frame")\n\tbackDropTop.Name = "Back drop top"\n\tbackDropTop.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackDropTop.Position = UDim2.fromScale(0.5, 0.055)\n\tbackDropTop.Size = UDim2.fromScale(0.82, 0.012)\n\tbackDropTop.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n\tbackDropTop.BackgroundTransparency = 0.88\n\tbackDropTop.BorderSizePixel = 0\n\tbackDropTop.ZIndex = 0\n\tbackDropTop.Parent = backDrop'
        self.assertIn(clean, body)
        self.assertLess(body.index('\tbackDropEdge.Parent = backDrop\n'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\tlocal backDropBase = Instance.new("Frame")'))
        self.assertEqual(body.count('Back drop top'), 1)
        self.assertEqual(COMP.read_text(encoding='utf-8'), MAP_COMP.read_text(encoding='utf-8'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
