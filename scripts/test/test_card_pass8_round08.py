"""Pass 8 round 8: the party edge hides when the screen is too short for one full card."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass8Round08(unittest.TestCase):
    def test_edge_hides_on_very_short_screen(self) -> None:
        body = src()
        draw = body.split("local function drawEdge()", 1)[1].split("-- ---------------------------------------------------------------- the collection page", 1)[0]
        clean = (
            '\tif viewH < edgeTop + CardArt.H then\n'
            '\t\ttable.clear(others)\n'
            '\tend\n'
            '\tedge.Visible = #others > 0'
        )
        self.assertIn(clean, draw)
        self.assertLess(draw.index("while #others > maxFit do"), draw.index(clean))
        self.assertLess(draw.index(clean), draw.index("for i, girl in ipairs(others) do"))
        self.assertEqual(draw.count("if viewH < edgeTop + CardArt.H then"), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
