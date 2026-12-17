"""Pass 10 round 13: the reveal hint line gets a quiet dark stroke."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass10Round13(unittest.TestCase):
    def test_cinema_hint_stroke(self) -> None:
        body = src(CLIENT)
        clean = (
            'cinemaLine.TextStrokeColor3 = Color3.fromRGB(8, 6, 10)\n'
            'cinemaLine.TextStrokeTransparency = 0.4'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('cinemaLine.TextTruncate = Enum.TextTruncate.AtEnd'), body.index(clean))
        self.assertLess(body.index(clean), body.index('cinemaLine.ZIndex = 41'))
        self.assertEqual(body.count('cinemaLine.TextStrokeColor3'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
