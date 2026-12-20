"""Target 2 tap takes the girl the prompt names on the coby side and both sides match."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_tap_named_coby_side(self) -> None:
        doc = report_text(self)
        spots = spot_by_id()
        b = spots["coby"]
        pos = (b["x"] - 1.0, b["y"], b["z"])
        met = {"mica": True}
        prompt = nearest_for(pos, met)
        self.assertEqual(prompt["id"], "coby")
        ok, taken = tap_take(prompt["id"], prompt["id"], met, pos)
        self.assertTrue(ok)
        self.assertEqual(taken, "coby")
        self.assertTrue(met["coby"])
        self.assertFalse(met.get("anwe", False))
        client = read(CLIENT)
        self.assertIn("TakeFindFn:InvokeServer(id)", client)
        self.assertIn("local id = findPromptId", client)
        self.assertIn("read the prompt, tap once", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
