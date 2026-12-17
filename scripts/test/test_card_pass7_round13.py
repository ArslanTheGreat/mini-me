"""Pass 7 round 13: a very narrow short phone keeps the scroll bottom on screen."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass7Round13(unittest.TestCase):
    def test_scroll_bottom_clamp(self) -> None:
        body = src()
        block = body[body.index("local function layoutFilters()"):body.index("local boundCamera = nil")]
        clean = (
            '\tlocal maxScrollY = math.max(52, screenH - 80 - 60)\n'
            '\tif scrollY > maxScrollY then\n'
            '\t\tscrollY = maxScrollY\n'
            '\t\tscrollH = math.max(80, screenH - scrollY - 60)\n'
            '\tend'
        )
        self.assertIn(clean, block)
        self.assertLess(block.index("local scrollH = math.max(80, screenH - scrollY - 60)"), block.index(clean))
        self.assertLess(block.index(clean), block.index("scroll.Position = UDim2.fromOffset(HudLayout.MARGIN, scrollY)"))
        self.assertLess(block.index(clean), block.index("scroll.Size = UDim2.new(1, -HudLayout.MARGIN * 2, 0, scrollH)"))
        self.assertEqual(block.count("local maxScrollY ="), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
