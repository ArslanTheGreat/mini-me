"""Pass 19 round 11: GirlCompanions refresh and Changed can throw or accept non-table state."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_refresh_and_push_guards(self) -> None:
        for source in (self.beta, self.map):
            refresh = source[source.index("local function refresh()"):source.index("-- ---------------------------------------------------------------- keys")]
            self.assertIn("local ok, fresh = pcall(function()", refresh)
            self.assertIn("return StateFn:InvokeServer()", refresh)
            self.assertEqual(1, refresh.count("StateFn:InvokeServer()"))
            self.assertIn('if ok and type(fresh) == "table" then', refresh)
            self.assertIn("state = fresh", refresh)
            self.assertIn("if type(state.girls) ~= \"table\" then state.girls = {} end", refresh)
            self.assertIn("if type(state.party) ~= \"table\" then state.party = {} end", refresh)
            self.assertIn("redraw()", refresh)
            handler = source[source.index("changedEvent.OnClientEvent:Connect"):source.index("player.CharacterAdded:Connect")]
            self.assertIn('if type(fresh) == "table" then', handler)
            self.assertNotIn("if fresh then", handler)
            self.assertIn("state = fresh", handler)
            self.assertIn("local redrawOk, redrawErr = pcall(redraw)", handler)

    def test_party_list_and_key_guard_bad_entries(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("local function partyKey()", source)
            self.assertIn("if type(id) == \"string\" and not seen[id] and #parts < MAX_CARDS then", source)
            self.assertIn("table.insert(parts, id)", source)
            self.assertIn("local party = partyKey()", source)
            self.assertIn("lastParty = table.concat(party, \",\")", source)
            self.assertIn('local key = table.concat(partyKey(), ",")', source)

    def test_map_copy_matches(self) -> None:
        # Origin 5a26db06c moved partySlotLimit above its callers in the map copy only; content is identical.
        self.assertEqual(sorted(self.map.splitlines()), sorted(self.beta.splitlines()))


if __name__ == "__main__":
    unittest.main()
