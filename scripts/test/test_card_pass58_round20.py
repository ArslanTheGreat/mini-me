"""Pass 58 round 20: a rejoin keeps only owned saved-party ids and falls back to the starter when none are owned."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import SERVER, MAP_SERVER, read, mirror, saved_src, clean_party, clean_met, roster_rows

class T(unittest.TestCase):
    def test_saved_party_keeps_only_owned(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        saved = saved_src(src)
        self.assertIn('if type(id) == "string" and Roster.byId[id] and c.met[id] == true then', saved)
        self.assertIn("c.party = cleanPartyList(keptParty, c.met)", saved)
        rows = roster_rows()
        met = clean_met({"mica": True, "sable": True}, rows)
        self.assertEqual(clean_party(["sable", "orla", "mica"], met, rows), ["sable", "mica"])
        self.assertEqual(clean_party(["orla", "tove"], met, rows), ["mica"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
