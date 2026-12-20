"""Party swap puts clicked met girl in front and persists"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_party_swap(self) -> None:
        doc_text(self)
        e2e_text(self)
        cl = read(CLIENT)
        srv = read(SERVER)
        for token in ("local list = { girl.id }", "PartyFn:InvokeServer(list)", "table.insert(list, id)"):
            self.assertIn(token, cl, token)
        party = between(srv, "function Cards.setParty(player: Player, list)", "function Cards.setMode")
        for token in ("cleanPartyList(list, s.met, false)", "s.party = nextParty", "push(player)", "persist(player)"):
            self.assertIn(token, party, token)
        rows = roster_rows()
        target = target_row(rows)
        cards = stub_profile(rows)
        cards["met"][target["id"]] = True
        before = list(cards["party"])
        swapped = clean_party([target["id"]] + list(cards["party"]), cards["met"], rows)
        self.assertNotEqual(swapped, before)
        self.assertEqual(swapped, [target["id"], "mica"])
        self.assertEqual(len(set(swapped)), len(swapped))
        r = e2e_run()
        self.assertIn("STEP 6 OK party_swap", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
