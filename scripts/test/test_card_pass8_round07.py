"""Pass 8 round 7: a NaN or infinite grid width falls back to a 320 px phone width."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass8Round07(unittest.TestCase):
    def test_grid_width_guard(self) -> None:
        body = src()
        clean = (
            '\t\t\tif gridW ~= gridW or gridW == math.huge then\n'
            '\t\t\t\tgridW = 320\n'
            '\t\t\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("gridW = math.max(1, gridW)"), body.index(clean))
        self.assertLess(body.index(clean), body.index("local cols = CardArt.columns(gridW, HudLayout.CARD_GAP)"))
        self.assertEqual(body.count("if gridW ~= gridW or gridW == math.huge then"), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
