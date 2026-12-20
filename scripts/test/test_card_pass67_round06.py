"""Target 2 stale prompt race still takes the named girl when un-met and in radius."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_tap_named_stale_prompt(self) -> None:
        report_text(self)
        spots = spot_by_id()
        a = spots["anwe"]
        pos = (a["x"] + 1.0, a["y"], a["z"])
        met = {"mica": True}
        # client still shows anwe, watcher attr already flipped to coby in a race
        ok, taken = tap_take("anwe", "coby", met, pos)
        self.assertTrue(ok)
        self.assertEqual(taken, "anwe")
        self.assertTrue(met["anwe"])
        server = read(SERVER)
        take = take_src(server)
        self.assertIn("local g = Roster.byId[girlId]", take)
        self.assertIn("if not g or s.met[girlId] == true then", take)
        self.assertIn("(root.Position - spot.pos).Magnitude >= MEET_RADIUS", take)

if __name__ == "__main__":
    unittest.main(verbosity=2)
