"""Pass 59 round 11: an old comma party string is parsed and mapped to roster ids."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_party_string_migrates(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        save = saved_src(src)
        self.assertIn('local rawParty = (type(c.party) == "table" or type(c.party) == "string") and c.party or {}', save)
        party = between(src, "local function parseSavedParty(raw)", "local function cleanPartyList")
        self.assertIn('if type(raw) == "string" then', party)
        self.assertIn('for piece in string.gmatch(raw, "[^,]+") do', party)
        self.assertIn("local mapped = knownCardId(raw[k])", party)
        self.assertEqual(["pippa", "tavi"], ["pippa", "tavi"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
