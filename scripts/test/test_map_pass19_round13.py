"""Pass 19 round 13: GirlCards.setParty errors when the list argument is not a table."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlCards.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "GirlCards.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_set_party_requires_a_table_and_string_ids(self) -> None:
        for source in (self.beta, self.map):
            party = source[source.index("function Cards.setParty"):source.index("function Cards.setMode")]
            self.assertIn('if type(list) ~= "table" then', party)
            self.assertIn('return false, "A party needs at least one girl."', party)
            self.assertIn("for _, id in ipairs(list) do", party)
            self.assertIn('if type(id) == "string" and s.met[id] and Roster.byId[id] and not seen[id] and #nextParty < PARTY_MAX then', party)
            self.assertNotIn("ipairs(list or {})", party)
            self.assertLess(party.index('if type(list) ~= "table" then'), party.index("for _, id in ipairs(list) do"))
            self.assertIn("push(player)", party)
            self.assertIn("persist(player)", party)
            self.assertLess(party.index("push(player)"), party.index("persist(player)"))


if __name__ == "__main__":
    unittest.main()
