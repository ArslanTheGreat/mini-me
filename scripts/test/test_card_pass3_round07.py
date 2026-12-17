"""Pass 3 round 7: the party edge hides when there is no second party card to show."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass3Round07(unittest.TestCase):
    def test_edge_hides_when_empty(self) -> None:
        body = src()
        self.assertIn("edge.BackgroundTransparency = 1\nedge.Visible = false\nedge.Parent = gui", body)
        draw = body.split("local function drawEdge()", 1)[1].split("-- ---------------------------------------------------------------- the collection page", 1)[0]
        self.assertIn("\tedge.Visible = #others > 0\n", draw)
        self.assertLess(draw.index("edge.Visible = #others > 0"), draw.index("for i, girl in ipairs(others) do"))
        self.assertIn("local others = {}", draw)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
