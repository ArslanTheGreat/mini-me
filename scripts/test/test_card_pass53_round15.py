"""Pass 53 round 15: the saved party list drops unknown ids, wrong types and duplicates."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass53_pin import SERVER, MAP_SERVER, read, mirror, saved_src, STRICT_SAVED, STRICT_PARTY, clean_party, clean_met, roster_rows


class T(unittest.TestCase):
    def test_saved_party_clean(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        saved = saved_src(src)
        # Pass 58: a saved party keeps only met ids and no longer grants ownership from the party list.
        for token in (STRICT_SAVED, "local keptParty = {}", "if type(id) == \"string\" and Roster.byId[id] and c.met[id] == true then", "c.party = cleanPartyList(keptParty, c.met)"):
            self.assertIn(token, saved, token)
        self.assertIn(STRICT_PARTY, src)
        rows = roster_rows()
        met = clean_met({"mica": True, "sable": True, "orla": True, "ines": True}, rows)
        party = clean_party(["sable", "sable", "ghost", 42, {}, "orla", "ines", "mica"], met, rows)
        self.assertEqual(party, ["sable", "orla", "ines"])
        self.assertEqual(len(party), len(set(party)))
        self.assertLessEqual(len(party), 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
