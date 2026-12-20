"""Target 1 anwe and coby close pair: claim both in turn, both met and each paid once."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_anwe_coby_both_met_paid_once(self) -> None:
        doc = report_text(self)
        spots = spot_by_id()
        a, b = spots["anwe"], spots["coby"]
        d = math.dist((a["x"], a["y"], a["z"]), (b["x"], b["y"], b["z"]))
        self.assertAlmostEqual(d, 5.0, places=2)
        pos = (a["x"] + 1.0, a["y"], a["z"])
        met = {"mica": True}
        first = nearest_for(pos, met)
        self.assertEqual(first["id"], "anwe")
        met[first["id"]] = True
        second = sticky_for(pos, met, "anwe")
        self.assertEqual(second["id"], "coby")
        met[second["id"]] = True
        self.assertEqual(met["anwe"], True)
        self.assertEqual(met["coby"], True)
        server = read(SERVER)
        meet = meet_src(server)
        self.assertIn("if s.met[girlId] == true then", meet)
        self.assertLess(meet.index("if s.met[girlId] == true then"), meet.index("awardFirstFind(player, g)"))
        self.assertEqual(meet.count("awardFirstFind(player, g)"), 1)
        self.assertIn("each paid once", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
