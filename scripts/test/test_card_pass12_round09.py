"""Pass 12 round 9: the reveal line under the big card drops gold for neutral stone."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass12Round09(unittest.TestCase):
    def test_cinema_line_stone(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        clean = 'cinemaLine.TextColor3 = Color3.fromRGB(214, 201, 176)'
        self.assertIn(clean, body)
        self.assertLess(body.index('cinemaLine.TextSize = 14'), body.index(clean))
        self.assertLess(body.index(clean), body.index('cinemaLine.Text = "her card is yours'))
        self.assertEqual(body.count('cinemaLine.TextColor3'), 1)
        self.assertNotIn('Color3.fromRGB(186, 146, 84)', body)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
