"""Pass 7 round 9: drawEdge tolerates a nil or non-table party."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass7Round09(unittest.TestCase):
    def test_draw_edge_party_guard(self) -> None:
        body = src()
        draw = body.split("local function drawEdge()", 1)[1].split("-- ---------------------------------------------------------------- the collection page", 1)[0]
        self.assertIn('\tlocal party = type(state.party) == "table" and state.party or {}\n\tfor i = 2, #party do\n\t\tlocal g = girlById(party[i])', draw)
        self.assertIn('local list = table.clone(type(state.party) == "table" and state.party or {})', draw)
        self.assertNotIn("#state.party", draw)
        self.assertNotIn("girlById(state.party[i])", draw)
        self.assertEqual(draw.count("type(state.party) == \"table\""), 2)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
