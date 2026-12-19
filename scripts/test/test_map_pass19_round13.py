"""Pass 19 round 13: GirlCards.setParty errors when the list argument is not a table (pin refreshed in map pass 55 for the current cleanPartyList shape)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlCards.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "GirlCards.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round13(unittest.TestCase):
    def test_set_party_requires_a_table_and_string_ids(self) -> None:
        for source in (text(BETA), text(MAP)):
            party = source[source.index("function Cards.setParty"):source.index("function Cards.setMode")]
            self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") then', party)
            self.assertIn('return false, "No player."', party)
            self.assertIn('if type(list) ~= "table" then', party)
            self.assertIn('return false, "A party needs at least one girl."', party)
            self.assertIn("local nextParty = cleanPartyList(list, s.met, false)", party)
            self.assertIn("if #nextParty == 0 then", party)
            self.assertIn("s.party = nextParty", party)
            self.assertNotIn("ipairs(list or {})", party)
            self.assertLess(party.index('if type(list) ~= "table" then'), party.index("local nextParty = cleanPartyList(list, s.met, false)"))
            self.assertIn("push(player)", party)
            self.assertIn("persist(player)", party)
            self.assertLess(party.index("push(player)"), party.index("persist(player)"))
            clean = source[source.index("local function cleanPartyList(list, met, fallback)"):source.index("local function blank()")]
            self.assertIn("for _, k in ipairs(orderedListIds(list)) do", clean)
            self.assertIn('if type(id) == "string" and id ~= "" and Roster.byId[id] and not seen[id] and (met == nil or met[id] == true) and #party < PARTY_MAX then', clean)


if __name__ == "__main__":
    unittest.main()
