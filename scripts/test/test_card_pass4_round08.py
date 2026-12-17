"""Pass 4 round 8: the collection grid width is clamped to at least 1 px before column math."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass4Round08(unittest.TestCase):
    def test_grid_width_positive_floor(self) -> None:
        body = src()
        old = "\t\t\tlocal gridW = math.max(scroll.AbsoluteSize.X, page.AbsoluteSize.X - 30, viewportW - HudLayout.MARGIN * 2 - 6)"
        clean = "\t\t\tgridW = math.max(1, gridW)"
        self.assertIn(old, body)
        self.assertIn(clean, body)
        self.assertLess(body.index(old), body.index(clean))
        self.assertLess(body.index(clean), body.index("local cols = CardArt.columns(gridW, HudLayout.CARD_GAP)"))
        self.assertEqual(body.count(clean), 1)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
