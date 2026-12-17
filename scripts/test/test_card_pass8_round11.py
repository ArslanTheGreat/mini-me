"""Pass 8 round 11: tapping a grid card tolerates a nil or non-table party."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass8Round11(unittest.TestCase):
    def test_grid_tap_party_guard(self) -> None:
        body = src()
        page = body.split("function drawPageNow()", 1)[1].split("-- ---------------------------------------------------------------- the reveal cinematic", 1)[0]
        clean = (
            '\t\t\t\t\t\tlocal list = { girl.id }\n'
            '\t\t\t\t\t\tlocal party = type(state.party) == "table" and state.party or {}\n'
            '\t\t\t\t\t\tfor _, id in ipairs(party) do'
        )
        self.assertIn(clean, page)
        self.assertNotIn("for _, id in ipairs(state.party) do", page)
        self.assertEqual(page.count("local party = type(state.party) == \"table\" and state.party or {}"), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
