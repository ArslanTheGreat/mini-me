"""Pass 12 round 9: the tap page heading gets a quiet dark stroke."""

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


class CardPass12Round09(unittest.TestCase):
    def test_page_heading_dark_stroke(self) -> None:
        body = src(ART)
        clean = '\theading.TextStrokeColor3 = RARITY_BAR_INK\n\theading.TextStrokeTransparency = 0.55'
        self.assertIn(clean, body)
        self.assertLess(body.index('\theading.ZIndex = 5\n'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\theading.Text = string.gsub'))
        self.assertEqual(body.count('heading.TextStrokeColor3 = RARITY_BAR_INK'), 1)
        self.assertEqual(body.count('heading.TextStrokeTransparency = 0.55'), 1)
        self.assertEqual(ART.read_text(encoding='utf-8'), MAP_ART.read_text(encoding='utf-8'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
