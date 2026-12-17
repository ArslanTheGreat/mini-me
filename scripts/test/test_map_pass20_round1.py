"""Pass 20 round 1: GirlCompanions trusts state.party, state.girls and pushed state to be tables."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass20Round1(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_state_tables_are_guarded(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("local function tableOf(value)", source)
            self.assertIn("local function partyList()", source)
            self.assertIn("local function sanitizeState()", source)
            self.assertIn('if type(state) ~= "table" then', source)
            self.assertIn("state.girls = tableOf(state.girls)", source)
            self.assertIn("state.party = partyList()", source)
            self.assertIn('for _, g in ipairs(tableOf(state.girls)) do', source)
            self.assertIn('if type(g) == "table" and g.id == id then', source)
            self.assertIn('for _, id in ipairs(tableOf(state.party)) do', source)
            self.assertIn('if type(id) == "string" or type(id) == "number" then', source)
            self.assertIn('local key = table.concat(state.party or {}, ",")', source)
            self.assertIn('lastParty = table.concat(state.party or {}, ",")', source)
            redraw = source[source.index("local function redraw()"):source.index("local function refresh()")]
            self.assertIn("sanitizeState()", redraw)
            self.assertLess(redraw.index("sanitizeState()"), redraw.index('local key = table.concat(state.party or {}, ",")'))
            rebuild = source[source.index("local function rebuildCards()"):source.index("local function refreshCardArt()")]
            self.assertIn("sanitizeState()", rebuild)
            self.assertLess(rebuild.index("sanitizeState()"), rebuild.index('lastParty = table.concat(state.party or {}, ",")'))
            self.assertIn("local fresh = StateFn:InvokeServer()", source)
            self.assertIn('if type(fresh) == "table" then', source)
            self.assertNotIn("state = StateFn:InvokeServer() or state", source)

    def test_b_toggle_stays_off_by_default(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("local cardsOn = false", source)
            self.assertIn("if input.KeyCode == Enum.KeyCode.B then", source)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
