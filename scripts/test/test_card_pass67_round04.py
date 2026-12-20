"""Target 2 tap takes the girl the prompt names on the anwe side."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_tap_named_anwe_side(self) -> None:
        doc = report_text(self)
        spots = spot_by_id()
        a = spots["anwe"]
        pos = (a["x"] + 1.0, a["y"], a["z"])
        met = {"mica": True}
        prompt = nearest_for(pos, met)
        self.assertEqual(prompt["id"], "anwe")
        ok, taken = tap_take(prompt["id"], prompt["id"], met, pos)
        self.assertTrue(ok)
        self.assertEqual(taken, "anwe")
        self.assertTrue(met["anwe"])
        self.assertFalse(met.get("coby", False))
        server = read(SERVER)
        take = take_src(server)
        self.assertNotIn('player:GetAttribute("HG_FindPrompt") ~= girlId', take)
        self.assertIn("return Cards.meet(player, girlId)", take)
        self.assertIn("on both sides of the midpoint", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
