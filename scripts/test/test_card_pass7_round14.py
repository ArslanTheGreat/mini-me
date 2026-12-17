"""Pass 7 round 14: party edge maxFit is capped at three slots."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass7Round14(unittest.TestCase):
    def test_max_fit_cap(self) -> None:
        body = src()
        draw = body.split("local function drawEdge()", 1)[1].split("-- ---------------------------------------------------------------- the collection page", 1)[0]
        clean = (
            "\tif maxFit > 3 then\n"
            "\t\tmaxFit = 3\n"
            "\tend\n"
            "\twhile #others > maxFit do\n"
            "\t\ttable.remove(others)\n"
            "\tend"
        )
        self.assertIn(clean, draw)
        self.assertLess(draw.index("local edgeTop = 96 + 20"), draw.index("if maxFit > 3 then"))
        self.assertLess(draw.index(clean), draw.index("for i, girl in ipairs(others) do"))
        self.assertEqual(draw.count("if maxFit > 3 then"), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
