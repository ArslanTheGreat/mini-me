"""Pass 59 round 15: a legacy saved party keeps only met roster ids and falls back to mica."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_party_legacy_keeps_only_owned(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        save = saved_src(src)
        self.assertIn('if type(id) == "string" and Roster.byId[id] and c.met[id] == true then', save)
        self.assertIn("c.party = cleanPartyList(keptParty, c.met)", save)
        self.assertIn("rawParty = parseSavedParty(rawParty)", save)
        self.assertIn("knownCardId", normalizer_src(src))

if __name__ == "__main__":
    unittest.main(verbosity=2)
