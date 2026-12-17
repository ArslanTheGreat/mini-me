"""Pass 12 round 11: the reveal overlay gets a quiet Cinema rule."""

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


class CardPass12Round11(unittest.TestCase):
    def test_cinema_rule(self) -> None:
        body = src(CLIENT)
        clean = 'local cinemaRule = Instance.new("Frame")\ncinemaRule.Name = "Cinema rule"\ncinemaRule.AnchorPoint = Vector2.new(0.5, 0.5)\ncinemaRule.Position = UDim2.new(0.5, 0, 1, -58)\ncinemaRule.Size = UDim2.fromOffset(140, 1)\ncinemaRule.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\ncinemaRule.BackgroundTransparency = 0.6\ncinemaRule.BorderSizePixel = 0\ncinemaRule.ZIndex = 41\ncinemaRule.Parent = cinema'
        self.assertIn(clean, body)
        self.assertLess(body.index('cinemaLine.Parent = cinema\n'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- Pass 126: the full-screen reveal opened by itself'))
        self.assertEqual(body.count('Cinema rule'), 1)
        self.assertEqual(CLIENT.read_text(encoding='utf-8'), MAP_CLIENT.read_text(encoding='utf-8'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
