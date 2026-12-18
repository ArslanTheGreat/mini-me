"""Pass 19 round 12: GirlCards saved trusts non-table profile fields and corrupt bond/party values."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlCards.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "GirlCards.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_saved_normalizes_tables_bond_mode_and_party(self) -> None:
        for source in (self.beta, self.map):
            saved = source[source.index("local function saved(player)"):source.index("local function of(player)")]
            for phrase in (
                'if type(profile.cards) ~= "table" then',
                "profile.cards = blank()",
                "if type(c.met) ~= \"table\" then c.met = {} end",
                "if type(c.bond) ~= \"table\" then c.bond = {} end",
                "if type(c.mode) ~= \"table\" then c.mode = {} end",
                "if type(c.revealed) ~= \"table\" then c.revealed = {} end",
                "if type(c.party) ~= \"table\" then c.party = {} end",
                "if not c.met[STARTER] then c.met[STARTER] = true end",
                "local bond = tonumber(c.bond[g.id]) or 0",
                "if bond ~= bond or bond == math.huge or bond == -math.huge or bond < 0 then bond = 0 end",
                "local bar = g.bondMax or BOND_MAX",
                "if bond > bar then bond = bar end",
                "c.bond[g.id] = bond",
                'if c.mode[g.id] ~= "card" then c.mode[g.id] = "card" end',
                "c.revealed[g.id] = c.revealed[g.id] == true",
                "local cleanParty, seen = {}, {}",
                'if type(id) == "string" and c.met[id] and Roster.byId[id] and not seen[id] and #cleanParty < PARTY_MAX then',
                "if #cleanParty == 0 then cleanParty = { STARTER } end",
                "c.party = cleanParty",
            ):
                self.assertIn(phrase, saved)
            self.assertLess(saved.index('if type(profile.cards) ~= "table" then'), saved.index("local c = profile.cards"))
            self.assertLess(saved.index("c.party = cleanParty"), saved.index("return c, Save"))


if __name__ == "__main__":
    unittest.main()
