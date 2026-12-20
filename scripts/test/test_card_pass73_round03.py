"""Cold boot with empty save starts clean"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_cold_boot_empty_save(self) -> None:
        doc_text(self)
        e2e_text(self)
        srv = read(SERVER)
        for token in ("function Cards.state", "profile.cards = blank()", "local function blank()", "revealed = { [STARTER] = true }", "party = { STARTER }", "local function of(player)", "state[player] = s"):
            self.assertIn(token, srv, token)
        rows = roster_rows()
        cards = stub_profile(rows)
        self.assertEqual(cards["met"], {"mica": True})
        self.assertEqual(cards["party"], ["mica"])
        self.assertTrue(all(v == 0 for v in cards["bond"].values()))
        r = e2e_run()
        self.assertIn("STEP 1 OK cold_boot empty save", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
