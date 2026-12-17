"""Pass 10 round 6: the family filter bar hides when the short screen would overlap it."""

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


class CardPass10Round06(unittest.TestCase):
    def test_filter_bar_hidden_on_overlap(self) -> None:
        body = src(CLIENT)
        clean = (
            '\tfilterBar.Visible = scrollY >= 52 + barH + 4'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('\t\tscrollH = minScrollH\n\tend'), body.index(clean))
        self.assertLess(body.index(clean), body.index('scroll.Position = UDim2.fromOffset(HudLayout.MARGIN, scrollY)'))
        self.assertEqual(body.count('filterBar.Visible = scrollY >= 52 + barH + 4'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
