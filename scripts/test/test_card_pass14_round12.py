"""Pass 14 round 12: the binder tier header gets a dark text stroke so the rarity label reads at 320 px."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass14Round12(unittest.TestCase):
    def test_tier_header_stroke(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        clean = (
            '\t\t\thead.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)\n'
            '\t\t\thead.TextStrokeTransparency = 0.5'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('head.TextColor3 = CardArt.rarityInk[tier]'), body.index(clean))
        self.assertLess(body.index(clean), body.index('head.Text = string.format("%s   %d / %d"'))
        self.assertEqual(body.count('head.TextStrokeColor3'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
