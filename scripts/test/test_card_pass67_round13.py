"""Target 4 rejoin keeps saved party and met, and repeat meet pays nothing."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_rejoin_saved_state_guards(self) -> None:
        report_text(self)
        model = saved_model({"met": {"mica": True, "anwe": True}, "party": ["anwe", "mica"],
                             "revealed": {}})
        self.assertTrue(model["met"]["anwe"])
        self.assertEqual(model["party"], ["anwe", "mica"])
        server = read(SERVER)
        save = between(server, "local function saved(player)", "local function of(player)")
        self.assertIn("c.met, c.bond, c.mode, c.revealed = met, bond, mode, revealed", save)
        self.assertIn("c.party = cleanPartyList(keptParty, c.met)", save)
        meet = meet_src(server)
        self.assertIn("if s.met[girlId] == true then", meet)
        self.assertLess(meet.index("if s.met[girlId] == true then"), meet.index("awardFirstFind(player, g)"))
        take = take_src(server)
        self.assertIn("if not g or s.met[girlId] == true then", take)

if __name__ == "__main__":
    unittest.main(verbosity=2)
