"""Pass 6 round 7: the party edge trims slots using its real top offset and the title gap."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass6Round07(unittest.TestCase):
    def test_party_edge_max_fit(self) -> None:
        body = src()
        draw = body.split("local function drawEdge()", 1)[1].split("-- ---------------------------------------------------------------- the collection page", 1)[0]
        clean = (
            "\tlocal edgeTop = 96 + 20\n"
            "\tlocal maxFit = math.max(1, math.floor((viewH - edgeTop - CardArt.H) / (CardArt.H + 10)) + 1)\n"
            "\twhile #others > maxFit do\n"
            "\t\ttable.remove(others)\n"
            "\tend"
        )
        self.assertIn(clean, draw)
        self.assertIn("local fitSlots = math.max(1, math.floor((viewH - 30) / (CardArt.H + 10)))", draw)
        self.assertLess(draw.index("while #others > fitSlots do"), draw.index("local edgeTop ="))
        self.assertLess(draw.index(clean), draw.index("for i, girl in ipairs(others) do"))
        self.assertEqual(draw.count("local maxFit ="), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
