"""Pass 19 round 12: GirlCards saved trusts non-table profile fields and corrupt bond/party values (pin refreshed in map pass 55 for the current cleanPartyList shape)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GirlCards.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "GirlCards.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round12(unittest.TestCase):
    def test_saved_normalizes_tables_bond_mode_and_party(self) -> None:
        for source in (text(BETA), text(MAP)):
            saved = source[source.index("local function saved(player)"):source.index("local function of(player)")]
            for phrase in (
                'if type(profile.cards) ~= "table" then',
                "profile.cards = blank()",
                'local rawMet = type(c.met) == "table" and c.met or {}',
                'local rawBond = type(c.bond) == "table" and c.bond or {}',
                'local rawMode = type(c.mode) == "table" and c.mode or {}',
                'local rawRevealed = type(c.revealed) == "table" and c.revealed or {}',
                'local rawParty = (type(c.party) == "table" or type(c.party) == "string") and c.party or {}',
                'rawParty = parseSavedParty(rawParty)',
                "local amount = finiteNumber(rawBond[g.id], 0)",
                "if amount < 0 then amount = 0 end",
                "local bar = g.bondMax or BOND_MAX",
                "if amount > bar then amount = bar end",
                "bond[g.id] = amount",
                'mode[g.id] = rawMode[g.id] == "card" and "card" or "card"',
                "revealed[g.id] = rawRevealed[g.id] == true",
                "met[STARTER] = true",
                "c.met, c.bond, c.mode, c.revealed = met, bond, mode, revealed",
                "for _, k in ipairs(orderedListIds(rawParty)) do",
                "c.party = cleanPartyList(keptParty, c.met)",
            ):
                self.assertIn(phrase, saved)
            self.assertLess(saved.index('if type(profile.cards) ~= "table" then'), saved.index("local c = profile.cards"))
            self.assertLess(saved.index("c.party = cleanPartyList(keptParty, c.met)"), saved.index("return c, Save"))
            clean = source[source.index("local function cleanPartyList(list, met, fallback)"):source.index("local function blank()")]
            for phrase in (
                'if type(list) == "table" then',
                "for _, k in ipairs(orderedListIds(list)) do",
                'if type(id) == "string" and id ~= "" and Roster.byId[id] and not seen[id] and (met == nil or met[id] == true) and #party < PARTY_MAX then',
                "if #party == 0 and fallback ~= false then",
                "party = { STARTER }",
            ):
                self.assertIn(phrase, clean)


if __name__ == "__main__":
    unittest.main()
