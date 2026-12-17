"""Pass 9 round 6: the party edge hides on a narrow viewport that cannot hold the edge card."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass9Round06(unittest.TestCase):
    def test_edge_narrow_viewport_guard(self) -> None:
        body = src()
        draw = body.split("local function drawEdge()", 1)[1].split("-- ---------------------------------------------------------------- the collection page", 1)[0]
        pinned = (
            "\tif maxFit > 3 then\n"
            "\t\tmaxFit = 3\n"
            "\tend\n"
            "\twhile #others > maxFit do\n"
            "\t\ttable.remove(others)\n"
            "\tend"
        )
        self.assertIn(pinned, draw)
        clean = (
            '\tlocal viewW = (camera and camera.ViewportSize.X) or 0\n'
            '\tif viewW ~= viewW or viewW < 1 then\n'
            '\t\tviewW = 320\n'
            '\tend\n'
            '\tif viewW == math.huge then\n'
            '\t\tviewW = 320\n'
            '\tend\n'
            '\tif viewW < CardArt.W + 4 + HudLayout.MARGIN then\n'
            '\t\ttable.clear(others)\n'
            '\tend'
        )
        self.assertIn(clean, draw)
        self.assertLess(draw.index(pinned), draw.index(clean))
        self.assertLess(draw.index(clean), draw.index("\tif viewH < edgeTop + CardArt.H then"))
        self.assertLess(draw.index(clean), draw.index("for i, girl in ipairs(others) do"))
        self.assertEqual(draw.count("local viewW ="), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
