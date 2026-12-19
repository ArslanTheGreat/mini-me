"""Pass 50 round 16: server party cleaner skips nil holes wrong types duplicates and more than three."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_server_clean_party_helper(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn("local function orderedListIds(list)", src)
        ordered = between(src, "local function orderedListIds(list)", "local function cleanPartyList(list, met, fallback)")
        for token in ("for k in pairs(list) do", "type(k) == \"number\"", "table.insert(keys, k)", "table.sort(keys)"):
            self.assertIn(token, ordered, token)
        clean = between(src, "local function cleanPartyList(list, met, fallback)", "local function blank()")
        for token in ("for _, k in ipairs(orderedListIds(list)) do", "type(id) == \"string\" and id ~= \"\"", "Roster.byId[id]", "not seen[id]", "#party < PARTY_MAX", "if #party == 0 and fallback ~= false then"):
            self.assertIn(token, clean, token)


if __name__ == "__main__":
    unittest.main(verbosity=2)
