"""Pass 7 round 18: State server replies replace state only when they are tables."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARDS = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CARDS = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


class CardPass7Round18(unittest.TestCase):
    def test_state_fetch_guard(self) -> None:
        cards = CARDS.read_text(encoding="utf-8")
        comp = COMP.read_text(encoding="utf-8")
        clean = (
            '\tlocal ok, fresh = pcall(function()\n'
            '\t\tlocal fresh = StateFn:InvokeServer()\n'
            '\t\tif type(fresh) == "table" then\n'
            '\t\t\tstate = fresh\n'
            '\t\tend\n'
            '\t\treturn fresh\n'
            '\tend)\n'
            '\tif not ok or type(fresh) ~= "table" then\n'
            '\t\tfresh = state\n'
            '\tend\n'
            '\tif ok and type(fresh) == "table" then\n'
            '\t\tstate = fresh\n'
            '\tend'
        )
        self.assertEqual(cards.count(clean), 2)
        # Map pass 19 round 11 (37c53c6c): GirlCompanions fetches state inside a pcall with the same table guard.
        comp_clean = (
            '\tlocal ok, fresh = pcall(function()\n'
            '\t\treturn StateFn:InvokeServer()\n'
            '\tend)\n'
            '\tif ok and type(fresh) == "table" then\n'
            '\t\tstate = fresh\n'
            '\t\tif type(state.girls) ~= "table" then state.girls = {} end\n'
            '\t\tif type(state.party) ~= "table" then state.party = {} end\n'
            '\tend'
        )
        self.assertEqual(comp.count(comp_clean), 1)
        self.assertNotIn("state = StateFn:InvokeServer() or state", cards)
        self.assertNotIn("state = StateFn:InvokeServer() or state", comp)
        self.assertIn("state = PartyFn:InvokeServer(list) or state", cards)
        self.assertEqual(CARDS.read_text(encoding="utf-8"), MAP_CARDS.read_text(encoding="utf-8"))
        self.assertEqual(COMP.read_text(encoding="utf-8"), MAP_COMP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
