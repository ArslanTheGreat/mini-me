"""Target 4 old save does not open a reveal again: meet and take never fire Reveal."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_old_save_no_reveal(self) -> None:
        doc = report_text(self)
        server = read(SERVER)
        meet = meet_src(server)
        take = take_src(server)
        self.assertNotIn("revealEvent", meet)
        self.assertNotIn("revealEvent", take)
        self.assertNotIn("FireClient(player, Cards.state(player), girlId)", meet)
        add = between(server, "function Cards.addBond", "local function awardFirstFind")
        self.assertIn("if after >= bar and not s.revealed[girlId] then", add)
        self.assertIn("revealEvent:FireClient(player, Cards.state(player), girlId)", add)
        self.assertIn("not open a reveal again", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
