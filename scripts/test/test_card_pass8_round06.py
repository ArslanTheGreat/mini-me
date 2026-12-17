"""Pass 8 round 6: a very short phone keeps the grid scroll fully on screen."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass8Round06(unittest.TestCase):
    def test_very_short_scroll_height(self) -> None:
        body = src()
        block = body[body.index("local function layoutFilters()"):body.index("local boundCamera = nil")]
        clean = (
            '\tlocal minScrollH = math.max(24, screenH - scrollY - 16)\n'
            '\tif scrollH > minScrollH then\n'
            '\t\tscrollH = minScrollH\n'
            '\tend'
        )
        self.assertIn(clean, block)
        pinned = '\tlocal maxScrollY = math.max(52, screenH - 80 - 60)'
        self.assertLess(block.index(pinned), block.index(clean))
        self.assertLess(block.index(clean), block.index("scroll.Position = UDim2.fromOffset(HudLayout.MARGIN, scrollY)"))
        self.assertEqual(block.count("local minScrollH ="), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
