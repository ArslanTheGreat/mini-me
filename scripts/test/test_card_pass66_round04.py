"""Target 1 both girls paid once only: duplicate meet and already-met take pay nothing."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_paid_once_guard(self) -> None:
        doc = report_text(self)
        server = read(SERVER)
        take = take_src(server)
        meet = meet_src(server)
        self.assertIn("if not g or s.met[girlId] == true then", take)
        self.assertLess(take.index("s.met[girlId] == true"), take.index("setFindPrompt(player, nil)"))
        self.assertIn("return true", meet[meet.index("if s.met[girlId] == true then"):meet.index("s.met[girlId] = true")])
        self.assertNotIn("awardFirstFind", take)
        self.assertEqual(meet.count("awardFirstFind(player, g)"), 1)
        self.assertIn("both are met, each paid once", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
