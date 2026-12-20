"""Target 4 already met find pays nothing on tap and shows no prompt."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_old_save_pay_nothing(self) -> None:
        report_text(self)
        server = read(SERVER)
        take = take_src(server)
        meet = meet_src(server)
        self.assertIn("if not g or s.met[girlId] == true then", take)
        self.assertIn("return false", take[:take.index("local ch = player.Character")])
        self.assertIn("if s.met[girlId] == true then", meet)
        self.assertNotIn("awardFirstFind", take)
        self.assertEqual(meet.count("awardFirstFind(player, g)"), 1)
        client = read(CLIENT)
        ref = between(client, "local function refreshFindPrompt()", "-- ---------------------------------------------------------------- the party edge")
        self.assertIn("(live and live.met == true)", ref)
        self.assertIn("findPrompt.Visible = false", ref)

if __name__ == "__main__":
    unittest.main(verbosity=2)
